
import sys
import json
import csv
import time
from datetime import datetime
from collections import defaultdict

import serial
import serial.tools.list_ports

from PySide6.QtCore import QThread, Signal, Qt
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel,
    QPushButton, QComboBox, QVBoxLayout, QHBoxLayout,
    QGridLayout, QFrame, QTableWidget, QTableWidgetItem,
    QFileDialog, QMessageBox, QScrollArea
)

import pyqtgraph as pg


# ==================================================
# CONFIGURAÇÕES
# ==================================================

BAUDRATE = 9600
MAX_PONTOS = 300

SENSORES = {
    "temperatura": ("Temperatura", "°C"),
    "umidade": ("Umidade relativa", "%"),
    "pressao": ("Pressão", "hPa"),
    "distancia": ("Distância", "cm"),
    "condutividade": ("Condutividade", "µS/cm"),
    "temperatura_objeto": ("Temperatura do objeto", "°C"),
    "aceleracao_x": ("Aceleração X", "m/s²"),
    "aceleracao_y": ("Aceleração Y", "m/s²"),
    "aceleracao_z": ("Aceleração Z", "m/s²"),
    "nivel": ("Nível de água", "%")
}


# ==================================================
# THREAD DE COMUNICAÇÃO SERIAL
# ==================================================

class ArduinoThread(QThread):

    dado_recebido = Signal(dict)
    status_atualizado = Signal(str)
    erro = Signal(str)

    def __init__(self, porta):
        super().__init__()
        self.porta = porta
        self.rodando = True

    def run(self):

        try:
            with serial.Serial(
                self.porta,
                BAUDRATE,
                timeout=0.2
            ) as arduino:

                time.sleep(2)

                self.status_atualizado.emit(
                    "Arduino conectado"
                )

                while self.rodando:

                    linha = arduino.readline().decode(
                        "utf-8", errors="ignore"
                    ).strip()

                    if not linha:
                        continue

                    try:
                        dados = json.loads(linha)

                        if isinstance(dados, dict):
                            self.dado_recebido.emit(dados)

                    except json.JSONDecodeError:
                        print("Pacote inválido:", linha)

        except (serial.SerialException, OSError) as e:
            if self.rodando:
                self.erro.emit(str(e))

        self.status_atualizado.emit(
            "Arduino desconectado"
        )

    def parar(self):
        self.rodando = False
        self.wait(1500)


# ==================================================
# CARTÃO DE SENSOR
# ==================================================

class SensorCard(QFrame):

    def __init__(self, nome, unidade):

        super().__init__()

        self.setStyleSheet("""
            QFrame {
                background-color: #ffffff;
                border: 1px solid #dce3eb;
                border-radius: 10px;
            }
        """)

        layout = QVBoxLayout(self)

        self.titulo = QLabel(nome)
        self.titulo.setStyleSheet(
            "color: #64748b; font-size: 13px; "
            "font-weight: bold; border: none;"
        )

        self.valor = QLabel("---")
        self.valor.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.valor.setStyleSheet(
            "color: #172b4d; font-size: 27px; "
            "font-weight: bold; border: none;"
        )

        self.unidade = QLabel(unidade)
        self.unidade.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.unidade.setStyleSheet(
            "color: #64748b; border: none;"
        )

        layout.addWidget(self.titulo)
        layout.addWidget(self.valor)
        layout.addWidget(self.unidade)

    def atualizar(self, valor):
        self.valor.setText(f"{valor:.2f}")


# ==================================================
# DASHBOARD PRINCIPAL
# ==================================================

class Dashboard(QMainWindow):

    def __init__(self):

        super().__init__()

        self.setWindowTitle(
            "Laboratório Experimental de Física"
        )

        self.resize(1250, 850)

        self.thread = None
        self.cards = {}

        self.historico = defaultdict(list)
        self.registros = []

        self.inicio = None

        self.criar_interface()
        self.atualizar_portas()

    # ------------------------------------------------
    # INTERFACE
    # ------------------------------------------------

    def criar_interface(self):

        central = QWidget()
        self.setCentralWidget(central)

        principal = QVBoxLayout(central)
        principal.setContentsMargins(20, 20, 20, 20)
        principal.setSpacing(15)

        # Cabeçalho
        cabecalho = QHBoxLayout()

        titulo = QLabel(
            "LABORATÓRIO EXPERIMENTAL DE FÍSICA"
        )

        titulo.setStyleSheet("""
            font-size: 22px;
            font-weight: bold;
            color: #172b4d;
        """)

        self.status = QLabel("Desconectado")
        self.status.setStyleSheet(
            "color: #dc2626; font-weight: bold;"
        )

        cabecalho.addWidget(titulo)
        cabecalho.addStretch()
        cabecalho.addWidget(self.status)

        principal.addLayout(cabecalho)

        # Painel de conexão
        conexao = QHBoxLayout()

        conexao.addWidget(QLabel("Porta serial:"))

        self.porta = QComboBox()
        self.porta.setMinimumWidth(150)

        self.botao_atualizar = QPushButton("Atualizar portas")
        self.botao_atualizar.clicked.connect(
            self.atualizar_portas
        )

        self.botao_conectar = QPushButton("Conectar")
        self.botao_conectar.clicked.connect(
            self.conectar
        )

        self.botao_conectar.setStyleSheet("""
            QPushButton {
                background-color: #2563eb;
                color: white;
                padding: 8px 20px;
                border-radius: 5px;
            }
        """)

        conexao.addWidget(self.porta)
        conexao.addWidget(self.botao_atualizar)
        conexao.addWidget(self.botao_conectar)
        conexao.addStretch()

        principal.addLayout(conexao)

        # Cartões dos sensores
        titulo_sensores = QLabel("MONITORAMENTO DOS SENSORES")
        titulo_sensores.setStyleSheet(
            "font-size: 15px; font-weight: bold;"
        )

        principal.addWidget(titulo_sensores)

        self.area_cards = QWidget()
        self.grid_cards = QGridLayout(self.area_cards)
        self.grid_cards.setSpacing(12)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setMaximumHeight(260)
        scroll.setWidget(self.area_cards)

        principal.addWidget(scroll)

        # Criar cartões iniciais
        for chave, (nome, unidade) in SENSORES.items():
            self.criar_card(chave, nome, unidade)

        # Área de gráficos
        titulo_grafico = QLabel("GRÁFICO EM TEMPO REAL")
        titulo_grafico.setStyleSheet(
            "font-size: 15px; font-weight: bold;"
        )

        principal.addWidget(titulo_grafico)

        controles_grafico = QHBoxLayout()

        controles_grafico.addWidget(
            QLabel("Grandeza:")
        )

        self.seletor = QComboBox()

        self.seletor.addItem("Selecione um sensor", "")

        for chave, (nome, unidade) in SENSORES.items():
            self.seletor.addItem(
                f"{nome} ({unidade})", chave
            )

        self.seletor.currentIndexChanged.connect(
            self.atualizar_grafico
        )

        controles_grafico.addWidget(self.seletor)
        controles_grafico.addStretch()

        principal.addLayout(controles_grafico)

        self.grafico = pg.PlotWidget()
        self.grafico.setBackground("w")
        self.grafico.showGrid(x=True, y=True, alpha=0.25)
        self.grafico.setLabel("bottom", "Tempo", units="s")
        self.grafico.setLabel("left", "Valor medido")
        self.grafico.setMinimumHeight(250)

        principal.addWidget(self.grafico, stretch=2)

        # Tabela de medidas
        titulo_tabela = QLabel("ÚLTIMAS MEDIDAS RECEBIDAS")
        titulo_tabela.setStyleSheet(
            "font-size: 15px; font-weight: bold;"
        )

        principal.addWidget(titulo_tabela)

        self.tabela = QTableWidget(0, 4)
        self.tabela.setHorizontalHeaderLabels([
            "Horário", "Sensor", "Valor", "Unidade"
        ])

        self.tabela.horizontalHeader().setStretchLastSection(True)
        self.tabela.setMaximumHeight(180)

        principal.addWidget(self.tabela)

        # Rodapé
        rodape = QHBoxLayout()

        self.botao_exportar = QPushButton("Exportar CSV")
        self.botao_exportar.clicked.connect(
            self.exportar_csv
        )

        self.botao_limpar = QPushButton("Limpar dados")
        self.botao_limpar.clicked.connect(
            self.limpar_dados
        )

        rodape.addWidget(self.botao_exportar)
        rodape.addWidget(self.botao_limpar)
        rodape.addStretch()

        principal.addLayout(rodape)

        # Temporizador para atualizar o gráfico
        from PySide6.QtCore import QTimer

        self.timer = QTimer()
        self.timer.timeout.connect(self.atualizar_grafico)
        self.timer.start(300)

    # ------------------------------------------------
    # CARTÕES DINÂMICOS
    # ------------------------------------------------

    def criar_card(self, chave, nome, unidade):

        if chave in self.cards:
            return

        card = SensorCard(nome, unidade)

        indice = len(self.cards)

        linha = indice // 4
        coluna = indice % 4

        self.grid_cards.addWidget(
            card, linha, coluna
        )

        self.cards[chave] = card

    # ------------------------------------------------
    # PORTAS SERIAIS
    # ------------------------------------------------

    def atualizar_portas(self):

        porta_atual = self.porta.currentData()

        self.porta.clear()

        for p in serial.tools.list_ports.comports():
            self.porta.addItem(
                f"{p.device} - {p.description}",
                p.device
            )

        if porta_atual:
            indice = self.porta.findData(porta_atual)
            if indice >= 0:
                self.porta.setCurrentIndex(indice)

    # ------------------------------------------------
    # CONEXÃO
    # ------------------------------------------------

    def conectar(self):

        if self.thread and self.thread.isRunning():
            self.thread.parar()
            self.thread = None

            self.botao_conectar.setText("Conectar")
            self.status.setText("Desconectado")
            self.status.setStyleSheet("color: #dc2626;")
            return

        porta = self.porta.currentData()

        if not porta:
            QMessageBox.warning(
                self, "Atenção",
                "Nenhuma porta serial disponível."
            )
            return

        self.inicio = time.time()

        self.thread = ArduinoThread(porta)

        self.thread.dado_recebido.connect(
            self.receber_dado
        )

        self.thread.status_atualizado.connect(
            self.atualizar_status
        )

        self.thread.erro.connect(
            self.mostrar_erro
        )

        self.thread.start()

        self.botao_conectar.setText("Desconectar")

    def atualizar_status(self, texto):

        self.status.setText(texto)

        if "conectado" in texto.lower() and "desconectado" not in texto.lower():
            self.status.setStyleSheet("color: #16a34a;")
        else:
            self.status.setStyleSheet("color: #dc2626;")
            self.botao_conectar.setText("Conectar")

    def mostrar_erro(self, texto):

        QMessageBox.warning(
            self,
            "Erro de comunicação",
            texto
        )

    # ------------------------------------------------
    # RECEPÇÃO E PROCESSAMENTO
    # ------------------------------------------------

    def receber_dado(self, dados):

        horario = datetime.now().strftime("%H:%M:%S.%f")[:-3]

        tempo = time.time() - self.inicio

        for chave, valor in dados.items():

            if isinstance(valor, bool):
                continue

            if not isinstance(valor, (int, float)):
                continue

            if chave not in self.cards:

                nome, unidade = SENSORES.get(
                    chave,
                    (chave.replace("_", " ").title(), "")
                )

                self.criar_card(chave, nome, unidade)

                self.seletor.addItem(
                    f"{nome} ({unidade})", chave
                )

            self.cards[chave].atualizar(valor)

            self.historico[chave].append(
                (tempo, float(valor))
            )

            self.historico[chave] = (
                self.historico[chave][-MAX_PONTOS:]
            )

            nome, unidade = SENSORES.get(
                chave, (chave, "")
            )

            self.registros.append([
                horario, chave, valor, unidade
            ])

            linha = self.tabela.rowCount()
            self.tabela.insertRow(linha)

            for coluna, conteudo in enumerate([
                horario, nome, f"{valor:.3f}", unidade
            ]):
                item = QTableWidgetItem(str(conteudo))
                self.tabela.setItem(linha, coluna, item)

            if self.tabela.rowCount() > 100:
                self.tabela.removeRow(0)

        self.tabela.scrollToBottom()

    # ------------------------------------------------
    # GRÁFICO
    # ------------------------------------------------

    def atualizar_grafico(self):

        chave = self.seletor.currentData()

        if not chave:
            return

        valores = self.historico.get(chave, [])

        if not valores:
            self.grafico.clear()
            return

        tempos = [p[0] for p in valores]
        medidas = [p[1] for p in valores]

        nome, unidade = SENSORES.get(
            chave, (chave, "")
        )

        self.grafico.setLabel(
            "left", nome, units=unidade
        )

        self.grafico.plot(
            tempos,
            medidas,
            pen=pg.mkPen("#2563eb", width=2),
            clear=True
        )

    # ------------------------------------------------
    # EXPORTAÇÃO
    # ------------------------------------------------

    def exportar_csv(self):

        if not self.registros:
            QMessageBox.information(
                self, "Informação",
                "Não existem medidas para exportar."
            )
            return

        arquivo, _ = QFileDialog.getSaveFileName(
            self,
            "Salvar experimento",
            "experimento.csv",
            "Arquivos CSV (*.csv)"
        )

        if not arquivo:
            return

        with open(
            arquivo, "w",
            newline="", encoding="utf-8-sig"
        ) as f:

            escritor = csv.writer(f, delimiter=";")

            escritor.writerow([
                "Horário", "Sensor", "Valor", "Unidade"
            ])

            escritor.writerows(self.registros)

        QMessageBox.information(
            self, "Sucesso",
            "Dados exportados com sucesso!"
        )

    # ------------------------------------------------
    # LIMPAR DADOS
    # ------------------------------------------------

    def limpar_dados(self):

        self.historico.clear()
        self.registros.clear()
        self.tabela.setRowCount(0)

        for card in self.cards.values():
            card.atualizar(0)

        self.grafico.clear()

        self.inicio = time.time()


    # ------------------------------------------------
    # ENCERRAMENTO
    # ------------------------------------------------

    def closeEvent(self, event):

        if self.thread and self.thread.isRunning():
            self.thread.parar()

        event.accept()


# ==================================================
# EXECUÇÃO
# ==================================================

if __name__ == "__main__":

    app = QApplication(sys.argv)

    app.setStyle("Fusion")

    janela = Dashboard()
    janela.show()

    sys.exit(app.exec())
