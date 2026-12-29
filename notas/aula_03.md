# ADD-A03 – Probabilidade I: eventos, tabelas e condicionais

**Pré-requisitos:** taxa ([aula 1](aula_01.md)) e variável nominal ([aula 2](aula_02.md)). **Base:** `pedidos.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Calcular probabilidades simples, conjuntas e condicionais em uma tabela.
- Aplicar as regras do complemento, da soma e do produto.
- Verificar se dois eventos são independentes.
- Distinguir $P(A \mid B)$ de $P(B \mid A)$.

## Conceitos

**Experimento** é algo de resultado incerto, como escolher um pedido ao acaso. O **espaço amostral** reúne todos os resultados possíveis. Um **evento** é uma parte dele: “o pedido atrasou”.

A probabilidade pode vir de casos igualmente prováveis (um sorteio), da proporção observada em muitos casos ou do julgamento de alguém. Pergunte sempre a origem: 70% baseado em mil casos não vale o mesmo que 70% de opinião.

| Pergunta | Regra | Cuidado |
|---|---|---|
| não ocorrer | $P(\bar A)=1-P(A)$ | bom para “pelo menos um” |
| um ou outro | $P(A\cup B)=P(A)+P(B)-P(A\cap B)$ | não contar a interseção duas vezes |
| sabendo que | $P(A\mid B)=P(A\cap B)/P(B)$ | qual é o denominador? |
| um e outro | $P(A\cap B)=P(A)\,P(B\mid A)$ | só vira $P(A)\,P(B)$ se forem independentes |

**Condicionar é segmentar.** O que vem depois da barra vira o novo universo da conta.

**Independência** quer dizer que saber de um evento não muda a chance do outro: $P(A\mid B)=P(A)$. Não confunda com eventos que se excluem. Se um impede o outro, eles são muito dependentes.

**Lei dos Grandes Números:** com mais observações, a proporção tende a ficar perto da probabilidade. A lei fala do longo prazo. Ela não promete que, depois de cinco atrasos, o próximo pedido chegará no prazo.

## Exemplo resolvido: a categoria muda a chance de atraso?

| Categoria | Atrasou | No prazo | Total |
|---|---:|---:|---:|
| Móveis | 72 | 530 | 602 |
| Utilidades | 106 | 810 | 916 |
| Eletro | 88 | 824 | 912 |
| Informática | 54 | 516 | 570 |
| Total | 320 | 2.680 | 3.000 |

1. **Marginal:** $P(\text{atraso})=320/3.000=10{,}7\%$.
2. **Conjunta:** $P(\text{móveis}\cap\text{atraso})=72/3.000=2{,}4\%$.
3. **Condicional por linha:** dos 602 pedidos de móveis, 72 atrasaram: 12,0%.
4. **Condicional por coluna:** dos 320 atrasados, 72 são de móveis: 22,5%.
5. **Independência:** se categoria e atraso não tivessem relação, esperaríamos $602\times320/3.000=64{,}2$ atrasos em móveis. Houve 72.

**Conclusão:** móveis atrasa 12,0% e informática, 9,5%. A distância é de 2,5 pontos percentuais. Entre os canais, ela vai de 5,5% a 21,4%: quase 16 pontos. A diferença entre categorias pode ser só acaso; a diferença entre canais merece investigação primeiro. No notebook, você testa isso embaralhando a coluna de atrasos.

## Interpretação para gestão

As duas condicionais respondem a perguntas diferentes. “Dos móveis, quantos atrasam?” avalia o processo da categoria. “Dos atrasos, quantos são móveis?” divide a equipe de atendimento. Para não errar, complete a frase: **dos ___, tantos por cento são ___**. O que vem depois de “dos” é o denominador.

## Erros comuns

- Trocar $P(A\mid B)$ por $P(B\mid A)$.
- Somar probabilidades de eventos que podem ocorrer juntos sem descontar a interseção.
- Multiplicar probabilidades sem conferir a independência.
- Esperar que o acaso compense: “agora está na hora de dar certo”.

## Limites da análise

- Associação não mostra a causa. O aplicativo pode atender bairros mais distantes, por exemplo.
- Os dados são de um só ano e de uma só rede.
- A igualdade $P(A\mid B)=P(A)$ quase nunca é exata em dados reais. A pergunta é se a diferença é maior que a esperada pelo acaso.

## Continue

- Laboratório web: [Qual é o denominador?](../web/modulos/condicional/index.html)
- Notebook: [lab03_probabilidade](../laboratorios/unidade_01/lab03_probabilidade.ipynb)
- Exercícios: [lista da Unidade I](../atividades/lista_unidade_01.md), questões 10 a 14
- Leituras: Oliveira (2017) e Levine, Stephan e Szabat (2016), na [bibliografia da unidade](../referencias/bibliografia_unidade_01.md)
- Próxima: [aula 4](aula_04.md)
