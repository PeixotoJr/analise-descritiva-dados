# ADD-A17 – Pressupostos, resíduos e diagnóstico

**Pré-requisitos:** regressão múltipla ([aula 16](aula_16.md)). **Base:** `lojas_mensal.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Listar os pressupostos da regressão e dizer para que serve cada um.
- Diagnosticar problemas em gráficos de resíduos.
- Reconhecer a heterocedasticidade e suas consequências.
- Distinguir ponto atípico, alavancagem e influência.
- Escolher um tratamento e relatar limites.

## Conceitos

| Pressuposto | Em palavras | Se falhar, estraga | Onde olhar |
|---|---|---|---|
| Linearidade | a forma é mesmo reta | coeficientes e previsões | resíduo × previsto |
| Independência | um erro não informa o outro | erros-padrão e testes | resíduo no tempo e por grupo |
| Homocedasticidade | erros do mesmo tamanho | margens e testes | resíduo × previsto |
| Normalidade | erros em forma de sino | intervalos, em amostra pequena | gráfico Q-Q |
| Exogeneidade | nada ligado a $x$ ficou fora | leitura dos coeficientes | nenhum gráfico |

Os pressupostos são sobre os **erros**, e não sobre $x$ ou $y$. O gráfico ideal é sem graça: desenho é informação que o modelo não usou.

**Pontos especiais.** Atípico está longe da reta. Alavancagem é ter $x$ longe dos demais. **Influente** é o ponto que muda a reta se sair. O influente pode ter resíduo pequeno, porque puxou a reta para si.

**Tratamentos, nesta ordem:** melhorar o modelo; transformar $y$, por exemplo com logaritmo; usar erros-padrão robustos, que mantêm a reta e corrigem a margem.

**Leitura em log:** com $\ln(y)$, um coeficiente pequeno se lê quase direto como porcentagem. Para os grandes, use $e^{b}-1$.

## Exemplo resolvido: uma reserva única serve para todas?

O modelo da aula 16 tem erro típico de R$ 33,4 mil. O financeiro propôs essa reserva para todas as lojas. Separe os resíduos por porte (menos de 900 m²: quatro lojas) e por época:

| Grupo | Registros | Resíduo médio | Desvio dos resíduos |
|---|---:|---:|---:|
| Pequenas, meses comuns | 80 | +7,9 | 23,5 |
| Grandes, meses comuns | 160 | −4,0 | 31,1 |
| Pequenas, nov. e dez. | 16 | −24,6 | 31,5 |
| Grandes, nov. e dez. | 32 | +12,3 | 52,0 |

Valores em R$ mil.

1. **A coluna do desvio** mostra heterocedasticidade: o erro das grandes no fim do ano é mais que o dobro do das pequenas em mês comum.
2. **A coluna do resíduo médio** mostra um problema de forma. O modelo soma R$ 173 mil a **todas** as lojas no fim do ano. Para as pequenas, é demais; para as grandes, de menos.
3. **Tratamento:** permitir que o efeito do fim do ano dependa do marketing e da área. Com a interação, as médias dos quatro grupos ficam entre −1,3 e +2,6, e o erro típico cai para R$ 30,5 mil.
4. **O que sobra:** o desvio das grandes no fim do ano cai de 52,0 para 41,4, mas continua sendo o maior.

**Conclusão:** a reserva única sobra nas pequenas em meses comuns e falta nas grandes em dezembro. Melhore o modelo primeiro e depois defina a reserva por porte e época.

## Interpretação para gestão

Relate o diagnóstico em quatro linhas: a forma, a dispersão, os casos que pesam e o que não foi testado. A última é a que mais protege quem decide. Se um ponto influente muda a conclusão, mostre o resultado com e sem ele.

## Erros comuns

- Testar a normalidade de $y$, em vez da dos resíduos.
- Confiar só no $R^2$.
- Remover o ponto influente em silêncio.
- Tratar “o teste não rejeitou” como “o pressuposto vale”.

## Limites da análise

- O grupo das pequenas no fim do ano tem só 16 registros, de quatro lojas em dois anos.
- Registros da mesma loja se parecem. Os 288 registros informam menos do que 288 casos independentes.
- A variável importante que ficou de fora não aparece em gráfico algum. Só o conhecimento do negócio a encontra.

## Continue

- Laboratório web: [Que defeito é este?](../web/modulos/residuos/index.html)
- Notebook: [lab17_diagnostico](../laboratorios/unidade_03/lab17_diagnostico.ipynb)
- Exercícios: [lista da Unidade III](../atividades/lista_unidade_03.md), questões 17 a 20
- Leituras: Belfiore (2015) e Levine, Stephan e Szabat (2016), na [bibliografia da unidade](../referencias/bibliografia_unidade_03.md)
- Próxima: [aula 18](aula_18.md)
