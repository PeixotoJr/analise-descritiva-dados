# ADD-A06 – Outliers, transformação e preparação dos dados

**Pré-requisitos:** escalas ([aula 2](aula_02.md)) e regras de consistência ([aula 5](aula_05.md)). **Base:** `pedidos_bruto.csv` e `clientes.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Detectar valores atípicos (*outliers*) por cercas e por escore z.
- Decidir entre corrigir, manter, separar ou excluir.
- Usar logaritmo, padronização e min-max, sabendo para que serve cada um.
- Montar um roteiro de preparação que outra pessoa consiga repetir.

## Conceitos

**Outlier** é um valor distante dos demais a ponto de merecer investigação. Não é sinônimo de erro. Pode ser erro de registro, outro processo misturado à base, extremo legítimo ou uma descoberta.

**Cercas**, propostas por Tukey, com $IQR=Q_3-Q_1$ (*interquartile range*):

$$Q_1-1{,}5\,IQR\qquad Q_3+1{,}5\,IQR$$

**Escore z**, que usa média e desvio-padrão (*standard deviation*):

$$z=\frac{x-\bar x}{s}\qquad\text{costume: investigar se }|z|>3$$

As cercas resistem a extremos, porque dependem dos quartis. O escore z, não: o valor extremo puxa a média para perto de si e aumenta o desvio-padrão. É o **mascaramento**. Além disso, com $n$ valores, $|z|$ nunca passa de $(n-1)/\sqrt n$.

**Transformações:**

| Objetivo | Transformação | Muda a forma? | Cuidado |
|---|---|---|---|
| Encurtar cauda longa | logaritmo | sim | não existe para zero nem negativo |
| Comparar variáveis de unidades diferentes | $z$ | não | não torna os dados normais |
| Índice de 0 a 1 | $(x-\min)/(\max-\min)$ | não | um extremo espreme todos os outros |
| Categoria em conta ou modelo | colunas 0 ou 1 | – | não use 1, 2, 3 para categoria sem ordem |

Na renda dos clientes, a assimetria é 1,96. Depois do logaritmo, 0,02: a distribuição fica quase simétrica.

**Dados organizados:** cada variável em uma coluna, cada observação em uma linha. O mês no nome da coluna serve para apresentar, não para analisar.

## Exemplo resolvido 1: a entrega de 90 horas

Onze prazos, em horas: 12, 15, 15, 17, 18, 19, 20, 22, 24, 25, 90.

1. **Quartis**, pelas medianas das metades: $Q_1=15$ e $Q_3=24$. Então $IQR=9$.
2. **Cercas:** $15-13{,}5=1{,}5$ e $24+13{,}5=37{,}5$. O valor 90 fica fora.
3. **Escore z:** a média é 25,18 e o desvio-padrão, 21,86. Para 90, $z=2{,}97$. **Não** passa de 3.
4. **Por quê?** Com 11 valores, o teto de $|z|$ é 3,02. Quase nada seria marcado.

Os critérios discordam, e o motivo é conhecido. Falta a pergunta que nenhum deles responde: foi erro de digitação ou o caminhão quebrou?

> Com a média e o desvio já arredondados (25,2 e 21,9), a conta à mão dá 2,96, como nos slides. A diferença é só de arredondamento.

## Exemplo resolvido 2: doze pedidos com a vírgula perdida

O valor médio por pedido, já sem linhas repetidas, saiu R$ 1.200,68. O correto é R$ 876,80. A mediana quase não mudou: R$ 778,66 contra R$ 772,48.

| Critério | Marcados | Erros achados | Vendas legítimas marcadas |
|---|---:|---:|---:|
| Cerca superior | 103 | 12 | 91 |
| Escore $z>3$ | 12 | 12 | 0 |
| Regra: total ≠ quantidade × preço | 12 | 12 | 0 |

Excluir tudo além da cerca apagaria 91 vendas de verdade, as maiores. O escore z acertou porque os erros eram enormes: totais 100 vezes maiores. Um erro menor passaria. A regra de negócio não depende do tamanho do erro.

**Conclusão:** a estatística aponta suspeitos; o conhecimento do negócio julga. Aqui, a decisão é corrigir pela fórmula, sem apagar nenhuma linha.

## Interpretação para gestão

Outlier é sempre relativo a um grupo. Um pedido de R$ 900 é estranho em utilidades e comum em informática. Antes de tratar extremos, separe o que é naturalmente diferente: categoria, porte da loja, tipo de cliente. E, se precisar excluir, diga quantos, quais, por quê e o que muda no resultado.

## Erros comuns

- Excluir por hábito todo ponto fora das cercas.
- Usar $|z|>3$ em amostra pequena ou assimétrica.
- Achar que padronizar torna a distribuição normal.
- Mostrar gráfico em escala logarítmica sem avisar o público.

## Limites da análise

- O 1,5 das cercas é uma convenção. Em dados assimétricos, ele marca muitos valores legítimos do lado longo.
- Existem vários métodos de quartil. O pandas interpola e daria cercas de 5,5 e 33,5 no exemplo 1. A conclusão é a mesma; diga qual usou.
- A média do logaritmo, quando se volta à unidade original, dá a média geométrica, e não a comum.

## Continue

- Laboratório web: [Quem está fora da curva?](../web/modulos/atipicos/index.html)
- Notebook: [lab06_outliers_transformacao](../laboratorios/unidade_01/lab06_outliers_transformacao.ipynb)
- Exercícios: [lista da Unidade I](../atividades/lista_unidade_01.md), questões 24 a 28
- Convenções: [quartis e desvio-padrão](../docs/convencoes-de-calculo.md)
- Leituras: Levine, Stephan e Szabat (2016), Tukey (1977) e Wickham (2014), na [bibliografia da unidade](../referencias/bibliografia_unidade_01.md)
- Próxima: [aula 7](aula_07.md)
