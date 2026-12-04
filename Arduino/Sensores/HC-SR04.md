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

![Esquema do funcionamento do HC-SR04](imgs\ultrassonico.png)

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
Ao encontrar um objeto, a onda sonora pode ser parcialmente refletida,
absorvida ou transmitida. O sensor depende da parcela refletida que
retorna ao receptor.

A qualidade do eco depende de fatores como:

-   distância entre o sensor e o objeto;
-   tamanho e orientação da superfície;
-   material e rugosidade;
-   geometria de emissão e recepção;
-   presença de outros objetos que também refletem o som.

Uma superfície grande e aproximadamente perpendicular ao eixo do sensor
tende a produzir um eco mais favorável. Uma superfície inclinada pode
refletir a onda para longe do receptor.

## 4. Equação para determinar a distância

A relação entre deslocamento, velocidade e intervalo de tempo é:

\[ `\Delta `{=tex}s = c,`\Delta `{=tex}t \]

Como o som percorre a distância de ida e a distância de volta, o
percurso total é (2d):

\[ 2d = c,t \]

Logo, a distância entre o sensor e o objeto é:

\[ `\boxed{d = \frac{c\,t}{2}}`{=tex} \]

O fator 2 é indispensável porque o tempo medido corresponde ao trajeto
completo de ida e volta.

### Exemplo

Considere temperatura de 20 °C, velocidade do som
(c`\approx343{,}`{=tex}4 `\text{m/s}`{=tex}) e tempo de eco
(t=2{,}00 `\text{ms}`{=tex}).

\[ t=2{,}00`\times10`{=tex}\^{-3} `\text{s}`{=tex} \]

\[ d=`\frac{343{,}4(2{,}00\times10^{-3})}{2}`{=tex}
`\approx0{,}`{=tex}343 `\text{m}`{=tex} \]

Assim, o objeto está a aproximadamente **34,3 cm** do sensor.

### 4.1 Cálculo com tempo em microssegundos

Se (t) estiver em microssegundos e a distância for desejada em
centímetros:

\[ d\_{`\text{cm}`{=tex}}=`\frac{c\,t_{\mu s}}{20\,000}`{=tex} \]

Para (c`\approx343`{=tex} `\text{m/s}`{=tex}):

\[ d\_{`\text{cm}`{=tex}}`\approx`{=tex}`\frac{t_{\mu s}}{58{,}3}`{=tex}
\]

Uma aproximação comum em exemplos de programação é:

\[ `\boxed{d_{\text{cm}}\approx\frac{t_{\mu s}}{58}}`{=tex} \]

Essa expressão supõe velocidade do som próxima de 343 m/s e não corrige
a temperatura.

## 5. O papel dos pinos do módulo

  Pino   Função                Interpretação
  ------ --------------------- ----------------------------------------------
  VCC    Alimentação           Alimenta o circuito, normalmente com 5 V
  TRIG   Disparo               Recebe o pulso que inicia uma medição
  ECHO   Resposta              Pulso cuja duração representa o tempo de voo
  GND    Referência elétrica   Referência comum do circuito

O nível alto do ECHO **não é a onda sonora**: é um sinal elétrico
digital que codifica temporalmente a medida.

> **Atenção elétrica:** muitos módulos HC-SR04 alimentados com 5 V
> também fornecem aproximadamente 5 V no pino ECHO. Os GPIOs do ESP32
> são, em geral, compatíveis com sinais de 3,3 V, não devendo receber
> diretamente 5 V. Utilize divisor de tensão ou conversor de nível
> lógico apropriado e confira as especificações da placa.

## 6. Limites e fontes de erro

O HC-SR04 é útil em demonstrações e medidas em condições controladas,
mas não é um instrumento de precisão universal.

  -----------------------------------------------------------------------
  Fonte de erro           Efeito possível         Como investigar ou
                                                  reduzir
  ----------------------- ----------------------- -----------------------
  Temperatura do ar       Altera a velocidade do  Medir a temperatura e
                          som                     corrigir (c(T))

  Resolução temporal      Limita a variação       Repetir medidas e
                          mínima detectável       avaliar o temporizador

  Atrasos eletrônicos     Introduzem deslocamento Calibrar com distâncias
                          sistemático             conhecidas

  Inclinação da           Pode desviar o eco      Manter o alvo
  superfície                                      aproximadamente
                                                  perpendicular

  Alvo pequeno ou         Eco fraco ou instável   Usar alvo plano e de
  irregular                                       dimensões adequadas

  Objetos próximos        Podem gerar ecos        Organizar o ambiente
                          concorrentes            

  Movimento do alvo       Altera a distância      Fixar o alvo ou estudar
                          durante a medida        o movimento

  Limites de alcance      Podem causar leituras   Respeitar a faixa de
                          inválidas               operação
  -----------------------------------------------------------------------

A faixa frequentemente anunciada é de aproximadamente **2 cm a 400 cm**.
Esses valores são nominais; o desempenho real depende do alvo, do
ambiente, da alimentação e da versão do módulo.

## 7. Incerteza experimental

A distância depende do tempo medido e da velocidade do som:

\[ d=`\frac{ct}{2}`{=tex} \]

Se as incertezas de (c) e (t) forem independentes, uma estimativa da
incerteza combinada é:

\[ u(d)=`\frac{1}{2}`{=tex}`\sqrt{(t\,u(c))^2+(c\,u(t))^2}`{=tex} \]

Se a incerteza de (c) for desprezível em comparação com a incerteza
temporal:

\[ u(d)`\approx`{=tex}`\frac{c}{2}`{=tex}u(t) \]

Para (c`\approx343`{=tex} `\text{m/s}`{=tex}) e incerteza temporal de
(10 `\mu `{=tex}s):

\[ u(d)`\approx`{=tex}`\frac{343}{2}`{=tex}(10`\times10`{=tex}\^{-6})
`\approx1{,}`{=tex}7 `\text{mm}`{=tex} \]

Esse valor considera somente a contribuição temporal. Calibração,
geometria e reflexão também podem contribuir para a incerteza total.

### 7.1 Repetição de medidas

Para uma distância fixa, realize (N) leituras (d_i). A média é:

\[ `\bar `{=tex}d=`\frac{1}{N}`{=tex}`\sum`{=tex}\_{i=1}\^{N}d_i \]

O desvio padrão amostral é:

\[ s=`\sqrt{\frac{\sum_{i=1}^{N}(d_i-\bar d)^2}{N-1}}`{=tex} \]

A média ajuda a estimar a distância e o desvio padrão descreve a
dispersão. Repetir medidas reduz a influência de flutuações aleatórias
na média, mas não elimina erros sistemáticos.

## 8. Propostas de experimentos de Física

### Experimento 1 --- Calibração do sensor

**Objetivo:** verificar a relação entre distância real e distância
indicada.

**Materiais:** HC-SR04, Arduino ou ESP32, régua ou trena, alvo plano e
cabos.

**Procedimento:**

1.  Fixe o sensor em uma posição.
2.  Coloque o alvo a uma distância conhecida.
3.  Registre várias leituras.
4.  Repita para diferentes distâncias.
5.  Calcule a média e o desvio padrão de cada conjunto.
6.  Compare a medida do sensor com a distância de referência.

**Análise:** construa um gráfico da distância indicada em função da
distância de referência. Uma reta próxima de (y=x) indica concordância.
Um deslocamento aproximadamente constante pode indicar erro de zero; uma
inclinação diferente de 1 pode indicar erro de escala.

### Experimento 2 --- Influência da temperatura

**Objetivo:** investigar como a temperatura afeta a distância calculada.

**Materiais adicionais:** termômetro ou sensor de temperatura, por
exemplo, DHT11.

**Procedimento:**

1.  Mantenha o alvo em uma distância fixa.
2.  Registre temperatura e tempo de eco.
3.  Repita em condições de temperatura diferentes, sem alterar a
    geometria.
4.  Compare o cálculo com velocidade fixa e com a correção (c(T)).

**Análise:** verifique se a correção melhora a concordância com a
distância de referência. O DHT11 pode servir para uma demonstração, mas
sua exatidão e resolução devem ser consideradas.

### Experimento 3 --- Reflexão ultrassônica

**Objetivo:** investigar como orientação e material do alvo influenciam
o eco.

**Procedimento:**

1.  Fixe o sensor e mantenha aproximadamente constante a distância.
2.  Teste placas planas em diferentes ângulos.
3.  Compare materiais e superfícies.
4.  Registre a frequência de leituras válidas e a dispersão das
    distâncias.

**Análise:** relacione a qualidade do eco à orientação e às propriedades
de reflexão e absorção do material.

### Experimento 4 --- Movimento de um objeto

**Objetivo:** obter a posição de um objeto em função do tempo.

**Procedimento:**

1.  Posicione um objeto diante do sensor.
2.  Faça-o aproximar-se ou afastar-se em trajetória aproximadamente
    retilínea.
3.  Registre distância e tempo em intervalos regulares.
4.  Construa o gráfico posição versus tempo.

**Análise:** estime a velocidade pela inclinação do gráfico em um trecho
aproximadamente uniforme. Se a inclinação variar, investigue aceleração
e limitações da taxa de amostragem.

## 9. Recomendações para boas medidas

-   Mantenha o sensor firme durante a aquisição.
-   Evite objetos desnecessários entre o sensor e o alvo.
-   Comece usando um alvo grande e perpendicular ao eixo do sensor.
-   Aguarde intervalo adequado entre medições para evitar ecos
    sucessivos.
-   Sinalize leituras inválidas; não as interprete automaticamente como
    distância zero.
-   Registre a temperatura ambiente.
-   Compare os resultados com uma régua ou trena.
-   Faça séries de medidas, não apenas uma leitura.
-   Verifique a tensão do ECHO antes de conectar ao microcontrolador.

## 10. Síntese

O HC-SR04 mede distâncias pelo **tempo de voo de uma onda
ultrassônica**. O módulo emite um sinal sonoro, recebe o eco refletido e
fornece um pulso elétrico cuja duração está relacionada ao tempo de
propagação.

A equação central é:

\[ `\boxed{d=\frac{c\,t}{2}}`{=tex} \]

A compreensão física do instrumento exige considerar que:

1.  o som é uma onda mecânica e necessita de um meio material;
2.  sua velocidade depende das condições do meio, especialmente da
    temperatura;
3.  a onda percorre o caminho de ida e volta;
4.  a reflexão depende da geometria e das propriedades da superfície;
5.  toda medição possui limitações, incertezas e possíveis erros
    sistemáticos.

O HC-SR04 pode ser utilizado como instrumento didático para estudar
ondas, velocidade de propagação, cinemática, calibração e análise de
dados experimentais.

## Referências para aprofundamento

-   [HC-SR04 --- informações técnicas e
    datasheet](https://cdn.sparkfun.com/datasheets/Sensors/Proximity/HCSR04.pdf)
-   [Documentação oficial Arduino](https://docs.arduino.cc/)
-   Halliday, Resnick e Walker. *Fundamentos de Física --- Volume 2:
    Gravitação, Ondas e Termodinâmica*.
-   Tipler e Mosca. *Física para Cientistas e Engenheiros --- Volume 1*.
