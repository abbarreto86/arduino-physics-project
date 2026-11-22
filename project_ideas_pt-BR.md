# Ideias de Projetos para o Kit Inicial ESP32

Estes projetos utilizam apenas os recursos documentados do ELEGOO Super Starter Kit ESP32-32 V1.0 (2026), incluindo Wi-Fi/Bluetooth integrados ao ESP32 e os componentes usados nos tutoriais fornecidos.

A classificação enfatiza a **dificuldade prática de eletrônica** — montagem, distribuição de alimentação, conflitos entre pinos, calibração e configuração mecânica — em vez da dificuldade em Python. Pressupõe-se uma instalação funcional do MicroPython e bons conhecimentos de programação em Python.

Para detalhes sobre os recursos de hardware e atribuições de pinos dos tutoriais, consulte [ESP32_Starter_Kit_Capabilities.md](ESP32_Starter_Kit_Capabilities.md).

## Trilha A: Projetos para quem tem conhecimentos de física teórica

Estas ideias utilizam o kit como um pequeno laboratório de medição, modelagem e controle.

| Classificação | Projeto | Hardware principal | Aspectos interessantes e objetivos de aprendizagem |
|---:|---|---|---|
| 1 | Lâmpada indicadora RGB | LED RGB, resistores | Aprender PWM, polaridade e limitação de corrente. Implementar brilho perceptualmente linear, interpolação de cores ou efeitos de temperatura de cor. |
| 2 | Experimento de tempo de reação | Botão, OLED, buzzer | Executar tentativas aleatórias com debounce, detecção de antecipações, distribuições, estatísticas resumidas e estimativas de incerteza. |
| 3 | Sintetizador controlado por joystick | Joystick, buzzer passivo, OLED | Mapear dois eixos analógicos para altura e duração do som ou modo; explorar escalas musicais, razões de frequência e mapeamentos não lineares. |
| 4 | Alarme de inclinação e movimento | Interruptor de inclinação ou PIR, LED RGB, buzzer | Trabalhar com entradas digitais, pull-ups, máquinas de estados, filtragem de disparos, atrasos de ativação e rejeição de falsos positivos. |
| 5 | Painel ambiental de mesa | DHT11, OLED | Exibir temperatura, umidade, ponto de orvalho, índice de calor, médias móveis e tendências de curto prazo. |
| 6 | Medidor de distância ultrassônico | HC-SR04, OLED, buzzer | Medir o tempo de voo, filtrar observações ruidosas, estimar incertezas, calibrar desvios sistemáticos e fornecer feedback sonoro. |
| 7 | Nível eletrônico | GY/MPU-6500, OLED, LED RGB | Calibrar offsets do acelerômetro, transformar coordenadas, calcular inclinação e comparar métodos de filtragem. |
| 8 | Explorador RFID | RC522, cartões/tags RFID, OLED, buzzer | Aprender SPI, inspecionar UIDs, manter listas de autorização e examinar a organização dos dados RFID. Começar por operações somente de leitura. |
| 9 | Painel ambiental via Wi-Fi | DHT11 ou NTC, OLED, Wi-Fi | Disponibilizar um painel em navegador local com médias móveis, valores extremos, alertas e observações para download. |
| 10 | Experimento de velocidade do som corrigida pela temperatura | HC-SR04, DHT11, OLED | Comparar o tempo de eco medido com um modelo da velocidade do som dependente da temperatura; separar ruído temporal, viés do sensor e efeitos ambientais. |
| 11 | Instrumento servo que busca luz | Servo, LDR, OLED | Varredura de ângulos, medição de intensidade, ajuste de curva, localização do máximo e apontamento para a fonte mais intensa. |
| 12 | Fechadura eletrônica com teclado | Teclado 4x4, OLED, servo, buzzer | Combinar uma matriz de entrada densa, menus, credenciais armazenadas, bloqueios temporários e controle de atuador. |
| 13 | Dial instrumental com motor de passo | Motor de passo, ULN2003, OLED ou display de sete segmentos | Converter uma grandeza medida em posição angular; investigar sequenciamento de passos, folga mecânica, repetibilidade e pressupostos de posição em malha aberta. |
| 14 | Radar ultrassônico de varredura | Servo ou motor de passo, HC-SR04, OLED ou Wi-Fi | Produzir um mapa polar de distâncias e explorar largura do feixe, reflexão especular, ecos múltiplos, resolução angular e médias. |
| 15 | Estação de acesso multifator | RC522, teclado, OLED, servo ou relé, PIR, buzzer, Wi-Fi | Exigir cartão e PIN, detectar aproximação, operar um protótipo de trava e manter um registro de eventos. A alocação de pinos e o projeto de alimentação tornam-se importantes. |
| 16 | Plataforma experimental de controle em malha fechada | Motor, motor de passo ou servo; sensores adequados; OLED; joystick; Wi-Fi | Coletar respostas ao degrau, estimar modelos simplificados do sistema e comparar estratégias de controle. Exige o cuidado mais elevado com mecânica, alimentação, calibração e tratamento de falhas. |

### Projetos especialmente interessantes para a trilha de Física

#### Metrologia ultrassônica corrigida pela temperatura

Meça o tempo de eco a uma distância conhecida enquanto o DHT11 mede a temperatura. Compare a velocidade do som inferida com um modelo simples, como:

\[
c(T) \approx 331.3 + 0.606T\ \text{m/s}
\]

Extensões incluem estatística de medições repetidas, rejeição de valores atípicos, calibração de offsets fixos de tempo e comparação dos efeitos da incerteza de temperatura e do ruído temporal.

#### Inclinômetro com acelerômetro

Use o vetor de aceleração em repouso para calcular pitch e roll. Calibre offsets e fatores de escala, investigue ruído e atraso de filtragem e demonstre por que a orientação baseada somente no acelerômetro se torna pouco confiável durante acelerações translacionais.

#### Fotogoniômetro com servo

Varra o LDR ao longo de uma faixa angular e registre intensidade em função do ângulo. Localize a direção de maior intensidade, teste modelos simples de resposta e compare leituras brutas com resultados ajustados ou filtrados.

#### Scanner polar ultrassônico

Gire o HC-SR04 usando o servo ou motor de passo e desenhe um mapa polar em um navegador. Examine como o ângulo do alvo, a orientação da superfície, a distância e a velocidade de varredura afetam o resultado.

#### Laboratório de controle em malha fechada

Use o joystick ou potenciômetro como referência, um atuador como sistema controlado e um sensor apropriado como realimentação. Registre respostas via Wi-Fi e compare diferentes ajustes ou algoritmos de controle.

### Progressão recomendada para a trilha de Física

1. Experimento de tempo de reação
2. Painel ambiental de mesa
3. Nível eletrônico
4. Experimento ultrassônico corrigido pela temperatura
5. Instrumento servo que busca luz
6. Radar ultrassônico de varredura
7. Estação de acesso multifator ou plataforma de controle em malha fechada

## Trilha B: Projetos práticos, cotidianos e divertidos

Estas ideias não exigem conhecimentos de física. O foco é em ferramentas úteis, automação e jogos.

| Classificação | Projeto | Componentes principais | Resultado prático ou divertido |
|---:|---|---|---|
| 1 | Luz de notificação personalizada | LED RGB, resistores | Criar padrões de cores para indicar ocupado/disponível, temporizadores, alertas ou iluminação decorativa. |
| 2 | Campainha ou botão de chamada para mesa | Botão, buzzer ativo, LED RGB | Pressionar o botão para tocar e piscar um padrão. Adicionar modos silencioso e de confirmação. |
| 3 | Jogo de tempo de reação | Botão, OLED, buzzer | Aguardar um sinal aleatório, pressionar rapidamente e exibir tempo de reação, melhor pontuação e antecipações. |
| 4 | Temporizador Pomodoro e pausas | OLED, botão ou teclado, buzzer, LED RGB | Oferecer períodos configuráveis de trabalho/pausa, indicação visual, pausa/retomada, modo silencioso e lembretes sonoros. O Wi-Fi pode fornecer a hora. |
| 5 | Dado digital controlado por inclinação | Interruptor de inclinação ou IMU, OLED, buzzer | Sacudir ou inclinar a placa para lançar um dado, escolher uma atividade aleatória ou selecionar alguém de uma lista. |
| 6 | Jogo OLED com joystick | Joystick, OLED, buzzer | Criar Snake, Pong, Breakout, um labirinto ou uma coleção de pequenos jogos em menus. |
| 7 | Indicador de conforto do ambiente | DHT11, OLED, LED RGB | Mostrar temperatura e umidade com estados de conforto indicados por cores e valores mínimos/máximos diários. |
| 8 | Luz noturna automática | LDR, LED RGB ou conjunto de LEDs, potenciômetro | Acender gradualmente quando o ambiente escurecer; usar o potenciômetro para ajustar a sensibilidade e um botão para controle manual. |
| 9 | Luz de boas-vindas ou alarme acionado por movimento | PIR, LED RGB, buzzer, OLED | Exibir uma mensagem de boas-vindas quando alguém se aproximar ou ativar um alarme após um atraso de armamento. |
| 10 | Assistente de estacionamento ou distância para prateleira | HC-SR04, conjunto de LEDs, buzzer | Aumentar a urgência dos LEDs e do buzzer conforme um carro, caixa ou objeto se aproxima de um ponto de parada definido. |
| 11 | Utilitário de controle remoto IR | Receptor IR, transmissor IR, OLED | Identificar botões do controle e usá-los para controlar luzes, temporizadores, um servo ou motor. Uma versão avançada pode retransmitir comandos compatíveis. |
| 12 | Painel de ambiente via Wi-Fi | DHT11, LDR, PIR, OLED, Wi-Fi | Consultar temperatura, umidade, luminosidade e movimentos recentes pelo navegador do celular, sem instalar aplicativo. |
| 13 | Registro RFID ou rastreador de hábitos | RC522, cartões/tags RFID, OLED, buzzer, Wi-Fi | Aproximar um cartão para registrar chegada, iniciar uma sessão de trabalho, concluir um hábito diário ou selecionar um perfil. |
| 14 | Ventilador de mesa com controle de temperatura | DHT11 ou NTC, motor CC, L293D, OLED, potenciômetro | Variar automaticamente a velocidade do ventilador com a temperatura, permitindo também controles manuais de velocidade e limite. |
| 15 | Trava de mesa controlada por teclado | Teclado, servo, OLED, buzzer | Digitar um PIN para mover o servo entre posições travada e destravada. Adicionar atrasos de bloqueio, alteração de PIN e modo administrador. |
| 16 | Plataforma giratória ou ponteiro controlado remotamente | Motor de passo, ULN2003, receptor IR ou joystick, OLED | Girar com precisão um pequeno ponteiro ou plataforma de demonstração usando controle remoto ou joystick. |
| 17 | Monitor de proximidade com varredura | Servo ou motor de passo, sensor ultrassônico, OLED ou Wi-Fi | Varredura do sensor e indicação da localização de objetos próximos; útil como protótipo para garagem ou entrada. |
| 18 | Armário ou estação de acesso multifator | RFID, teclado, OLED, servo ou relé, PIR, buzzer, Wi-Fi | Exigir cartão autorizado e PIN, detectar aproximação, acionar uma trava protótipo e disponibilizar um registro de acesso no navegador. |
| 19 | Central pessoal de automação de mesa | OLED, joystick ou teclado, sensores, LEDs, buzzer, Wi-Fi | Combinar temporizadores, condições do ambiente, lembretes, jogos, alertas de movimento e controles em um único sistema. |

### Projetos práticos especialmente úteis

#### Estação Pomodoro e lembretes

Recursos possíveis:

- duração configurável para trabalho e pausas;
- contagem regressiva no OLED e indicação de status por LED RGB;
- modos silencioso e sonoro;
- sincronização de relógio via Wi-Fi;
- estatísticas de sessões concluídas;
- menus de configuração via joystick ou teclado.

#### Painel de conforto do ambiente

Exiba temperatura, umidade, luminosidade e movimentos recentes. O ESP32 pode oferecer uma página local adaptada a dispositivos móveis enquanto o OLED apresenta um resumo sempre visível.

#### Luz noturna automática

Use o LDR para estimar a luminosidade ambiente e aumentar ou diminuir gradualmente o brilho de um LED. Permita que o potenciômetro controle o limiar de acionamento e adicione histerese para evitar que a luz fique piscando perto desse limiar.

#### Rastreador de hábitos com RFID

Associe cada cartão ou tag a uma atividade, como exercício, medicação, estudo, chegada ou saída. Aproximar uma tag registra o evento e confirma no OLED. Uma página Wi-Fi local pode exibir as atividades recentes.

#### Assistente de distância para estacionamento

Exiba a distância no OLED, represente a proximidade com o conjunto de LEDs e torne o buzzer cada vez mais urgente perto do ponto de parada escolhido. Use o teclado ou joystick para configurar as distâncias de alerta.

#### Ventilador controlado por temperatura

Permita velocidade automática conforme a temperatura e velocidade manual pelo potenciômetro. Exiba a temperatura atual e a velocidade solicitada, e imponha uma velocidade mínima de partida para reduzir o risco de travamento do motor.

#### Central de automação de mesa

Um menu OLED controlado por joystick poderia incluir:

- relógio e temporizador Pomodoro;
- condições do ambiente;
- controles da luz noturna;
- histórico de movimento;
- registro de hábitos por RFID;
- jogos de reação e joystick;
- controle remoto IR;
- controles de motor ou servo;
- configurações de Wi-Fi e painel no navegador.

Construa e teste cada recurso como um módulo MicroPython independente antes de integrá-los.

### Progressão recomendada para a trilha prática

1. Luz de notificação
2. Jogo de tempo de reação
3. Temporizador Pomodoro
4. Indicador de conforto do ambiente
5. Luz noturna automática
6. Assistente de estacionamento
7. Jogo OLED com joystick
8. Painel de ambiente via Wi-Fi
9. Rastreador de hábitos com RFID
10. Ventilador controlado por temperatura
11. Trava com teclado
12. Estação de acesso multifator ou central de automação de mesa

## Limites e cuidados práticos compartilhados

- Os sinais dos GPIOs do ESP32 são de **3,3 V**. Não aplique diretamente um sinal de 5 V a um GPIO.
- Proteja o ESP32 do sinal Echo de 5 V do HC-SR04 usando redução de nível adequada.
- Use um resistor em série em cada canal de LED.
- Não alimente motores, bobinas de relé ou servos muito carregados diretamente por GPIO.
- Use o L293D para o motor CC e a placa ULN2003 para o motor de passo.
- Alimente os atuadores com uma fonte de baixa tensão apropriada e conecte o terra dessa fonte ao terra do ESP32.
- Durante o aprendizado, use o relé somente com cargas de baixa tensão seguras; não conecte tensão de rede elétrica.
- Teste cada módulo separadamente antes de combinar os circuitos.
- Registre um mapa completo de pinos antes de montar um projeto com vários módulos. Os exemplos fornecidos reutilizam frequentemente GPIO5, GPIO18, GPIO19, GPIO21 e GPIO22.
- Quando Wi-Fi e leitura analógica forem usados simultaneamente, GPIO34 e GPIO35 são pinos ADC1 convenientes, somente de entrada.
- Comece os experimentos RFID com operações somente de leitura. Algumas operações de exemplo podem alterar permanentemente cartões compatíveis.
- Projetos motorizados podem exigir um suporte mecânico simples ou caixa, mesmo que o protótipo eletrônico use apenas os recursos do kit.
