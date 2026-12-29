# ADD-A01 – Dados e decisão: da pergunta à evidência

**Pré-requisitos:** nenhum. **Base:** `lojas_mensal.csv` e `pedidos.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Distinguir dado, informação e decisão.
- Reconhecer os quatro tipos de análise.
- Transformar uma pergunta vaga em pergunta analisável.
- Separar mudança real de oscilação comum.

## Conceitos

**Dado** é um registro: 4,87. **Informação** é o registro com contexto: receita da rede, em milhões de reais, em janeiro de 2025. **Decisão** é uma escolha feita por pessoas, que juntam a informação a critérios e valores. Os dados não decidem.

**Unidade de observação** é o que uma linha representa. Em `pedidos.csv`, um pedido. Em `lojas_mensal.csv`, uma loja em um mês. Quem não sabe disso conta a coisa errada: o número de linhas de `pedidos.csv` não é o número de clientes, porque um cliente pode comprar várias vezes.

| Análise | Pergunta | Exemplo |
|---|---|---|
| Descritiva | O que aconteceu? | 10,7% dos pedidos de 2025 atrasaram |
| Diagnóstica | Por que pode ter acontecido? | O atraso se concentra em um canal? |
| Preditiva | O que pode acontecer? | Que clientes têm maior risco de cancelar? |
| Prescritiva | O que fazer? | A quem oferecer um cupom? |

**Pergunta analisável** tem cinco partes: variável, unidade, período, comparação e decisão. O teste é simples: outra pessoa, só lendo a pergunta, sabe que coluna usar e que conta fazer.

**Total ou taxa?** O total mostra onde há mais trabalho. A taxa mostra onde o processo falha mais:

$$\text{taxa}=\frac{\text{casos}}{\text{oportunidades de ocorrer}}$$

| Canal | Pedidos | Atrasados | Atrasados por 100 |
|---|---:|---:|---:|
| Loja | 1.604 | 88 | 5,5 |
| Site | 881 | 122 | 13,8 |
| Aplicativo | 515 | 110 | 21,4 |

O site tem mais atrasos; o aplicativo falha mais.

## Exemplo resolvido: a receita despencou?

Em janeiro de 2025, a diretora viu a receita cair de R$ 7,02 milhões, em dezembro, para R$ 4,87 milhões. Quer cortar o marketing.

1. **A conta está certa?** Sim: 4,87 ÷ 7,02 − 1 dá queda de 31%.
2. **A comparação é adequada?** Não. Novembro e dezembro têm Natal e promoções. Todo janeiro volta ao patamar comum.
3. **Que comparação serve?** Janeiro contra janeiro. Em 2024 foram R$ 4,79 milhões. A receita **subiu** 1,6%.
4. **Quanto ela costuma variar?** De janeiro a outubro de 2025, a média foi 5,03 milhões, e a distância típica até a média, 0,22 milhão. Janeiro ficou a 0,7 distância típica da média: oscilação comum.

**Conclusão:** nada aqui justifica o corte. O número estava certo; a comparação, não.

## Interpretação para gestão

Antes de reagir a um número, faça três perguntas: comparado a quê? Quanto isso costuma variar? Que decisão muda se eu estiver errado? Quem reage a toda oscilação gasta energia com o acaso e chega sem fôlego ao problema verdadeiro.

## Erros comuns

- Comparar períodos com sazonalidade diferente.
- Comparar totais de grupos de tamanhos diferentes.
- Contar linhas sem saber o que é uma linha.
- Procurar dados que confirmem uma decisão já tomada.

## Limites da análise

- Um ano contra o anterior não separa crescimento de inflação: a receita está em valores correntes.
- Dez meses são poucos para conhecer bem a variação normal.
- Nada aqui diz se o marketing funciona. Essa pergunta fala de causa e volta na aula 13.

## Continue

- Notebook: [lab01_primeiro_contato](../laboratorios/unidade_01/lab01_primeiro_contato.ipynb)
- Exercícios: [lista da Unidade I](../atividades/lista_unidade_01.md), questões 1 a 4
- Convenções: [taxa, média e arredondamento](../docs/convencoes-de-calculo.md)
- Leituras: Becker (2015) e Anderson et al. (2020), na [bibliografia da unidade](../referencias/bibliografia_unidade_01.md)
- Próxima: [aula 2](aula_02.md)
