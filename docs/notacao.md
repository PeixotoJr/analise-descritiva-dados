# Notação

A mesma dos slides, notebooks e listas.

| Símbolo | Leitura | Definição |
|---|---|---|
| $n$ | número de observações | |
| $\bar{x}$ | média | $\sum x_i / n$ |
| $s^2$, $s$ | variância e desvio-padrão da amostra | $s^2 = \sum (x_i-\bar{x})^2/(n-1)$ |
| $CV$ | coeficiente de variação | $s/\bar{x}$, para medidas positivas |
| $Q_1$, $Q_3$ | primeiro e terceiro quartis | ver [convenções](convencoes-de-calculo.md) |
| $IQR$ | amplitude interquartil (*interquartile range*) | $Q_3 - Q_1$ |
| cercas | limites para possíveis atípicos | $Q_1 - 1{,}5\,IQR$ e $Q_3 + 1{,}5\,IQR$ |
| $P(A \mid B)$ | probabilidade de $A$ **entre os casos de** $B$ | $P(A \cap B)/P(B)$ |
| $r$ | correlação de Pearson | $S_{xy}/\sqrt{S_{xx}S_{yy}}$ |
| $\hat{y} = b_0 + b_1x$ | reta estimada | $b_1 = S_{xy}/S_{xx}$ e $b_0 = \bar{y} - b_1\bar{x}$ |
| $e$ | resíduo | $y - \hat{y}$ |
| $R^2$ | parte da variação explicada | $1 - SQRes/SQT$ |
| $VIF_j$ | inflação da variância | $1/(1 - R_j^2)$ |
| $p$ na logística | probabilidade prevista | $1/(1+e^{-z})$, com $z = b_0 + b_1x_1 + \dots$ |
| $e^{b}$ | razão de chances (*odds ratio*) | efeito multiplicativo na chance |
| taxa | proporção de casos | soma dos eventos ÷ soma dos casos |

A sigla da amplitude interquartil é **IQR** em todo o material.
