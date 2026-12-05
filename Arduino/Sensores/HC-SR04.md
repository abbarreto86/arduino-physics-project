# Sensor Ultrassônico HC-SR04
---

## 1. Introdução
O **HC-SR04** é um sensor ultrassônico de distância. Ele estima a distância até um objeto medindo o intervalo de tempo entre a emissão de uma onda sonora de alta frequência e a recepção do eco refletido pelo objeto.

![Sensor HC-SR04](imgs/hc_sr04.png)

Seu funcionamento envolve ondas mecânicas, propagação do som, reflexão, medida de tempo e incerteza experimental. Em atividades de Física, pode ser usado para estudar velocidade de propagação, movimento, calibração e análise de dados.

## 2. Princípio de funcionamento
O módulo possui dois *transdutores*[^1]: 

[^1]: O transdutor é um dispositivo que transforma um tipo de energia em outro. Ele pode converter, por exemplo, uma magnitude física, como posição, velocidade temperatura, luz, entre outras, em um sinal elétrico normalizado. Essa propriedade é utilizada principalmente por sensores.

-   **Transmissor:** converte um sinal elétrico em uma onda sonora
    ultrassônica.
-   **Receptor:** converte parte da onda sonora recebida em um sinal
    elétrico.

Em uma medição típica, o microcontrolador envia um pulso ao pino **TRIG** (Transmissor). O módulo emite uma sequência curta de ultrassom, geralmente próxima de **40kHz**. A onda se propaga pelo ar, encontra um objeto, é parcialmente refletida e retorna ao receptor.

O pino **ECHO** (Receptor) fornece um pulso elétrico cuja duração representa o tempo entre a emissão e a recepção do eco. Esse tempo corresponde ao percurso de ida e volta, não apenas à distância entre o sensor e o objeto.

![Esquema do funcionamento do HC-SR04](imgs/ultrassonico.png)

## 3. A física do ultrassom
### 3.1 Ondas sonoras
O som é uma **onda mecânica**, pois necessita de um meio material para se propagar. No ar, é uma onda longitudinal, ou seja, as partículas do meio oscilam predominantemente na direção de propagação da onda.

A frequência utilizada pelo HC-SR04 é aproximadamente 40kHz, acima do limite superior convencional da audição humana (cerca de 20kHz). Por isso, é denominada **ultrassom**.

A velocidade de propagação, a frequência e o comprimento de onda relacionam-se por:

$$ v_{\text{som}} = \lambda f $$

onde $v_{\text{som}}$ é a velocidade do som, $\lambda$ é o comprimento de onda e $f$ é a frequência. 

Para $f=40.000$Hz e $v_{\text{som}}\approx 343$m/s. Dessa forma, temos que

$$ \lambda \equiv \frac{343\text{m/s}}{40.000\text{Hz}} \approx 8,6\times 10^{-3}m$$

O comprimento de onda $\lambda$ é, portanto, de aproximadamente **8,6mm**.

### 3.2 Velocidade do som e temperatura
A velocidade do som no ar depende das propriedades do meio e varia principalmente com a temperatura. Para temperaturas usuais, pode-se utilizar a aproximação

$$ \boxed{v(T) \approx 331,3 + 0,606T} $$

Quando a temperatura aumenta, a velocidade do som também aumenta. Para um objeto parado à mesma distância, o tempo de ida e volta diminui. Se o programa utilizar uma velocidade fixa, a variação de temperatura pode causar erro sistemático na distância calculada.

### 3.3 Reflexão e eco
Ao encontrar um objeto, a onda sonora pode ser parcialmente refletida, absorvida ou transmitida. O sensor depende da parcela refletida que retorna ao receptor.

A qualidade do eco depende de fatores como:

-   distância entre o sensor e o objeto;
-   tamanho e orientação da superfície;
-   material e rugosidade;
-   geometria de emissão e recepção;
-   presença de outros objetos que também refletem o som.

Uma superfície grande e aproximadamente perpendicular ao eixo do sensor tende a produzir um eco mais favorável. Uma superfície inclinada pode refletir a onda para longe do receptor.

## 4. Equação para determinar a distância
A relação entre deslocamento, velocidade e intervalo de tempo é:

$$ \Delta s = v_{\text{som}}\Delta t $$

Como o som percorre a distância de ida e a distância de volta, o percurso total é $2d$:

$$ 2d = v_{\text{som}}\Delta t$$

Logo, a distância entre o sensor e o objeto é:

$$ \boxed{d = \frac{v_{\text{som}}\Delta t}{2}}$$

O fator 2 é indispensável porque o tempo medido corresponde ao trajeto completo de ida e volta.

### Exemplo
Considere temperatura de 20°C, velocidade do som $v_{\text{som}}\approx343,4\text{m/s}$ e tempo de eco $\Delta t = 2,00\text{ms}$. Logo,

$$ d = \frac{(343,4\text{m/s})(2,00\times10^{-3} s)}{2} \approx 0,343\text{m}$$

Assim, o objeto está a aproximadamente **34,3 cm** do sensor.

## 5. O papel dos pinos do módulo
| Pino | Função      | Interpretação |
| ---  | ---         | ---           |
| VCC  | Alimentação | Alimenta o circuito, normalmente com 5V |
| TRIG | Disparo     | Recebe o pulso que inicia uma medição |
| ECHO | Resposta    | Pulso cuja duração representa o tempo de voo |
| GND  | Referência elétrica | Referência comum do circuito | 

O nível alto do ECHO **não é a onda sonora**: é um sinal elétrico digital que codifica temporalmente a medida.

> **Atenção elétrica:** muitos módulos HC-SR04 alimentados com 5V também fornecem aproximadamente 5 V no pino ECHO. Os GPIOs do ESP32 são, em geral, compatíveis com sinais de 3,3 V, não devendo receber diretamente 5V. Utilize divisor de tensão ou conversor de nível lógico apropriado e confira as especificações da placa.

## 6. Limites e fontes de erro
O HC-SR04 é útil em demonstrações e medidas em condições controladas,
mas não é um instrumento de precisão universal.  
|Fonte de erro | Efeito possível | Como investigar ou reduzir |
| ---  | ---         | ---           |
|Temperatura do ar|Altera a velocidade do som | Medir a temperatura corrigir $v(T)$ |
|Resolução temporal|Limita a variação mínima detectável|Repetir medidas e avaliar o temporizador|
|Atrasos eletrônicos | Introduzem deslocamento sistemático | Calibrar com distâncias conhecidas|
|Inclinação da superfície|Pode desviar o eco|Manter o alvo aproximadamente perpendicular|
|Alvo pequeno ou irregular | Eco fraco ou instável | Usar alvo plano e de dimensões adequadas|
|Objetos próximos|Podem gerar ecos concorrentes | Organizar o ambiente|
|Movimento do alvo | Altera a distância durante a medida | Fixar o alvo ou estudar o movimento|
|Limites de alcance | Podem causar leituras inválidas | Respeitar a faixa de operação|

A faixa frequentemente anunciada é de aproximadamente **2 cm a 400 cm**. Esses valores são nominais; o desempenho real depende do alvo, do ambiente, da alimentação e da versão do módulo.

## 7. Incerteza experimental

A distância depende do tempo medido e da velocidade do som por $d = vt/2$. Se as incertezas de $v$ e $t$ forem independentes, uma estimativa da incerteza combinada, $u(d)$, é dada por

$$ u(d) = \sqrt{[u_v(d)]^2 + u_t(d)]^2} $$

onde 

$$ u_v(d) = \left|\frac{\partial d}{\partial v}\right|u(v) \equiv \frac{tu(v)}{2}\quad\quad   \text{e} \quad\quad  u_t(d) = \left|\frac{\partial d}{\partial t}\right|u(t) \equiv \frac{vu(t)}{2} $$

sendo $u(v)$ e $u(t)$ a incerteza na velocidade do som e no tempo respectivamente.


### 7.1 Repetição de medidas

Para uma distância fixa, realize $N$ leituras $d_i$. A média é dada por

$$ \bar{d} = \frac{1}{N}\sum_{i=1}^{N}d_i $$

O desvio padrão amostral é:

$$ \sigma = \sqrt{\left(\frac{1}{N-1}\right)\sum_{i=1}^{N}(d_i-\bar{d})^2}$$

> A média ajuda a estimar a **distância** e o desvio padrão descreve a **dispersão**. Repetir medidas reduz a influência de flutuações aleatórias na média, mas não elimina erros sistemáticos.

## 8. Propostas de experimentos de Física

### Experimento 1: Calibração do sensor
**Objetivo:** verificar a relação entre distância real e distância indicada.

**Materiais:** 
- HC-SR04;
- Arduino;
- régua ou trena;
- alvo plano;
- cabos.

**Procedimento:**

1.  Fixe o sensor em uma posição.
2.  Coloque o alvo a uma distância conhecida.
3.  Registre várias leituras.
4.  Repita para diferentes distâncias.
5.  Calcule a média e o desvio padrão de cada conjunto.
6.  Compare a medida do sensor com a distância de referência.

**Análise:** construa um gráfico da distância indicada em função da distância de referência. Uma reta próxima de $y=x$ indica concordância. Um deslocamento aproximadamente constante pode indicar **erro de zero**[^2]; uma inclinação diferente de 1 pode indicar **erro de escala**[^3].
[^2]: O erro de zero (ou erro de offset) é um erro sistemático que ocorre quando um instrumento apresenta uma leitura diferente de zero mesmo quando a grandeza que deveria medir é zero.
[^3]: O erro de escala ocorre quando as medidas apresentam um desvio que aumenta ou diminui proporcionalmente ao valor medido. Diferentemente do erro de zero, que provoca um deslocamento aproximadamente constante, o erro de escala altera a relação entre o valor real e o valor indicado pelo instrumento.

> **Aplicação didática:** no experimento com HC-SR04, os estudantes podem investigar se as discrepâncias nas medidas decorrem de erro de zero, erro de escala ou de ambos. Isso  ermite introduzir calibração instrumental e ajuste linear experimental.

### Experimento 2: Influência da temperatura
**Objetivo:** investigar como a temperatura afeta a distância calculada.

**Materiais adicionais:** 
- termômetro ou sensor de temperatura, por exemplo, DHT11.

**Procedimento:**

1.  Mantenha o alvo em uma distância fixa.
2.  Registre temperatura e tempo de eco.
3.  Repita em condições de temperatura diferentes, sem alterar a     geometria.
4.  Compare o cálculo com velocidade fixa e com a correção $v(T)$.

**Análise:** verifique se a correção melhora a concordância com a distância de referência. O DHT11 pode servir para uma demonstração, mas sua exatidão e resolução devem ser consideradas.

### Experimento 3: Reflexão ultrassônica
**Objetivo:** investigar como orientação e material do alvo influenciam o eco.

**Procedimento:**

1.  Fixe o sensor e mantenha aproximadamente constante a distância.
2.  Teste placas planas em diferentes ângulos.
3.  Compare materiais e superfícies.
4.  Registre a frequência de leituras válidas e a dispersão das distâncias.

**Análise:** relacione a qualidade do eco à orientação e às propriedades de reflexão e absorção do material.

### Experimento 4: Movimento de um objeto
**Objetivo:** obter a posição de um objeto em função do tempo.

**Procedimento:**

1.  Posicione um objeto diante do sensor.
2.  Faça-o aproximar-se ou afastar-se em trajetória aproximadamente retilínea.
3.  Registre distância e tempo em intervalos regulares.
4.  Construa o gráfico posição versus tempo.

**Análise:** estime a velocidade pela inclinação do gráfico em um trecho aproximadamente uniforme. Se a inclinação variar, investigue aceleração e limitações da taxa de amostragem.

## 9. Recomendações para boas medidas
-   Mantenha o sensor firme durante a aquisição.
-   Evite objetos desnecessários entre o sensor e o alvo.
-   Comece usando um alvo grande e perpendicular ao eixo do sensor.
-   Aguarde intervalo adequado entre medições para evitar ecos     sucessivos.
-   Sinalize leituras inválidas; não as interprete automaticamente como distância zero.
-   Registre a temperatura ambiente.
-   Compare os resultados com uma régua ou trena.
-   Faça séries de medidas, não apenas uma leitura.
-   Verifique a tensão do **ECHO** antes de conectar ao microcontrolador.

## 10. Síntese
O HC-SR04 mede distâncias pelo **tempo de voo de uma onda ultrassônica**. O módulo emite um sinal sonoro, recebe o eco refletido e fornece um pulso elétrico cuja duração está relacionada ao tempo de propagação.

A equação central é:

$$\boxed{d=\frac{v_{\text{som}}\Delta t}{2}}$$

A compreensão física do instrumento exige considerar que:

1.  o som é uma onda mecânica e necessita de um meio material;
2.  sua velocidade depende das condições do meio, especialmente da     temperatura;
3.  a onda percorre o caminho de ida e volta;
4.  a reflexão depende da geometria e das propriedades da superfície;
5.  toda medição possui limitações, incertezas e possíveis erros sistemáticos.

O HC-SR04 pode ser utilizado como instrumento didático para estudar ondas, velocidade de propagação, cinemática, calibração e análise de dados experimentais.

## Referências para aprofundamento
-   [HC-SR04: informações técnicas e datasheet](https://cdn.sparkfun.com/datasheets/Sensors/Proximity/HCSR04.pdf);
-   [Documentação oficial Arduino](https://docs.arduino.cc/);
-   Halliday, Resnick e Walker. *Fundamentos de Física: Gravitação, Ondas e Termodinâmica*. Vol. 2;
-   Tipler e Mosca. *Física para Cientistas e Engenheiros* Vol. 1.
