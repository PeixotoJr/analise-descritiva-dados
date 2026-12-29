# Lista de exercícios – Unidade III

Análise Descritiva de Dados – UNIFOR – Prof. Me. Júlio Peixoto
Mostre as contas e **interprete** cada resultado em uma frase. Dados hipotéticos, salvo indicação.
Níveis: ● básico, ●● aplicação, ●●● desafio.

## Aula 13 – Correlação

1. ● Preço (x, R\$) e unidades vendidas (y): x = 10, 12, 14, 16, 18; y = 50, 44, 41, 33, 32. Calcule r e interprete.
2. ●● Escolas com mais computadores por aluno têm notas maiores. Dê uma explicação por confundimento e uma por causa reversa. Que estudo permitiria falar em causa?
3. ● Um r = 0,02 entre idade e gasto permite concluir que não há relação? Desenhe um caso em que não permite.
4. ●● Em cada uma de três regiões, r entre visitas do vendedor e vendas é positivo. No total, é negativo. Explique como isso ocorre e que resultado você levaria ao gerente.

## Aula 14 – Regressão simples

5. ● Com os dados da questão 1, calcule a reta de mínimos quadrados e interprete a inclinação com unidade.
6. ● Preveja as vendas para preço de R\$ 15 e de R\$ 30. Em qual previsão você confia? Por quê?
7. ●● Em ŷ = 12,5 + 0,8x, x é a distância (km) e y o tempo de entrega (min). Uma entrega de 20 km levou 35 min. Calcule o resíduo e diga o que ele sugere e o que não prova.
8. ●● Os 5 vendedores com pior resultado em março fizeram um curso e melhoraram em abril. Por que isso não prova que o curso funciona? Proponha uma avaliação melhor.

## Aula 15 – Ajuste e inferência

9. ● Com a reta da questão 5, calcule SQRes, R² e o erro-padrão da regressão.
10. ●● Calcule o erro-padrão da inclinação, a estatística t e o intervalo de 95% (t* = 3,182). Conclua.
11. ● O valor-p de um teste é 0,03. Isso significa: (a) 3% de chance de não haver relação; (b) 97% de chance de haver; (c) se não houvesse relação, resultado tão extremo ocorreria em 3% das amostras; (d) o efeito é de 3%. Justifique.
12. ●● Dois estudos sobre um desconto: A, efeito de 2 unidades, IC [1,8; 2,2]; B, efeito de 15 unidades, IC [−3; 33]. O desconto só compensa acima de 5 unidades. O que fazer em cada caso?

## Aula 16 – Regressão múltipla

Use nas questões 13 e 14: aluguel (R\$) = 600 + 22·área (m²) + 180·vaga − 90·distância (km do centro) + 250·mobiliado; n = 120; R² = 0,81. `vaga` e `mobiliado` valem 0 ou 1.

13. ● Preveja o aluguel de um imóvel de 50 m², com vaga, a 4 km do centro e sem mobília. Interprete o −90.
14. ● Calcule o R² ajustado. Uma quinta variável leva o R² a 0,811. Vale a pena incluí-la?
15. ●● Para “forma de pagamento” (dinheiro, débito, crédito, Pix), quantas indicadoras criar? O coeficiente de “Pix” é −3, com dinheiro como referência. Interprete e diga o que mudaria se a referência fosse o crédito, cujo coeficiente é +12.
16. ●●● Um modelo de vendas de guarda-chuva por gasto em propaganda dá coeficiente 4,0. Incluindo “dias de chuva”, cai para 0,5. O que ocorreu? Que condição sobre propaganda e chuva é necessária para isso?

## Aula 17 – Diagnóstico

17. ● Associe o gráfico de resíduos ao problema e a um tratamento: (a) funil; (b) parábola; (c) sequência de positivos seguida de sequência de negativos ao longo do tempo.
18. ●● Em um modelo com ln(salário), o coeficiente de “inglês fluente” é 0,26 e o de experiência é 0,03 por ano. Interprete os dois em porcentagem.
19. ●● Um hospital modela o custo por paciente. O erro típico é de R\$ 800 nos casos simples e R\$ 9 mil nos graves. O plano de saúde quer pagar “previsto + R\$ 2 mil” para todos. Que pressuposto falha? Quem perde?
20. ●●● Sem um ponto, a inclinação passa de 3,1 para 0,4. Que nome se dá a esse ponto? Descreva três providências, na ordem.

## Aula 18 – Multicolinearidade

21. ● Na regressão de x₂ contra as demais explicativas, R² = 0,84. Calcule o VIF e a inflação do erro-padrão.
22. ●● Um modelo de preço de carro inclui idade (anos) e quilometragem: R² = 0,88, nenhum dos dois é significante e, sozinho, cada um é. Explique e diga o que faria se o objetivo fosse (a) prever o preço; (b) explicar ao cliente o efeito da quilometragem.
23. ●● Modelo P: 3 variáveis, erro de 41 no treino e 43 no teste. Modelo Q: 25 variáveis, 22 no treino e 58 no teste. Qual escolher? Que nome tem o problema do outro?

## Aula 19 – Regressão logística

24. ● Complete: p = 0,40 → chance = ?; chance = 0,25 → p = ?; log-chance = 0 → p = ?
25. ●● Compra (1 = sim): z = −4 + 0,5·visitas ao site + 1,1·cliente antigo. Calcule p para 4 visitas de um cliente antigo e de um novo. (e^−0,9 = 0,407; e^−2 = 0,135)
26. ●● Com o modelo da questão 25, calcule a razão de chances de “cliente antigo” e escreva, em probabilidade, o efeito para quem fez 4 visitas. (e^1,1 = 3,00)
27. ● Razão de chances de 1,8 com IC [0,9; 3,6]. É: (a) significante, pois 1,8 > 1; (b) inconclusivo, pois o IC contém 1; (c) inconclusivo, pois o IC não contém 0; (d) efeito nulo. Justifique.

## Aula 20 – Corte e responsabilidade

28. ● De 500 transações, 40 eram fraudes. O sistema acusou 60, das quais 30 eram fraudes. Monte a matriz e calcule acurácia, precisão, sensibilidade e especificidade. Compare com “nunca é fraude”.
29. ●● Uma ligação custa R\$ 12, evita 30% das saídas, e o cliente mantido vale R\$ 200. A partir de que probabilidade ligar? E se a ligação evitar só 15%?
30. ●●● Um modelo de contratação foi treinado com quem a empresa promoveu nos últimos dez anos. Aponte dois riscos, uma medida para detectar cada um e uma decisão que deveria permanecer humana.
