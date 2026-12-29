# ADD-A10 – Quartis, percentis e boxplot

**Pré-requisitos:** mediana ([aula 9](aula_09.md)), ogiva ([aula 8](aula_08.md)) e cercas ([aula 6](aula_06.md)). **Base:** `pedidos.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Calcular quartis e percentis à mão.
- Interpretar amplitude e intervalo interquartil.
- Construir um boxplot e dizer o que ele mostra e o que esconde.
- Definir metas e promessas com base em percentis.

## Conceitos

O **percentil** $P_k$ é o valor que deixa cerca de $k\%$ dos dados até ele. É um valor da variável, em dias ou reais, e não uma porcentagem. Os **quartis** são os percentis 25, 50 e 75.

| Medida | Conta | Reage a extremos? |
|---|---|---|
| Amplitude | máximo − mínimo | muito: depende de dois valores |
| Intervalo interquartil | $IQR=Q_3-Q_1$ | pouco: é a largura da metade central |

**Boxplot:** a caixa vai de $Q_1$ a $Q_3$; a linha é a mediana; as hastes vão até o último dado **observado** dentro das cercas, e não até a cerca. Pontos além delas são candidatos a investigação.

Cada trecho tem cerca de 25% dos dados. Haste comprida quer dizer dados espalhados, não mais dados.

**Métodos.** Nas contas à mão, $Q_1$ e $Q_3$ são as medianas das metades. O pandas interpola. Em bases pequenas, os resultados podem diferir; em bases grandes, a diferença some. Diga qual usou.

## Exemplo resolvido: que prazo prometer na loja física?

São 1.604 pedidos de loja. A média é de 2,0 dias, e alguém propõe anunciar “pronto em até 2 dias”.

| Promessa (dias) | Cumpre | Decepciona |
|---:|---:|---:|
| 1 | 38,9% | 980 |
| 2 | 68,2% | 510 |
| 3 | 85,5% | 233 |
| 4 | 95,0% | 81 |
| 5 | 98,3% | 27 |

1. **Prometer a média falha com quase um em cada três clientes:** 510 pedidos passaram de 2 dias.
2. **$P_{90}$:** 90% de 1.604 são 1.443,6. A contagem acumulada chega a 1.371 em 3 dias e a 1.523 em 4. Logo, $P_{90}=4$ dias.
3. **Ganho de cada dia a mais:** de 2 para 4 dias, 429 decepções a menos. De 4 para 5, só mais 54.
4. **Dispersão:** $Q_1=1$ e $Q_3=3$. Metade dos pedidos leva de 1 a 3 dias.

**Conclusão:** 4 dias é uma promessa defensável. Ela falha com 5% dos clientes. Falta saber quantas vendas se perdem ao anunciar 4 em vez de 2 dias: os dados de entrega não dizem.

## Interpretação para gestão

Prometa um percentil alto e melhore a operação olhando a mediana e o $IQR$. Percentil compara com o grupo: para saber se o serviço é bom, use uma meta fixa. “Todos acima da mediana” é impossível por definição.

## Erros comuns

- Calcular quartil sem ordenar.
- Levar a haste até a cerca.
- Fazer média dos percentis das lojas para obter o da rede.
- Confundir “estar no percentil 80” com “acertar 80%”.

## Limites da análise

- O boxplot esconde o tamanho do grupo e a existência de dois picos. Escreva o $n$ e olhe o histograma.
- Percentil extremo com poucos dados é só o maior valor observado.
- A base registra o prazo que ocorreu, não o que foi prometido. Por isso ela não explica por que o aplicativo atrasa mais que o site com a mesma distribuição de prazos.

## Continue

- Laboratório web: [Como cinco números viram um desenho](../web/modulos/boxplot/index.html)
- Notebook: [lab10_quantis](../laboratorios/unidade_02/lab10_quantis.ipynb)
- Exercícios: [lista da Unidade II](../atividades/lista_unidade_02.md), questões 14 a 17
- Convenções: [quartis](../docs/convencoes-de-calculo.md)
- Leituras: Doane e Seward (2014) e Tukey (1977), na [bibliografia da unidade](../referencias/bibliografia_unidade_02.md)
- Próxima: [aula 11](aula_11.md)
