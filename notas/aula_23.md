# ADD-A23 – Escolha do gráfico conforme a pergunta

**Pré-requisitos:** escalas de mensuração ([aula 2](aula_02.md)) e canais visuais ([aula 21](aula_21.md)). **Base:** `lojas_mensal.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Traduzir uma pergunta de negócio em tarefa visual.
- Escolher o gráfico pela tarefa e pelo tipo das variáveis.
- Dizer o que cada gráfico esconde.
- Decidir quando dividir um gráfico em vários.

## Conceitos

Quem define o gráfico é o **verbo** da pergunta, e não o assunto.

| Tarefa | Palavras da pergunta | Primeira opção |
|---|---|---|
| Comparar | maior, menor, ranking | barras ordenadas |
| Evoluir | cresceu, tendência, desde | linha |
| Distribuir | costuma, varia, típico | histograma, boxplot |
| Relacionar | depende, quanto mais | dispersão |
| Compor | fatia, parte do total | barra 100%, pizza simples |

**Teste da linha:** se eu puder embaralhar o eixo horizontal sem mentir, não é caso de linha. A linha afirma que, entre um ponto e outro, o valor passou pelos intermediários.

**Pizza:** duas ou três fatias, soma de 100%, uma mensagem do tipo “mais da metade”.

**Pequenos múltiplos** (*small multiples*): o mesmo gráfico repetido, um por grupo, com a **mesma escala**. Doze linhas juntas viram espaguete; doze quadrinhos, não.

## Exemplo resolvido: cinco perguntas sobre energia

A coordenadora pede “um gráfico de energia”. São cinco perguntas possíveis, todas com a mesma base, em 2025:

| Pergunta | Tarefa e gráfico | Resposta | O que esconde |
|---|---|---|---|
| Que loja gasta mais por m²? | comparar: barras ordenadas | L02, 19,3 kWh por m² ao mês; L01, 13,4 | L01 é a que mais gasta **no total** |
| O consumo da rede está subindo? | evoluir: linha, 24 meses | não: 2,29 milhões de kWh em 2024 e 2,28 em 2025 | qual loja mudou |
| Quanto uma loja costuma gastar no mês? | distribuir: histograma | mediana de 15,7 mil kWh; de 8,3 a 25,2 mil | de que loja é cada valor |
| Loja maior gasta menos por m²? | relacionar: dispersão | sim, $r=-0{,}95$ | o tempo e o nome, se não houver rótulo |
| Quanto pesam as três maiores? | compor: barra dividida | 34,7% do total | as outras nove |

**Leitura:** a primeira e a segunda linhas levariam a decisões diferentes. Um ranking de total manda agir em L01; um ranking por área manda olhar L02. Nenhum dos dois está errado. O pedido é que estava incompleto.

## Interpretação para gestão

Peça a pergunta, e não “um gráfico de vendas”. Escreva-a no alto do rascunho. Se o gráfico não a responde em três segundos, troque-o. Na dúvida, barras.

## Erros comuns

- Escolher o gráfico antes da pergunta.
- Ligar categorias com linha.
- Pôr em um gráfico só duas perguntas que pedem dois.
- Mudar a escala entre quadrinhos sem avisar.

## Limites da análise

- A tabela de tarefas é um ponto de partida. Uma pergunta pode ter duas tarefas: escolha a principal.
- Todo gráfico esconde algo. Diga ao público o quê.
- Com 12 lojas, a relação entre área e consumo por m² descreve estas lojas, e não uma regra do varejo.

## Continue

- Notebook: [lab23_seletor](../laboratorios/unidade_04/lab23_seletor.ipynb)
- Exercícios: [lista da Unidade IV](../atividades/lista_unidade_04.md), questões 7 a 9
- Leituras: Levine, Stephan e Szabat (2016), Doane e Seward (2014) e Knaflic (2015), na [bibliografia da unidade](../referencias/bibliografia_unidade_04.md)
- Próxima: [aula 24](aula_24.md)
