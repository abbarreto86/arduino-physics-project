# Introdução
Você está pronto para explorar o mundo da **Física** com o Arduino Science Kit? Vamos começar conhecendo os sensores e as ferramentas que você usará para medir dados em muitos experimentos novos e empolgantes.

Aprenda a pensar como um cientista e vivencie o método científico explorando forças e movimento, ondas e oscilações, energia e propriedades da matéria. Você aprenderá a coletar dados brutos com o aplicativo Arduino Science Journal, a analisar e interpretar padrões nos dados e a produzir conclusões baseadas em evidências por meio de aulas guiadas e da criação de suas próprias investigações personalizadas e abertas.

## Objetivos de Aprendizagem
Ao concluir esta lição de Primeiros Passos, você será capaz de

- Identificar os sensores e dispositivos do Science Carrier,
- Montar o Science Carrier e os espaçadores (standoffs),
- Conectar um dispositivo móvel com o aplicativo Science Journal ao Science Kit e coletar dados dos sensores.

## Objetivo do Curso
Obrigado por ajudar a inspirar a próxima geração de estudantes de STE(A)M. Com este kit, seus alunos podem explorar a física por meio de experimentos práticos e investigações do mundo real.

Comece pela lição **Primeiros Passos** (Getting Started) para configurar o aplicativo Science Journal e o Science Carrier. Esta introdução apresentará os componentes do kit, os materiais e como registrar dados.

O Science Kit está pronto para uso assim que sai da caixa: não é necessária programação nem experiência com Arduino. Ele foi projetado para enriquecer o seu laboratório de física, permitindo que os alunos observem fenômenos científicos e coletem dados com o sistema multissensor Arduino carrier.

# Lista de Materiais

O **Arduino Science Kit** vem em diversas revisões e variantes ([AKX00045], [AKX00080]). O kit inclui:

* Arduino Science Carrier
* [Arduino® Nano RP2040 Connect](https://docs.arduino.cc/hardware/nano-rp2040-connect) AKX00045 ou [Arduino® Nano ESP32](https://docs.arduino.cc/hardware/nano-esp32/) AKX00080

![](https://courses.arduino.cc/cdn-cgi/image/width=1920,quality=75,format=auto/explore-physics/_assets/projects/00/scikitr3-carrier-differ-rev.png)

**Cabos:**

* Cabo Grove de 4 pinos com trava, 2 unidades, C = 200 mm
* Cabo USB-C©
* Cabo de extremidades distintas de 50 cm – amarelo – garras jacaré em uma ponta, plugue banana na outra
* Cabo de extremidades distintas de 50 cm – azul – garras jacaré em uma ponta, plugue banana na outra
* Cabo de extremidades distintas de 20 cm – preto – garras jacaré em uma ponta, plugue banana na outra
* Cabo de extremidades distintas de 20 cm – vermelho – garras jacaré em uma ponta, plugue banana na outra
* Cabo para o suporte de pilhas com conector JST

**Outros componentes:**

- Elásticos planos – 8 mm x diâmetro
- Tiras de VELCRO®
- Suporte para 4 pilhas AA de 1,5 V
- Suportes de silicone
- Alto-falantes (x2)

![](https://courses.arduino.cc/cdn-cgi/image/width=1920,quality=75,format=auto/explore-physics/_assets/projects/00/prj-00-components.svg)

**O Science Kit [AKX00045] inclui sensores externos:**

- Sensor externo de sonda de temperatura – normalmente usado para medir a temperatura de líquidos e sólidos
- Sensor ultrassônico de distância – para medir a distância até um alvo e a duração do ping-eco

![](https://courses.arduino.cc/cdn-cgi/image/width=1920,quality=75,format=auto/explore-physics/_assets/projects/00/2_1_4_Ultrasonic-sensor.png)

> **AVISO!**
> Como o Science Kit está disponível em várias revisões e variantes, o produto mostrado pode diferir em cor do produto que você recebeu.

# Arduino Science Carrier

O Science Carrier possui um conector micro USB:
![](https://courses.arduino.cc/cdn-cgi/image/width=1920,quality=75,format=auto/explore-physics/_assets/projects/00/usb-cable.png)

O carrier foi projetado para ser **alimentado por USB-C©** com fonte de energia do tipo PS1-PS2 ($<100W$) ou por pilhas.

| **Fonte de alimentação**    | **Potências máximas nominais** |
| --------                    | -------               |
| USB-C©                      | 5V                    |
| 4 pilhas AA                 | 6V                    |
| Pilhas AA recarregáveis     | 4,8V                  |

A temperatura máxima de operação é de 50 graus.

> **AVISO!**
> O Science Carrier nunca deve ser alimentado pelo pino VIN da placa Arduino, pois há risco de danificar o hardware!
> 
> A troca das pilhas deve ser feita sob a supervisão de um adulto. O uso de pilhas diferentes das AA pode danificar o produto. Manuseie as pilhas com cuidado: elas são componentes inflamáveis.

## Dicas para Educadores
Para conduzir as investigações, você usará o Science Carrier para medir diversas grandezas físicas no espaço do laboratório ou no ambiente ao seu redor. Os dados adquiridos pelos sensores são enviados ao aplicativo Science Journal no seu dispositivo móvel. Todo experimento científico exige dados de qualidade, apresentados com clareza, e é exatamente isso que o Science Journal oferece!

Cada experimento acompanha lições que incluem uma tabela para registrar os dados brutos e sugestões de etapas para processar, analisar e avaliar os dados experimentais. Esses resultados também podem ser registrados diretamente no aplicativo, simplesmente discutidos em grupo com os alunos ou transferidos para uma planilha para a construção de gráficos.

> **Nota:**
> Os erros experimentais são considerados por meio do cálculo de valores de incerteza a partir de medições repetidas. A técnica fornece aos alunos uma ferramenta para quantificar a contribuição do erro aleatório em cada conjunto de medições e para considerar o efeito desses erros no resultado do experimento.
>
> As 15 lições podem ser realizadas em qualquer ordem. Considere a grade curricular e o nível dos seus alunos ao planejar o experimento. Se necessário, adapte o experimento às necessidades dos alunos e ao currículo.
> 
> Embora os experimentos das 15 lições sejam voltados a diferentes faixas etárias do Ensino Fundamental II e do Ensino Médio, seções de cada experimento foram concebidas para serem acessíveis a todos os estudantes a partir de 13 anos. Os experimentos podem ser conduzidos de várias maneiras e também podem ser usados para demonstrar diversos fenômenos físicos.

Mais importante ainda, o Science Kit tem como objetivo inspirar, estimular a curiosidade e oferecer aos alunos uma ferramenta avançada para realizar investigações científicas tanto prescritas quanto abertas.
