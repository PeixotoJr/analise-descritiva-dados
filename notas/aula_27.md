# ADD-A27 – Dispersão, mapas de calor e relações entre variáveis

**Pré-requisitos:** correlação ([aula 13](aula_13.md)) e canais visuais ([aula 21](aula_21.md)). **Base:** `pedidos.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Construir dispersões legíveis com muitos pontos.
- Usar bolhas com cuidado.
- Escolher escala sequencial ou divergente.
- Normalizar conforme a pergunta.
- Distinguir padrão e ruído.

## Conceitos

**Dispersão:** no eixo $x$, o que explica ou vem antes; no $y$, o que interessa. Com muitos pontos, use transparência. Com valores repetidos, um deslocamento aleatório (*jitter*), avisado.

**Bolhas:** o valor vai na **área**. Servem para “grande ou pequeno”, nunca para valor exato.

**Mapa de calor** é uma tabela com cor. Ordene linhas e colunas.

| Dado | Escala de cor | Centro |
|---|---|---|
| Contagem, receita | sequencial | não há |
| Variação, correlação | divergente | zero |
| Diferença para a meta | divergente | a meta |

**Normalizar muda a pergunta.** O valor bruto responde onde está o volume. O desvio em relação à média da linha responde o que foge do habitual, e esconde quem é grande. Contagem dividida pela **exposição** (dias, clientes, horas) permite comparar.

**Padrão ou ruído?** Entre muitas células, alguma sempre será a maior. Procure o que se repete.

## Exemplo resolvido: qual é o dia mais forte?

Pedidos por dia da semana em 2025. A gerente quer reforçar a equipe na quarta-feira, “o dia campeão”.

| Dia | Pedidos | Dias no ano | Pedidos por dia |
|---|---:|---:|---:|
| Segunda | 421 | 52 | 8,10 |
| Terça | 424 | 52 | 8,15 |
| Quarta | 447 | 53 | 8,43 |
| Quinta | 422 | 52 | 8,12 |
| Sexta | 422 | 52 | 8,12 |
| Sábado | 437 | 52 | 8,40 |
| Domingo | 427 | 52 | 8,21 |

1. **Exposição:** 2025 teve 53 quartas. Por dia, a vantagem sobre a segunda cai de 26 pedidos no ano para um terço de pedido por dia.
2. **Acaso:** se todos os dias tivessem a mesma média de 8,2, quanto o melhor e o pior dia difeririam por sorte? Em 5.000 anos sorteados, a diferença típica foi de **1,06** pedido por dia. A observada é de **0,34**.

**Leitura:** os dias são até mais parecidos do que o acaso costuma produzir. Não há dia campeão. O dado não sustenta mudar a escala.

## Interpretação para gestão

O mapa de calor é ótimo para levantar perguntas e ruim para encerrá-las. Antes de agir em uma célula, pergunte duas coisas: o grupo teve a mesma exposição? O padrão se repetiu em outro período?

## Erros comuns

- Ordem alfabética em linhas e colunas.
- Paleta arco-íris, ou divergente sem centro com significado.
- Comparar contagens quando a exposição difere.
- Contar uma história sobre a célula mais escura.

## Limites da análise

- O sorteio supõe pedidos independentes. Promoções e feriados quebram essa suposição.
- A base é uma amostra de 3.000 pedidos, com cerca de oito por dia. Diferenças reais e pequenas passariam despercebidas.
- Pedidos não medem o movimento da loja: quem entra e não compra não aparece.

## Continue

- Notebook: [lab27_relacoes](../laboratorios/unidade_04/lab27_relacoes.ipynb)
- Exercícios: [lista da Unidade IV](../atividades/lista_unidade_04.md), questões 17 e 18
- Leituras: Munzner (2014) e Levine, Stephan e Szabat (2016), na [bibliografia da unidade](../referencias/bibliografia_unidade_04.md)
- Próxima: [aula 28](aula_28.md)
