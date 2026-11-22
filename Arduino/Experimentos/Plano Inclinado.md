1:30 h

# O Plano Inclinado

Investigar a relação entre a altura da rampa e a aceleração resultante devida à gravidade.

![O Plano Inclinado](https://courses.arduino.cc/cdn-cgi/image/width=3840,quality=75,format=auto/explore-physics/_assets/banners/lesson-2.svg)

## Objetivos de Aprendizagem

Ao concluir o experimento, você será capaz de:

* Medir a componente da aceleração da gravidade ao longo de um plano inclinado
* Distinguir massa de peso
* Aplicar a segunda lei de Newton do movimento
* Deduzir uma relação matemática para a aceleração devida à gravidade ao longo de um plano inclinado
* Calcular um valor experimental para a aceleração da gravidade
* Avaliar a exatidão do experimento

### Conhecimentos prévios

* Componentes de vetores
* Soma de forças
* Massa e peso
* Segunda lei de Newton do movimento

## Fundamentação

Quando um objeto é colocado sobre um plano inclinado, ele fica sujeito a uma força gravitacional, ou peso, dirigida para baixo e paralela ao plano. O peso *W<sub>x</sub>* que atua sobre um objeto de massa *m* ao longo do plano, com ângulo 𝜃 em relação à direção horizontal, é dado por

$W_{x}\,=\,m\,g\,\sin\theta$

em que *g* é a aceleração da gravidade. A força resultante *F* que atua sobre o objeto pode ser expressa como

$F\,=\,W_{x}\,$

ou, pela segunda lei de Newton do movimento,

$m\,a\,=\,m\,g\,\sin\theta$

o que fornece uma expressão para a aceleração *a* do objeto ao longo do plano, dada por

$a\,=\,g\,\sin\theta.$

Em termos da altura da rampa, um ângulo de inclinação maior leva a uma altura maior.

O objetivo do experimento é investigar a relação entre a altura da rampa e a aceleração resultante *a*, devida à gravidade.

## Demonstração

![Demonstração do experimento](https://courses.arduino.cc/cdn-cgi/image/width=3840,quality=75,format=auto/explore-physics/_assets/projects/02/prj-02-experimental-setup-schematic.svg)

## Previsões

* Se você soltar um objeto de determinada altura e deixá-lo cair livremente, qual você espera que seja a sua aceleração?
* O que faz o objeto acelerar?
* Você acha que a massa terá influência sobre a aceleração do objeto?
* Como no plano inclinado de Galileu, o ângulo de inclinação deve influenciar a aceleração de um objeto ao longo do plano?
* Qual você espera que seja a aceleração ao longo do plano se ele estiver sobre uma superfície horizontal, com ângulo de zero grau?
* Considere o caso em que a rampa é elevada de modo que o ângulo de inclinação seja de 90 graus. Qual você espera que seja a aceleração ao longo do plano?

## Experimento

### Materiais e Preparação

* Arduino Science Carrier
* Dispositivo com o aplicativo Arduino Science Journal instalado
* Plano inclinado/trilho
* Mecanismo para variar a altura do plano/trilho
* Régua/fita métrica
* Balança

#### Foco

Investigar o efeito da altura da rampa sobre a aceleração devida à gravidade ao longo do plano.

#### Preparação

Crie um novo experimento no aplicativo chamado “Plano Inclinado”. Selecione e adicione o sensor **Acelerômetro Y** (Accelerometer Y) na seção de cartões de sensores.

Meça a massa *m* do carrier com os espaçadores (standoffs) de silicone.

Meça o comprimento total *L* do plano inclinado.

### Variáveis

#### Variável independente

* Altura da rampa acima da bancada do laboratório, variada por meio da manipulação do ângulo de inclinação

#### Variável dependente

* Componente da aceleração ao longo do plano

#### Controles

* Massa *m* do Science Carrier

* Comprimento total *L* do plano inclinado

### Procedimento experimental

Conecte a fonte de alimentação ao carrier por meio de um cabo USB ou de pilhas.

Coloque o carrier sobre o plano inclinado.

![Ilustração do carrier sobre o plano inclinado](https://courses.arduino.cc/cdn-cgi/image/width=3840,quality=75,format=auto/explore-physics/_assets/projects/02/prj02-inclined-plane.svg)

Fixe o carrier ao trilho para evitar qualquer deslizamento ao longo do plano.

Posicione o trilho na horizontal, com ângulo de inclinação de 0°. Registre os dados de aceleração durante um intervalo de 20 segundos.

Eleve a rampa às alturas de 2 cm, 4 cm, 6 cm, 8 cm, 10 cm, 12 cm, 14 cm, 16 cm, 18 cm e 20 cm, registrando os dados de aceleração, em intervalos de 20 segundos, para cada uma das alturas. Por razões práticas, você pode usar uma faixa de alturas diferente, com intervalos fixos.

Repita a medição da aceleração, em cada altura, mais quatro vezes.

## Aquisição de Dados

Para registrar, apresentar e analisar os dados de cada experimento:

[**BAIXAR CADERNO DE REGISTRO (LOGBOOK)**](https://courses.arduino.cc/explore-physics/_assets/home/explore-physics-logbook.pdf)

Massa do carrier com os espaçadores de silicone:

Comprimento do plano inclinado:

| **Altura da rampa**  **H** **/ cm** | **Aceleração,** a / m·s⁻²  Tentativa 1 | **Aceleração,** a / m·s⁻²  Tentativa 2 | **Aceleração,** a / m·s⁻²  Tentativa 3 | **Aceleração,** a / m·s⁻²  Tentativa 4 | **Aceleração,** a / m·s⁻²  Tentativa 5 |
| --- | --- | --- | --- | --- | --- |
| 0,0 |  |  |  |  |  |
| 2,0 |  |  |  |  |  |
| 4,0 |  |  |  |  |  |
| 6,0 |  |  |  |  |  |
| 8,0 |  |  |  |  |  |
| 10,0 |  |  |  |  |  |
| 12,0 |  |  |  |  |  |
| 14,0 |  |  |  |  |  |
| 16,0 |  |  |  |  |  |
| 18,0 |  |  |  |  |  |
| 20,0 |  |  |  |  |  |

## Análise de Dados

Converta a altura de centímetros para metros.

Para cada conjunto de tentativas, calcule a

* Aceleração média
* Aceleração máxima
* Aceleração mínima
* Incerteza na aceleração =

$\frac{\max\,\text{valor}\,-\,\min\,\text{valor}}{2}$

**Aceleração,** *a / m·s⁻²*

| Altura da rampa, H / m | Média | Máx. | Mín. | Incerteza |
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
|  |  |  |  |  |

Use trigonometria do triângulo retângulo para escrever uma expressão para sen 𝜽 em termos do comprimento *L* e da altura *H*:

Como a aceleração *a* do carrier ao longo do plano, com ângulo de inclinação 𝜽, é dada por

$a\,=\,g\,\sin\theta$

a aceleração *a* pode ser reescrita como

$a\,=\,g\,\frac{H}{L}\,=\,\frac{g}{L}\times H.$

Um gráfico da aceleração *a* (eixo y) em função da altura da rampa *H* (eixo x) deve ser linear, passar pela origem e ter coeficiente angular (gradiente) = *g/L*. Em outras palavras, a aceleração é proporcional à altura da rampa,

$a\,\propto H,$

com constante de proporcionalidade *g/L*.

![Fórmula com altura e comprimento](https://courses.arduino.cc/cdn-cgi/image/width=3840,quality=75,format=auto/explore-physics/_assets/projects/02/prj-02-formula-enlargement.svg)

Construa um gráfico de dispersão da aceleração em função da altura da rampa.

Inclua

* Reta de melhor ajuste
* Valor de R²
* Equação da reta de melhor ajuste
* Coeficiente angular (gradiente) da reta de melhor ajuste, com a unidade

Use o coeficiente angular para encontrar um valor experimental para *g*, a aceleração da gravidade.

## Conclusão e Avaliação

O objetivo do experimento era investigar o efeito da altura da rampa sobre a aceleração devida à gravidade ao longo do plano. Inclua a relação entre a aceleração *a* e a altura *H*, a partir da equação de melhor ajuste do gráfico aceleração-altura:

O valor esperado para *g* é 9,81 m·s⁻². Com base no valor experimental de *g*, calcule a diferença percentual entre os valores experimental e esperado usando (valor esperado – valor experimental)/valor esperado × 100%:

* Os dados experimentais concordam com a teoria ou com as expectativas?

O gráfico da aceleração em função da altura deve passar pela origem, embora possa não passar. Identifique o tipo de erro e explique o efeito desse erro sobre o valor experimental de *g*.

* Explique por que se sugere colocar o carrier sobre os espaçadores (standoffs) no plano inclinado.

Considere a força de atrito entre o carrier e o plano inclinado.

* É possível usar o acelerômetro para medir ângulos?

Retome as previsões feitas anteriormente e use o resultado do experimento para refletir sobre cada uma das suas respostas iniciais.

## Explore Mais

Inverta o sentido do smartphone/tablet sobre o plano inclinado e registre a aceleração. O que acontece com o sinal do valor da aceleração?

As grandezas físicas que dependem da direção são conhecidas como vetores. As grandezas que não dependem da direção são chamadas de escalares. A aceleração da gravidade é uma grandeza escalar ou vetorial?

O Science Carrier pode medir a aceleração não apenas ao longo do eixo y, mas também ao longo dos eixos x e z. Gire o smartphone/tablet e explore qual eixo apresenta variação na aceleração à medida que a altura da rampa aumenta.