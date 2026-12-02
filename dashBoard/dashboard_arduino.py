#!/usr/bin/env python3
"""
Dashboard para sensores de Arduino (serial) com PyQt/PySide + pyqtgraph.

Protocolo esperado (uma linha por amostra, separada por vírgulas):

    #t_ms,Temperatura (C),Luminosidade (V),Potenciometro (V)    <- cabeçalho (opcional)
    1000,24.31,2.104,0.512
    1100,24.35,2.098,0.515

 - A 1ª coluna é sempre o tempo em milissegundos (millis() do Arduino).
 - As demais colunas são os canais (qualquer quantidade).
 - O cabeçalho (linha iniciada por '#') dá os nomes dos canais. Se não existir,
   os canais são nomeados "Canal 1", "Canal 2", ...

Dependências:
    pip install pyqtgraph pyserial numpy PySide6      (ou PyQt5/PyQt6 no lugar do PySide6)
"""

import csv
import sys
from collections import deque
from datetime import datetime

import numpy as np
import pyqtgraph as pg
import serial
import serial.tools.list_ports
from pyqtgraph.Qt import QtCore, QtWidgets

pg.setConfigOptions(antialias=True, background="#14161a", foreground="#c8c8c8")

BAUDS = ["9600", "19200", "38400", "57600", "115200", "230400", "250000", "500000", "1000000"]

ESTILO = """
QMainWindow, QWidget { background: #14161a; color: #e6e6e6; }
QLabel { background: transparent; }
QFrame#card { background: #1e2127; border: 1px solid #2c313a; border-radius: 8px; }
QPushButton { background: #2c313a; border: 1px solid #3a404b; padding: 5px 12px; border-radius: 4px; }
QPushButton:hover { background: #363c47; }
QPushButton:checked { background: #b3412f; border-color: #d4543f; }
QComboBox, QSpinBox { background: #1e2127; border: 1px solid #3a404b; padding: 3px 6px; border-radius: 4px; }
QStatusBar { color: #9aa0a6; }
"""


class SerialWorker(QtCore.QThread):
    """Lê linhas da porta serial numa thread separada."""

    linha = QtCore.Signal(str)
    erro = QtCore.Signal(str)

    def __init__(self, porta, baud):
        super().__init__()
        self.porta = porta
        self.baud = baud
        self._ativo = True

    def run(self):
        try:
            with serial.Serial(self.porta, self.baud, timeout=0.2) as ser:
                ser.reset_input_buffer()
                while self._ativo:
                    raw = ser.readline()
                    if raw:
                        self.linha.emit(raw.decode("utf-8", errors="ignore").strip())
        except (serial.SerialException, OSError) as e:
            self.erro.emit(str(e))

    def parar(self):
        self._ativo = False
        self.wait(1500)


class Dashboard(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dashboard Arduino")
        self.resize(1200, 800)

        # estado
        self.worker = None
        self.nomes = []
        self.t = deque()
        self.y = []            # lista de deques, um por canal
        self.ultimo = []
        self.curvas = []
        self.lbl_valores = []
        self.t0 = None
        self.sujo = False
        self.contagem = 0

        # gravação
        self.arq = None
        self.writer = None
        self.header_escrito = False

        self._monta_interface()
        self._atualiza_portas()

        self.timer_plot = QtCore.QTimer(self)
        self.timer_plot.timeout.connect(self._redesenha)
        self.timer_plot.start(33)  # ~30 fps

        self.timer_taxa = QtCore.QTimer(self)
        self.timer_taxa.timeout.connect(self._tick_1s)
        self.timer_taxa.start(1000)

    # ------------------------------------------------------------------ UI
    def _monta_interface(self):
        central = QtWidgets.QWidget()
        self.setCentralWidget(central)
        raiz = QtWidgets.QVBoxLayout(central)

        # barra de controle
        barra = QtWidgets.QHBoxLayout()
        self.cb_porta = QtWidgets.QComboBox()
        self.cb_porta.setMinimumWidth(260)
        self.btn_atualiza = QtWidgets.QPushButton("↻")
        self.btn_atualiza.setToolTip("Atualizar lista de portas")
        self.btn_atualiza.clicked.connect(self._atualiza_portas)

        self.cb_baud = QtWidgets.QComboBox()
        self.cb_baud.addItems(BAUDS)
        self.cb_baud.setCurrentText("115200")

        self.btn_conectar = QtWidgets.QPushButton("Conectar")
        self.btn_conectar.clicked.connect(self._alterna_conexao)

        self.sp_janela = QtWidgets.QSpinBox()
        self.sp_janela.setRange(2, 3600)
        self.sp_janela.setValue(60)
        self.sp_janela.setSuffix(" s")

        self.btn_gravar = QtWidgets.QPushButton("● Gravar CSV")
        self.btn_gravar.setCheckable(True)
        self.btn_gravar.toggled.connect(self._alterna_gravacao)

        self.btn_limpar = QtWidgets.QPushButton("Limpar")
        self.btn_limpar.clicked.connect(self._limpa_dados)

        for w in (QtWidgets.QLabel("Porta:"), self.cb_porta, self.btn_atualiza,
                  QtWidgets.QLabel("Baud:"), self.cb_baud, self.btn_conectar):
            barra.addWidget(w)
        barra.addStretch(1)
        for w in (QtWidgets.QLabel("Janela:"), self.sp_janela, self.btn_gravar, self.btn_limpar):
            barra.addWidget(w)
        raiz.addLayout(barra)

        # cartões com valores atuais
        self.cards_layout = QtWidgets.QHBoxLayout()
        raiz.addLayout(self.cards_layout)

        # gráficos
        self.plots = pg.GraphicsLayoutWidget()
        raiz.addWidget(self.plots, stretch=1)

        self.lbl_taxa = QtWidgets.QLabel("")
        self.statusBar().addPermanentWidget(self.lbl_taxa)
        self.statusBar().showMessage("Desconectado")

    def _atualiza_portas(self):
        self.cb_porta.clear()
        for p in serial.tools.list_ports.comports():
            self.cb_porta.addItem(f"{p.device} — {p.description}", p.device)

    def _configura_canais(self, nomes):
        """(Re)constrói cartões e gráficos para a lista de canais."""
        if self.header_escrito:      # mudou a estrutura no meio de uma gravação
            self._para_gravacao()

        n = len(nomes)
        self.nomes = nomes
        self.t.clear()
        self.y = [deque() for _ in range(n)]
        self.ultimo = [float("nan")] * n
        self.t0 = None

        while self.cards_layout.count():
            item = self.cards_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        self.plots.clear()
        self.curvas = []
        self.lbl_valores = []

        primeiro = None
        for i, nome in enumerate(nomes):
            cor = pg.intColor(i, hues=max(n, 6))

            card = QtWidgets.QFrame()
            card.setObjectName("card")
            lay = QtWidgets.QVBoxLayout(card)
            lbl_nome = QtWidgets.QLabel(nome)
            lbl_nome.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
            lbl_val = QtWidgets.QLabel("--")
            lbl_val.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
            lbl_val.setStyleSheet(f"color: {cor.name()}; font-size: 38px; font-weight: bold;")
            lay.addWidget(lbl_nome)
            lay.addWidget(lbl_val)
            self.cards_layout.addWidget(card)
            self.lbl_valores.append(lbl_val)

            p = self.plots.addPlot(row=i, col=0)
            p.showGrid(x=True, y=True, alpha=0.3)
            p.setLabel("left", nome)
            if i == n - 1:
                p.setLabel("bottom", "tempo (s)")
            if primeiro is None:
                primeiro = p
            else:
                p.setXLink(primeiro)
            self.curvas.append(p.plot(pen=pg.mkPen(cor, width=2)))

    # ------------------------------------------------------------ conexão
    def _alterna_conexao(self):
        if self.worker is None:
            self._conecta()
        else:
            self._desconecta()

    def _conecta(self):
        porta = self.cb_porta.currentData()
        if not porta:
            QtWidgets.QMessageBox.warning(self, "Porta", "Nenhuma porta serial selecionada.")
            return
        self._limpa_dados()
        self.worker = SerialWorker(porta, int(self.cb_baud.currentText()))
        self.worker.linha.connect(self._processa)
        self.worker.erro.connect(self._erro_serial)
        self.worker.start()
        self.btn_conectar.setText("Desconectar")
        self.cb_porta.setEnabled(False)
        self.cb_baud.setEnabled(False)
        self.btn_atualiza.setEnabled(False)
        self.statusBar().showMessage(f"Conectado a {porta} @ {self.cb_baud.currentText()} baud")

    def _desconecta(self):
        if self.worker is not None:
            self.worker.parar()
            self.worker = None
        self._para_gravacao()
        self.btn_conectar.setText("Conectar")
        self.cb_porta.setEnabled(True)
        self.cb_baud.setEnabled(True)
        self.btn_atualiza.setEnabled(True)
        self.statusBar().showMessage("Desconectado")

    def _erro_serial(self, msg):
        self._desconecta()
        QtWidgets.QMessageBox.critical(self, "Erro na serial", msg)

    # ------------------------------------------------------------- dados
    def _processa(self, linha):
        if not linha:
            return

        if linha.startswith("#"):                       # cabeçalho
            nomes = [s.strip() for s in linha[1:].split(",")][1:]
            if nomes:
                self._configura_canais(nomes)
            return

        try:
            vals = [float(s) for s in linha.split(",")]
        except ValueError:
            return                                      # linha corrompida / texto de debug
        if len(vals) < 2:
            return

        n = len(vals) - 1
        if n != len(self.nomes):                        # sem cabeçalho (ou inconsistente)
            self._configura_canais([f"Canal {i + 1}" for i in range(n)])

        t_abs = vals[0] / 1000.0
        if self.t0 is None:
            self.t0 = t_abs
        t = t_abs - self.t0
        if self.t and t < self.t[-1]:                   # Arduino reiniciou
            self.t.clear()
            for d in self.y:
                d.clear()
            self.t0 = t_abs
            t = 0.0

        self.t.append(t)
        for i in range(n):
            self.y[i].append(vals[i + 1])
        self.ultimo = vals[1:]

        # mantém apenas a janela visível
        janela = self.sp_janela.value()
        while self.t and self.t[0] < t - janela:
            self.t.popleft()
            for d in self.y:
                d.popleft()

        if self.writer is not None:
            if not self.header_escrito:
                self.writer.writerow(["tempo_s"] + self.nomes + ["hora_pc"])
                self.header_escrito = True
            self.writer.writerow([f"{t:.4f}"] + vals[1:] +
                                 [datetime.now().isoformat(timespec="milliseconds")])

        self.contagem += 1
        self.sujo = True

    def _redesenha(self):
        if not self.sujo:
            return
        self.sujo = False
        t = np.fromiter(self.t, dtype=float, count=len(self.t))
        for i, curva in enumerate(self.curvas):
            y = np.fromiter(self.y[i], dtype=float, count=len(self.y[i]))
            curva.setData(t, y)
        for lbl, v in zip(self.lbl_valores, self.ultimo):
            lbl.setText(f"{v:.3f}")

    def _limpa_dados(self):
        self.t.clear()
        for d in self.y:
            d.clear()
        self.t0 = None
        self.sujo = True

    def _tick_1s(self):
        self.lbl_taxa.setText(f"{self.contagem} amostras/s" if self.worker else "")
        self.contagem = 0
        if self.arq is not None:
            self.arq.flush()

    # ---------------------------------------------------------- gravação
    def _alterna_gravacao(self, ativo):
        if not ativo:
            self._para_gravacao()
            return
        nome, _ = QtWidgets.QFileDialog.getSaveFileName(
            self, "Salvar CSV", f"arduino_{datetime.now():%Y%m%d_%H%M%S}.csv", "CSV (*.csv)")
        if not nome:
            self.btn_gravar.blockSignals(True)
            self.btn_gravar.setChecked(False)
            self.btn_gravar.blockSignals(False)
            return
        self.arq = open(nome, "w", newline="", encoding="utf-8")
        self.writer = csv.writer(self.arq)
        self.header_escrito = False
        self.statusBar().showMessage(f"Gravando em {nome}")

    def _para_gravacao(self):
        if self.arq is not None:
            self.arq.close()
            self.statusBar().showMessage("Gravação encerrada")
        self.arq = None
        self.writer = None
        self.header_escrito = False
        self.btn_gravar.blockSignals(True)
        self.btn_gravar.setChecked(False)
        self.btn_gravar.blockSignals(False)

    def closeEvent(self, ev):
        self._desconecta()
        super().closeEvent(ev)


def main():
    app = QtWidgets.QApplication(sys.argv)
    app.setStyleSheet(ESTILO)
    janela = Dashboard()
    janela.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
