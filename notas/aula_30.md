# ADD-A30 – Indicadores-chave de desempenho (KPIs)

**Pré-requisitos:** probabilidade condicional ([aula 3](aula_03.md)) e storytelling ([aula 29](aula_29.md)). **Base:** `painel_pedidos.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Diferenciar métrica e indicador-chave.
- Escrever a ficha completa de um indicador.
- Escolher entre total, média e taxa.
- Prever como um indicador pode ser distorcido.

## Conceitos

**Métrica** é qualquer medida do negócio. **KPI** é a métrica ligada a um objetivo, com meta, dono e ação prevista. Teste: se o número piorar, alguém faz algo diferente?

**Ficha do indicador:** objetivo, fórmula, o que inclui e exclui, fonte, frequência, referência e meta, sentido, dono, ação se piorar e risco de distorção. Sem ficha, duas áreas calculam o “mesmo” número e brigam na reunião.

**Total ou taxa?** O total dimensiona esforço. A taxa compara desempenho. Mostre a taxa com o denominador.

**Taxa da rede é soma sobre soma.** A média das taxas dá o mesmo peso a grupos de tamanhos diferentes.

**Resultado e processo.** O de resultado diz se deu certo, mas tarde. O de processo avisa antes.

**Lei de Goodhart:** quando uma medida vira meta, as pessoas ajustam a medida. Acompanhe em pares: velocidade com qualidade, volume com margem.

## Exemplo resolvido: entregas em até sete dias

A meta, hipotética, é entregar 90% dos pedidos em até sete dias. Como está a rede?

| Canal | Pedidos | Em até 7 dias | Taxa |
|---|---:|---:|---:|
| Loja | 1.604 | 1.602 | 99,9% |
| Site | 881 | 685 | 77,8% |
| Aplicativo | 515 | 393 | 76,3% |
| **Rede** | **3.000** | **2.680** | **89,3%** |

1. **Conta errada:** $(99{,}9+77{,}8+76{,}3)/3=84{,}6\%$.
2. **Conta certa:** $2.680/3.000=89{,}3\%$. Aqui a média das taxas erra para baixo, porque o canal com o melhor resultado é o maior.
3. **Distância da meta:** $(89{,}3-90)/90=-0{,}8\%$. Perto. Com a conta errada, pareceria longe.
4. **O que o total esconde:** site e aplicativo entregam pouco mais de três quartos no prazo de sete dias. A loja física puxa a rede para cima, porque muita gente leva o produto na hora.

**Decisão:** uma meta por tipo de canal. A meta única deixa a loja confortável e não mostra o que acontece na entrega em casa.

**Como burlar?** Convencer o cliente a retirar na loja, ou recusar pedidos para longe. **Indicador de equilíbrio:** proporção de pedidos recusados ou convertidos em retirada.

## Interpretação para gestão

Nunca mostre um número sem referência. Defina as faixas (na meta, perto, longe) **antes** de ver o resultado. Se houver bônus, o indicador de equilíbrio é obrigatório.

## Erros comuns

- Cartão com número e sem meta.
- Média de porcentagens.
- Meta escolhida depois do resultado.
- Mudar a fórmula e manter a linha do tempo.
- Confundir ponto percentual com porcentagem: de 10% para 11% é 1 ponto, ou 10% de aumento.

## Limites da análise

- Entregar em até sete dias não é o mesmo que entregar no prazo **prometido**. São dois indicadores.
- A meta é hipotética. Metas reais vêm do histórico, da promessa ao cliente ou da capacidade.
- A relação entre processo e resultado é hipótese até ser testada.

## Continue

- Notebook: [lab30_kpis](../laboratorios/unidade_04/lab30_kpis.ipynb)
- Projeto, etapa 1: [fichas dos indicadores](../avaliacoes/projeto_dashboard.md)
- Exercícios: [lista da Unidade IV](../atividades/lista_unidade_04.md), questões 24 e 25
- Leituras: Few (2006) e Anderson et al. (2020), na [bibliografia da unidade](../referencias/bibliografia_unidade_04.md)
- Próxima: [aula 31](aula_31.md)
