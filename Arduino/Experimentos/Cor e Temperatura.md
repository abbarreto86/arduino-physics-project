1:30 h

# Cor e Temperatura

Explorar a relação entre a temperatura de cor e a cor de uma superfície.

![Cor e Temperatura](https://courses.arduino.cc/cdn-cgi/image/width=3840,quality=75,format=auto/explore-physics/_assets/banners/lesson-1.svg)

## Objetivos de Aprendizagem

Ao concluir o experimento, você será capaz de:

* Medir a temperatura de cor de superfícies de diferentes cores
* Encontrar uma correlação entre a cor da superfície e a temperatura de cor
* Estimar o comprimento de onda da luz colorida
* Descrever o efeito do comprimento de onda da luz sobre a sua temperatura de cor
* Aplicar a lei do deslocamento de Wien para avaliar a exatidão do experimento

### Conhecimentos prévios

* Propriedades das ondas: frequência e comprimento de onda
* O espectro eletromagnético
* Transferência de energia térmica por radiação

## Fundamentação

A luz é constituída por ondas eletromagnéticas na região visível do espectro eletromagnético, que contém comprimentos de onda, ou cores, que variam do vermelho ao violeta. Embora os seres humanos enxerguem naturalmente a luz visível, existem outros comprimentos de onda, nas regiões de rádio, micro-ondas, infravermelho, ultravioleta, raios X e raios gama do espectro eletromagnético, que não podem ser vistos ou percebidos naturalmente.

Cada parte do espectro eletromagnético tem associados um comprimento de onda, uma frequência, uma energia e uma temperatura de cor. Quanto menor o comprimento de onda, maior a frequência, maior a energia e maior a temperatura de cor. Por exemplo, os raios gama são os mais energéticos, com os menores comprimentos de onda e as maiores frequências, enquanto as ondas de rádio são as menos energéticas, com os maiores comprimentos de onda e as menores frequências.

![Espectro da luz](https://courses.arduino.cc/cdn-cgi/image/width=3840,quality=75,format=auto/explore-physics/_assets/projects/01/L1-IL1-EM-SPECTRUM.svg)

## Demonstração

![Montagem experimental A](https://courses.arduino.cc/cdn-cgi/image/width=3840,quality=75,format=auto/explore-physics/_assets/projects/01/prj-01-schematic-experimental-setup-a.svg)

![Montagem experimental B](https://courses.arduino.cc/cdn-cgi/image/width=3840,quality=75,format=auto/explore-physics/_assets/projects/01/prj-01-schematic-experimental-setup-b.svg)

## Previsões

* Uma superfície vermelha costuma ser percebida como mais quente do que uma superfície azul; no entanto, qual superfície emite mais energia eletromagnética, a vermelha ou a azul?
* Qual tipo de estrela tem maior temperatura superficial, uma gigante vermelha ou uma gigante azul?
* O Sol é uma estrela de classe espectral G, com cromaticidade amarela. Ele é mais quente ou mais frio do que uma anã branca?
* Você diria que a cor da luz refletida por uma superfície depende apenas da cor da luz incidente?

## Experimento

### Materiais e Preparação

* Arduino Science Carrier
* Dispositivo com o aplicativo Arduino Science Journal instalado
* Fonte de luz branca
* Anteparo refletor branco
* Conjunto de filtros vermelho, laranja, amarelo, verde e azul

#### Foco

Explorar a relação entre a cor da superfície, o comprimento de onda e a temperatura de cor.

#### Preparação

Crie um novo experimento no aplicativo chamado “Cor e Temperatura”. Selecione e adicione o sensor de **Temperatura de Cor** (Color Temperature) na seção de cartões de sensores.

### Variáveis

#### Variável independente

* Cor da luz refletida pela superfície

#### Variável dependente

* Temperatura de cor medida da luz refletida

#### Controles

* Intensidade da luz de fundo
* Distância entre a fonte de luz e a superfície refletora
* Posição dos filtros de luz
* Intensidade da luz emitida pela fonte

### Procedimento experimental

Posicione uma fonte de luz, um anteparo refletor branco e um conjunto de filtros vermelho, laranja, amarelo, verde e azul de modo que a luz da fonte atravesse os filtros, seja refletida pelo anteparo e incida sobre o sensor de temperatura de cor do carrier.

![Máquina de luz com papéis de diferentes cores](https://courses.arduino.cc/cdn-cgi/image/width=3840,quality=75,format=auto/explore-physics/_assets/projects/01/prj-01-machine-light.svg)

Embora os filtros de luz possam ser colocados diretamente entre a fonte de luz e o sensor de cor, sem uma superfície refletora, dados de melhor qualidade podem ser coletados com o uso do anteparo refletor branco. Alternativamente, superfícies coloridas podem ser fixadas ao anteparo, dispensando o uso de filtros coloridos.

![Superfície refletora de luz](https://courses.arduino.cc/cdn-cgi/image/width=3840,quality=75,format=auto/explore-physics/_assets/projects/01/prj-01-carrier-light.svg)

Comece com o filtro vermelho ou a superfície vermelha. Registre os dados de temperatura de cor refletida pela superfície durante um intervalo de 20 segundos. Repita a mesma medição mais quatro vezes. É importante manter a intensidade da luz de fundo no mínimo e fixar as posições da fonte de luz e do anteparo.

![Luz refletida em uma superfície vermelha](https://courses.arduino.cc/cdn-cgi/image/width=3840,quality=75,format=auto/explore-physics/_assets/projects/01/prj-01-red-paper.svg)

Continue o processo acima para toda a gama de filtros coloridos (laranja, amarelo, verde e azul) ou de superfícies coloridas, e registre os dados após cada conjunto de medições.

## Aquisição de Dados

Para registrar, apresentar e analisar os dados de cada experimento:

[**BAIXAR CADERNO DE REGISTRO (LOGBOOK)**](https://courses.arduino.cc/explore-physics/_assets/home/explore-physics-logbook.pdf)

![Gráfico de dados de temperatura de cor obtido no aplicativo](https://courses.arduino.cc/cdn-cgi/image/width=3840,quality=75,format=auto/explore-physics/_assets/projects/01/prj-01-color-temp-screenshot.svg)

Observe que a temperatura de cor é expressa na unidade de temperatura absoluta, o kelvin. A temperatura em graus Celsius pode ser obtida subtraindo-se 273 da temperatura absoluta. Por exemplo, 4000 K = 4000 – 273 = 3727 °C.

| **Cor da luz refletida** | **Temp. de cor** $[K]$  Tentativa 1 | **Temp. de cor** $[K]$  Tentativa 2 | **Temp. de cor** $[K]$ Tentativa 3 | **Temp. de cor** $[K]$  Tentativa 4 | **Temp. de cor** $[K]$ Tentativa 5 |
| --- | --- | --- | --- | --- | --- |
| Vermelho |  |  |  |  |  |
| Laranja |  |  |  |  |  |
| Amarelo |  |  |  |  |  |
| Verde |  |  |  |  |  |
| Azul |  |  |  |  |  |

## Análise de Dados

Para cada conjunto de tentativas, calcule a

* Temperatura de cor média
* Temperatura de cor máxima
* Temperatura de cor mínima
* Incerteza na temperatura de cor = $\frac{\max\text{valor}-\min\text{valor}}{2}$

**Temperatura de cor**[K]

| **Cor da luz refletida** | Média | Máx. | Mín. | Incerteza |
| --- | --- | --- | --- | --- |
| Vermelho |  |  |  |  |
| Laranja |  |  |  |  |
| Amarelo |  |  |  |  |
| Verde |  |  |  |  |
| Azul |  |  |  |  |

Construa um gráfico de barras mostrando a temperatura de cor média para as diferentes cores de luz refletida. Insira o gráfico no caderno de registro (logbook).

Comente qualquer padrão observado nos dados exibidos no gráfico.

Com base em dados da Sociedade Internacional de Óptica e Fotônica (SPIE), os comprimentos de onda aproximados das luzes de diferentes cores são apresentados na tabela abaixo. A unidade nanômetro (nm) corresponde a 10⁻⁹ metros. <https://spie.org/publications/pm105_11_color?SSO=1>

| Cor | **Faixa de comprimentos de onda em nanômetros** | **Comprimento de onda médio em nanômetros** |
| --- | --- | --- |
| Vermelho | 625-740 | (740 + 625)/2 = |
| Laranja | 580-625 |  |
| Amarelo | 565-580 |  |
| Verde | 520-565 |  |
| Azul | 430-500 |  |

Calcule o comprimento de onda médio para cada uma das cores.

Insira os dados de comprimento de onda médio e de temperatura de cor na tabela abaixo.

| Cor | **Comprimento de onda médio** $[nm]$ | **Temperatura de cor média** [K] |
| --- | --- | --- |
| Vermelho |  |  |
| Laranja |  |  |
| Amarelo |  |  |
| Verde |  |  |
| Azul |  |  |

## Conclusão e Avaliação

* Descreva o efeito da cor da luz sobre o seu comprimento de onda.
* Descreva o efeito da cor da luz sobre a sua temperatura de cor.
* Descreva o efeito do comprimento de onda da luz sobre a sua temperatura de cor.

Quando uma substância é aquecida, ela emite ondas eletromagnéticas. Quando suficientemente aquecida, a substância emite ondas eletromagnéticas com comprimentos de onda visíveis. É o que acontece, por exemplo, quando um metal é aquecido: primeiro ele emite radiação infravermelha, depois passa a brilhar em vermelho, laranja e, por fim, em branco.

A lei do deslocamento de Wien para a radiação de corpo negro afirma que o comprimento de onda de pico emitido é inversamente proporcional à temperatura absoluta. Em outras palavras, quanto mais quente o objeto, menores os comprimentos de onda emitidos e maior a sua temperatura de cor.

A lei do deslocamento de Wien relaciona o comprimento de onda de pico ($\lambda_{\text{pico}}$) da radiação de corpo negro emitida com a temperatura superficial em kelvin (*T*) por meio de

$\lambda_{\text{pico}} = \frac{2{,}9\times 10^{-3}}{T}.$

Embora a superfície refletora não se comporte como um corpo negro perfeito, a lei do deslocamento de Wien pode ser usada para modelar a relação entre o comprimento de onda de pico (o comprimento de onda ou a cor em que a maior parte da radiação é emitida) e a temperatura superficial ou temperatura de cor.

Verifique se os dados experimentais concordam com a lei do deslocamento de Wien.

Retome as previsões feitas anteriormente e use o resultado do experimento para refletir sobre cada uma das suas respostas iniciais.

## Explore Mais

Substitua o anteparo branco por um anteparo vermelho, verde ou azul. Visualize e meça a temperatura de cor para a mesma gama de filtros coloridos.

* A cor do anteparo influencia a cor refletida e a sua temperatura de cor?

