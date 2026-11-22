# MHS: O Sistema Massa-Mola

Investigar a influência da massa sobre o período de oscilação de um sistema massa-mola.

![MHS: O Sistema Massa-Mola](https://courses.arduino.cc/cdn-cgi/image/width=3840,quality=75,format=auto/explore-physics/_assets/banners/lesson-4.svg)

## Objetivos de Aprendizagem

Ao concluir o experimento, você será capaz de:

* Medir o período de um sistema oscilante
* Realizar uma análise não linear de dados
* Calcular um valor experimental para a constante elástica da mola
* Avaliar a exatidão do experimento

### Conhecimentos prévios

* Período e frequência de uma onda
* Oscilações e movimento harmônico simples
* Propriedades de molas

## Fundamentação

O sistema massa-mola oscila quando é deslocado da sua posição de equilíbrio. O movimento do sistema é um exemplo de movimento harmônico simples (MHS), porque a força que atua sobre a mola sempre restaura o movimento em direção à posição de equilíbrio. Mais especificamente, a força resultante é proporcional ao deslocamento do sistema em relação à posição de equilíbrio e atua em sentido oposto a esse deslocamento.

O deslocamento máximo em relação ao equilíbrio é conhecido como amplitude de oscilação, e o período de oscilação *T* é dado pela relação matemática

$T = 2\pi \sqrt{\frac{m}{k}}$

em que *m* é a massa do sistema massa-mola e *k* é a constante elástica, ou rigidez, da mola. Neste experimento, a massa presa à mola é variada e o período correspondente é medido. A análise dos dados leva a um valor experimental para a constante elástica *k*.

## Demonstração

![Mola e vetores](https://courses.arduino.cc/cdn-cgi/image/width=3840,quality=75,format=auto/explore-physics/_assets/projects/04/p04-experiment-schematic.svg)

## Previsões

O sistema massa-mola oscila quando é deslocado da sua posição de equilíbrio.

Qual é a relação esperada entre o período da mola ($T$) e a massa do sistema ($m$), para uma dada constante elástica ($k$)?

Preveja o efeito do aumento da massa sobre o período de oscilação.

Levando em conta a relação acima, espera-se que você produza um gráfico linearizado. A partir da relação entre período e massa, identifique:

* Quais variáveis precisam ser colocadas no gráfico,
* Uma expressão para a constante elástica ($k$) em termos do coeficiente angular (gradiente) do gráfico linearizado.

## Experimento

### Materiais e Preparação

* Arduino Science Carrier
* Dispositivo com o aplicativo Arduino Science Journal instalado
* Seleção de massas de 100 g
* Mola
* Suporte para massas
* Régua
* Suporte universal (tripé) e garra
* Balança

#### Foco

Investigar a influência da massa sobre o período de oscilação de um sistema massa-mola.

#### Preparação

Crie um novo experimento no aplicativo chamado “MHS”. Selecione e adicione o sensor de **Proximidade** (Proximity) na seção de cartões de sensores.

### Variáveis

#### Variável independente

* Massa total ($m$) do sistema massa-mola

#### Variável dependente

* Período ($T$), tempo para 1 oscilação completa

#### Controles

* Constante elástica ($k$)
* Extensão inicial da mola, ou amplitude ($A$)

### Procedimento experimental

![Massa oscilando acima do carrier](https://courses.arduino.cc/explore-physics/_assets/projects/04/p04-weight-bouncing.gif)

Meça a massa da mola e a massa do suporte para massas.

O sistema massa-mola oscila para cima e para baixo ao realizar um movimento harmônico simples (MHS). O sensor de proximidade do Science Carrier, posicionado abaixo do suporte para massas, é usado para medir a posição do sistema massa-mola oscilante. O sensor de proximidade fornece um valor percentual de 100% para distâncias abaixo de 2 cm do sensor e de 0% para distâncias acima de 15 cm. Sugere-se uma distância entre o sensor e o suporte para massas na faixa de 2 a 8 cm para o experimento. À medida que massas são adicionadas à mola, a posição da garra é elevada para manter o suporte para massas na faixa de 2 a 8 cm.

Como o sistema massa-mola oscila diretamente acima do carrier, é importante garantir que a mola e as massas estejam bem fixadas, para evitar o risco de queda de massas que poderiam danificar o carrier. De acordo com a mola utilizada, considere uma faixa de massas que não a sobrecarregue.

A proximidade medida também varia com características cíclicas, ou periódicas, que permitem medir o período do sistema massa-mola. O sistema massa-mola é liberado com uma amplitude de oscilação de cerca de 2 cm, e os dados de proximidade são capturados ao longo de 10 oscilações, como mostra a figura abaixo.

![Gráfico de proximidade no aplicativo](https://courses.arduino.cc/cdn-cgi/image/width=3840,quality=75,format=auto/explore-physics/_assets/projects/04/p04-proximity-screenshot.svg)

A ferramenta de reprodução (playback) e o cursor são usados para medir o tempo de 10 oscilações completas. Procure coletar dados para pelo menos oito valores diferentes de massa e um total de cinco tentativas para cada massa presa ao sistema.

O GIF a seguir demonstra como usar a ferramenta de reprodução (playback) no aplicativo Science Journal.

![Reprodução (playback) no aplicativo Science Journal](https://courses.arduino.cc/explore-physics/_assets/projects/04/mass-playback.gif)

## Aquisição de Dados

Para registrar, apresentar e analisar os dados de cada experimento:

[**BAIXAR CADERNO DE REGISTRO (LOGBOOK)**](https://courses.arduino.cc/explore-physics/_assets/home/explore-physics-logbook.pdf)

Amplitude inicial da mola:

**Massa do sistema = massa da mola + massa do suporte + massa adicionada**

|  | **Tempo para 10 oscilações** $[s]$ |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **Massa do sistema** $[m/g]$ | **Tentativa 1** | **Tentativa 2** | **Tentativa 3** | **Tentativa 4** | **Tentativa 5** |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |

## Análise de Dados

Converta a unidade de massa de gramas para quilogramas.

O período de oscilação = tempo para 10 ciclos completos / 10.

Para cada conjunto de tentativas, calcule o

* Período médio
* Período máximo
* Período mínimo
* Incerteza no período = $\frac{\max \text{ valor} - \min \text{ valor}}{2}$

| **Massa do sistema** $[m/kg]$ | **Período** $T [s]$ Médio | **Período** $T [s]$ Máx. | **Período** $T [s]$ Mín. | **Período** $T [s]$ Incerteza |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |

A relação entre o período ($T$) e a massa ($m$) é

$T = 2\pi \sqrt{\frac{m}{k}}$

ou seja, o período *T* é proporcional à raiz quadrada da massa, √𝑚.

A equação acima pode ser reescrita como

$T = \frac{2\pi}{\sqrt{k}} \times \sqrt{m}.$

Isso sugere que o período é proporcional à raiz quadrada da massa. Um gráfico do período *T* em função de √𝑚 deve ser linear e passar pela origem.

Complete os cálculos e insira os valores na tabela abaixo antes de construir o gráfico linearizado.

| $\sqrt{m} [(kg)^{1/2}]$ | Período $T[s]$ Médio | Período $T[s]$ Incerteza |
| --- | --- | --- |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |

Construa um gráfico de dispersão do período em função de √*massa*.

Inclua

* Reta de melhor ajuste
* Valor de $R^2$
* Equação da reta de melhor ajuste
* Coeficiente angular (gradiente) da reta de melhor ajuste, com a unidade

Como

$T = \frac{2\pi}{\sqrt{k}} \times \sqrt{m},$

a que você espera que o coeficiente angular da reta de melhor ajuste seja igual?

Use o coeficiente angular para encontrar um valor experimental para *k*, a constante elástica da mola. Inclua uma unidade apropriada.

## Conclusão e Avaliação

O objetivo do experimento era investigar a influência da massa sobre o período de oscilação de um sistema massa-mola. A relação entre o período *T* e a massa do sistema *m*, obtida a partir da equação de melhor ajuste do gráfico período – √*massa*, foi:

Encontre o valor esperado para a constante elástica k. Você pode prender uma massa conhecida à mola, medir a deformação (extensão) e determinar a constante elástica esperada usando k = força/extensão.

Com base no valor experimental de *k*, calcule a diferença percentual entre os valores experimental e esperado usando (valor esperado – valor experimental)/valor esperado × 100%:

* Os dados experimentais concordam com a teoria ou com as expectativas?

O gráfico do período em função de √*massa* deve passar pela origem, embora possa não passar. Identifique esse tipo de erro e explique o efeito desse erro sobre o valor experimental de $k$.

* Se o mesmo experimento fosse repetido na superfície da Lua, onde a intensidade do campo gravitacional é menor, o valor medido do período de oscilação seria diferente?

Retome as previsões feitas anteriormente e use o resultado do experimento para refletir sobre cada uma das suas respostas iniciais.

## Explore Mais

Considere outras formas de medir a posição do sistema massa-mola oscilante. Por exemplo, projete uma barreira de luz (light gate), uma barreira magnética, ou use o sensor externo de distância ultrassônico incluído no Science Kit.

Una duas molas idênticas em série e repita todo o experimento para encontrar a nova constante elástica $k$* da associação.

* Como o novo valor de $k$ se compara ao valor original da mola individual?

Una duas molas idênticas em paralelo e repita todo o experimento para encontrar a nova constante elástica $k$ da associação.

* Como o novo valor de $k$se compara ao valor original da mola individual?
