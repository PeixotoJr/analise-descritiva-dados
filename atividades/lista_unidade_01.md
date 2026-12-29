# Lista de exercícios – Unidade I

Análise Descritiva de Dados – UNIFOR – Prof. Me. Júlio Peixoto
Mostre as contas e **interprete** cada resultado em uma frase. Dados hipotéticos, salvo indicação.
Níveis: ● básico, ●● aplicação, ●●● desafio.

## Aula 1 – Dados e decisão

1. ● Reescreva “O treinamento dos vendedores deu certo?” como pergunta analisável. Identifique variável, unidade, período, comparação e decisão.
2. ● A loja X faturou R\$ 1,2 milhão com 20 funcionários. A loja Y, R\$ 900 mil com 12. Qual tem melhor desempenho? Por qual critério?
3. ● Para avaliar a semana da Black Friday de 2025, a melhor base de comparação é: (a) a semana anterior; (b) a semana da Black Friday de 2024; (c) a média semanal do ano; (d) a melhor semana do ano. Justifique e explique por que as outras enganam.
4. ●● As vendas mensais têm média 500 e distância típica de 40 unidades. Em junho foram 470; em julho, 610. Qual mês merece investigação primeiro?

## Aula 2 – Taxonomia

5. ● Classifique em tipo e escala: CNPJ; avaliação de 1 a 5 estrelas; temperatura da câmara fria (°C); quilômetros rodados; número de parcelas; turno de trabalho.
6. ●● “O índice de satisfação subiu de 3,2 para 3,6: os clientes estão 12,5% mais satisfeitos.” Critique.
7. ● Notas: 1, 2, 4, 4, 4, 5, 5. Calcule média, mediana e proporção de satisfeitos (4 ou 5). Qual você apresentaria?
8. ● Em uma variável **ordinal**, a escala garante sentido para: (a) dizer que 4 é o dobro de 2; (b) subtrair categorias; (c) ordenar e achar a mediana; (d) calcular o desvio-padrão. Justifique.
9. ●● De “Dona Maria, da Aldeota, ligou furiosa: a geladeira chegou riscada após 9 dias”, crie três variáveis, com tipo e escala. O que **não** deveria ir para a base de análise?

## Aula 3 – Probabilidade I

Use nas questões 10 e 11: de 500 clientes, 200 receberam uma campanha e 60 deles compraram. Dos 300 que não receberam, 45 compraram.

10. ● Monte a tabela. Calcule P(comprou), P(comprou | recebeu), P(comprou | não recebeu) e P(recebeu | comprou).
11. ●● Receber e comprar são independentes? Pode-se dizer que a campanha **causou** as compras? De que informação você precisaria?
12. ●● 35% dos clientes têm o cartão da loja, 50% usam o aplicativo e 20% têm ambos. Calcule a chance de ter ao menos um, de não ter nenhum e de usar o aplicativo dado que tem o cartão.
13. ●● Três servidores falham em um dia com probabilidade 0,05 cada, de forma independente. Calcule a chance de ao menos um falhar e de os três falharem. Em que situação a segunda conta seria perigosamente otimista?
14. ● “A maioria dos acidentes ocorre perto de casa; logo, é mais seguro dirigir longe.” O erro está em: (a) amostra pequena; (b) ignorar quanto se dirige perto e longe; (c) usar porcentagem; (d) somar probabilidades. Explique.

## Aula 4 – Probabilidade II

Use nas questões 15 e 16: 5% dos clientes não pagam. Um modelo acusa 80% dos que não pagam e 10% dos que pagam.

15. ●● De 1.000 clientes, quantos são acusados? Qual a chance de um acusado não pagar?
16. ●●● Quem paga gera R\$ 300; quem não paga custa R\$ 1.500. Calcule o valor esperado de aprovar um acusado e um não acusado. Que política você propõe?
17. ●● Uma campanha converte 10% dos contatos. Em 8 contatos independentes, qual a chance de nenhuma venda? E de pelo menos duas?
18. ●● O consumo mensal de uma loja é aproximadamente normal, com média 14.000 kWh e desvio-padrão 1.200 kWh. Qual a chance de passar de 16.000 kWh? Que valor só é ultrapassado em 2,5% dos meses?
19. ●●● Uma simulação com 400 repetições estimou em 12% a chance de faltar estoque. Calcule o erro típico. Quantas repetições o reduziriam à metade?

## Aula 5 – Qualidade dos dados

20. ● Associe a uma dimensão (completude, unicidade, validade, consistência, atualidade): (a) idade 217; (b) tabela de preços de 2022; (c) e-mail vazio; (d) CEP de Sobral com cidade Fortaleza; (e) mesma nota fiscal duas vezes.
21. ●● Classifique como MCAR, MAR ou MNAR e sugira tratamento: (a) clientes insatisfeitos não respondem à pesquisa de satisfação; (b) um lote sorteado de fichas foi perdido; (c) lojas do interior enviam menos o dado de fluxo de pessoas, e a localização é conhecida.
22. ●● Uma base tem 1.000 linhas e 4 variáveis, cada uma com 5% de ausentes, de forma independente. Quantas linhas completas se espera? O que isso diz sobre “apagar toda linha com vazio”?
23. ●● Prazos: Loja 20, 30, 40 e um vazio; Site 80, 100 e um vazio (horas). Preencha pela média geral e pela média do grupo. Compare as médias finais dos canais.

## Aula 6 – Outliers e transformação

24. ● Dados: 3, 4, 4, 5, 6, 6, 7, 8, 9, 30. Calcule quartis (mediana de cada metade), cercas e a média com e sem o 30.
25. ●● Um vendedor vendeu 78 (média 60, desvio 12) e teve satisfação 4,1 (média 4,4, desvio 0,2). Padronize e redija o retorno que você daria a ele.
26. ● O logaritmo é mais indicado para: (a) lucro, que pode ser negativo; (b) faturamento de empresas de portes muito diferentes; (c) satisfação de 1 a 5; (d) temperatura em °C. Justifique.
27. ● Uma planilha tem 12 lojas nas linhas e 24 meses nas colunas, para a receita. Quantas linhas e colunas terá no formato longo?
28. ●●● Um colega preparou a base nesta ordem: (1) preencheu o prazo com a mediana por canal; (2) padronizou os nomes dos canais; (3) removeu pontos fora das cercas; (4) removeu duplicatas; (5) recalculou totais ausentes. Aponte três problemas e proponha a ordem correta.
