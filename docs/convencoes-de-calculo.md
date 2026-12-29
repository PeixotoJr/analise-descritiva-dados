# Convenções de cálculo

Duas ferramentas podem dar números diferentes sem que nenhuma esteja errada. Aqui estão os casos que mais aparecem no curso. Os valores abaixo saem do código e são conferidos por teste.

Exemplo usado nas três primeiras seções: **1, 2, 4, 7, 8, 9, 12, 30**.

## Desvio-padrão: n ou n − 1

| Ferramenta | Divisor | Resultado |
|---|---|---:|
| `numpy.std(x)` | n | 8,61 |
| `pandas.Series.std()`, Excel `DESVPAD.A`, contas do curso | n − 1 | 9,20 |

**No curso:** n − 1, porque trabalhamos com amostras. No NumPy, use `ddof=1`. A diferença cai conforme n cresce.

## Quartis: metades ou interpolação

| Método | Q₁ | Q₃ | Onde |
|---|---:|---:|---|
| Medianas das metades | 3,00 | 10,50 | contas à mão, listas e provas |
| Interpolação linear | 3,50 | 9,75 | `pandas.quantile`, `numpy.quantile`, Excel `QUARTIL.INC` |

Quando n é ímpar, o método das metades deixa o valor central fora das duas metades. O Plotly tem um método próprio para o boxplot. **No curso:** diga qual usou; os dois são aceitos.

## Curtose: bruta ou excesso

| Medida | Resultado | A normal vale |
|---|---:|---:|
| Curtose bruta | 4,50 | 3 |
| Excesso, sem correção (`scipy.stats.kurtosis`) | 1,50 | 0 |
| Excesso, com correção de amostra (`pandas.kurt`, Excel `CURT`) | 4,54 | 0 |

Com poucas observações, a correção muda muito o número. **No curso:** excesso de curtose, sempre com o nome completo.

## Taxa: soma sobre soma ou média das taxas

Atraso da Rede Aroeira por canal: 110 de 515, 122 de 881 e 88 de 1.604.

| Conta | Resultado |
|---|---:|
| Soma dos atrasos ÷ soma dos pedidos | **10,7%** |
| Média simples das três taxas | 13,6% |

Aqui não há empate: a média simples responde a outra pergunta e **está errada** como taxa da rede. Ela trata 515 e 1.604 pedidos como iguais.

## Intervalo para uma proporção: normal ou Wilson

Com 5 atrasos em 14 pedidos (35,7%):

| Método | Intervalo de 95% |
|---|---|
| Aproximação normal | 11% a 61% |
| Wilson | 16% a 61% |

Com poucos casos, a aproximação normal pode até passar de 0% ou de 100%. **No curso:** Wilson para proporções em grupos pequenos.

## Números escritos

| Onde | Decimal | Milhar |
|---|---|---|
| Slides, listas, textos | vírgula: 10,7% | ponto: 3.000 |
| Código e CSV | ponto: `10.7` | nenhum: `3000` |

Um CSV com ponto decimal aberto em planilha configurada para o Brasil pode ser lido errado: veja o [guia do Data Studio](../guias/guia_data_studio.md).

Arredondamento: metade para cima, como na conta à mão. O cancelamento, 255 de 1.200, é exatamente 21,25% e aparece como 21,3%. O Python escreveria 21,2%, porque arredonda a metade para o par.
