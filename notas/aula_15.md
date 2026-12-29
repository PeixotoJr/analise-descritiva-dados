# ADD-A15 – Ajuste e inferência na regressão

**Pré-requisitos:** mínimos quadrados ([aula 14](aula_14.md)) e erro amostral ([aula 7](aula_07.md)). **Base:** `lojas_mensal.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Decompor a variação de $y$ e interpretar o $R^2$.
- Explicar o erro-padrão da inclinação.
- Testar se a inclinação se distingue de zero.
- Construir e ler um intervalo de confiança.
- Separar significância estatística de relevância prática.

## Conceitos

**Ajuste.** A variação total se divide na parte que a reta explica e na que sobra:

$$R^2=1-\frac{SQRes}{SQT}\qquad s_e=\sqrt{\frac{SQRes}{n-2}}$$

O $R^2$ compara a reta com a previsão mais simples possível, a média. O $s_e$ é o erro típico, na unidade de $y$. O primeiro é relativo; o segundo diz se a previsão serve para a decisão.

**Incerteza.** Outra amostra daria outra inclinação. O **erro-padrão** mede essa oscilação:

$$s_{b_1}=\frac{s_e}{\sqrt{S_{xx}}}$$

Ele cai com menos ruído, mais dados e valores de $x$ mais espalhados.

**Teste.** $t=b_1/s_{b_1}$ diz a quantos erros-padrão de zero está a inclinação. O **valor-p** é a chance de uma inclinação tão distante de zero, ou mais, **se não houvesse relação**. Não é a chance de não haver relação.

**Intervalo de confiança:** $b_1\pm t^{*}s_{b_1}$. A confiança está no método: em muitos estudos, 95% dos intervalos assim construídos contêm o valor verdadeiro.

**Significante não quer dizer importante.** Com muitos dados, um efeito inútil é significante. Com poucos, um efeito enorme pode não ser.

## Exemplo resolvido: a reta das 12 lojas merece confiança?

Continuação da aula 14: $b_1=0{,}2272$ e $S_{xx}=2.048.211$, com $SQT=125.649$, $SQRes=19.936$ e $n=12$.

1. **$R^2$:** $1-19.936/125.649=0{,}841$. A área explica 84% da variação da receita entre as lojas, em junho.
2. **Erro típico:** $s_e=\sqrt{19.936/10}=44{,}7$, ou R$ 44,7 mil.
3. **Erro-padrão:** $44{,}65/\sqrt{2.048.211}=0{,}0312$.
4. **Teste:** $t=0{,}2272/0{,}0312=7{,}3$. O valor-p é menor que 0,001.
5. **Intervalo de 95%:** com 10 graus de liberdade, $t^{*}=2{,}228$. O intervalo vai de 0,158 a 0,297.

**Leitura:** 100 m² a mais estão associados a algo entre R$ 16 mil e R$ 30 mil de receita mensal. A existência da relação está clara; o tamanho, nem tanto. O valor mais alto é quase o dobro do mais baixo.

**Para decidir,** use o extremo pessimista: a ampliação de 100 m² ainda se paga com R$ 16 mil a mais por mês? E lembre que comparar lojas não é o mesmo que ampliar uma: a relação é uma associação.

## Interpretação para gestão

Peça sempre o erro em reais e o intervalo. “$R^2$ de 0,84” não diz se dá para usar; “erramos R$ 45 mil por loja” diz. Relate assim: “cada 100 m² está associado a R$ 22,7 mil de receita (IC de 95%: 15,8 a 29,7; $n=12$; $R^2=0{,}84$)”.

## Erros comuns

- Dizer que o valor-p é a chance de o resultado ser obra do acaso.
- Escolher o modelo só pelo maior $R^2$.
- Tratar “não significante” como “não existe”.
- Testar vinte variáveis e relatar só a que passou.

## Limites da análise

- O teste não vê o confundidor. Valor-p minúsculo com variável esquecida continua enganando.
- As 12 lojas são a rede inteira. Generalizar para outras cidades é suposição, e não estatística.
- Prever uma loja é mais incerto do que prever a média das lojas daquele tamanho.

## Continue

- Laboratório web: [O que quer dizer 95% de confiança?](../web/modulos/cobertura/index.html)
- Notebook: [lab15_inferencia](../laboratorios/unidade_03/lab15_inferencia.ipynb)
- Exercícios: [lista da Unidade III](../atividades/lista_unidade_03.md), questões 9 a 12
- Leituras: Anderson et al. (2020) e Belfiore (2015), na [bibliografia da unidade](../referencias/bibliografia_unidade_03.md)
- Próxima: [aula 16](aula_16.md)
