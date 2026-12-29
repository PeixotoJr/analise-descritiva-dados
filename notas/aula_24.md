# ADD-A24 – Gráficos de barras e linhas

**Pré-requisitos:** escolha do gráfico ([aula 23](aula_23.md)). **Base:** `lojas_mensal.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Construir barras simples, agrupadas e empilhadas.
- Calcular a distorção de um eixo cortado.
- Aplicar média móvel e índice de base 100.
- Comparar períodos equivalentes.

## Conceitos

**Barras** codificam o valor no comprimento. Cortar o eixo corta a informação: o zero é obrigatório. Ordene pelo valor, a não ser que a categoria tenha ordem própria.

**Linhas e pontos** codificam por posição. O eixo pode não começar no zero, desde que esteja visível.

**Fator de distorção** compara o que se vê com o que há:

$$F=\frac{\text{variação mostrada}}{\text{variação nos dados}}=\frac{v_1}{v_1-\text{início do eixo}}$$

$F=1$ é honesto; $F>1$ exagera.

**Média móvel** (*moving average*) de $k$ períodos suaviza a série e revela a tendência. Tem preço: atrasa a virada e perde os $k-1$ primeiros pontos. Com sazonalidade anual, use $k=12$.

**Índice de base 100:** $I_t=100\times y_t/y_{\text{base}}$. Compara ritmos, e não tamanhos. A base precisa ser um período típico e declarado.

## Exemplo resolvido: a loja L06 caiu quanto?

A receita anual foi de R$ 5.796 mil em 2024 para R$ 5.682 mil em 2025. Um colega faz barras com o eixo a partir de R$ 5.600 mil.

1. **Nos dados:** $(5.682-5.796)/5.796=-2{,}0\%$.
2. **No desenho:** as alturas são 196 e 82. A queda vista é de $-58{,}2\%$.
3. **Fator:** $5.796/196=29{,}6$. O gráfico exagera quase 30 vezes. Aqui o corte transforma uma queda pequena em crise.

**“Mas o fim do ano foi ótimo: crescemos 27,5%!”** O gerente compara o quarto trimestre com o terceiro de 2025: R$ 1.646 mil contra R$ 1.291 mil. É verdade e não é notícia, porque o Natal vem todo ano. O período equivalente é o quarto trimestre de 2024, com R$ 1.671 mil. A variação é de **−1,5%**.

**Leitura:** nem a crise do primeiro gráfico, nem o sucesso do segundo. A loja encolheu cerca de 2% enquanto a rede cresceu 3,9%.

## Interpretação para gestão

Antes de chamar de queda ou de alta, pergunte: comparado a quê? Exija o zero nas barras e o mesmo período do ano anterior nas séries. Se a diferença some com o zero, ela é pequena perto do total. Se ainda assim importa, mostre a própria diferença.

## Erros comuns

- Barra com eixo que não começa no zero.
- Pôr no gráfico o mês corrente pela metade.
- Base 100 em um mês atípico, sem dizer qual.
- Suavizar sem mostrar a série original.

## Limites da análise

- Receita nominal mistura quantidade e preço. Parte da variação pode ser inflação.
- Dois anos não separam tendência de oscilação.
- O fator de distorção vale para barras. Em linhas, julgue se a escala visível deixa a variação no tamanho certo.

## Continue

- Laboratório web: [Quanto um eixo cortado exagera?](../web/modulos/eixo/index.html)
- Notebook: [lab24_barras_linhas](../laboratorios/unidade_04/lab24_barras_linhas.ipynb)
- Exercícios: [lista da Unidade IV](../atividades/lista_unidade_04.md), questões 10 a 12
- Leituras: Tufte (2001), Anderson et al. (2020) e Levine, Stephan e Szabat (2016), na [bibliografia da unidade](../referencias/bibliografia_unidade_04.md)
- Próxima: [aula 25](aula_25.md)
