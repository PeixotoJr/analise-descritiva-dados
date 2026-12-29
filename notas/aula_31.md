# ADD-A31 – Princípios de design de dashboards

**Pré-requisitos:** hierarquia ([aula 22](aula_22.md)) e KPIs ([aula 30](aula_30.md)). **Base:** `lojas_mensal.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Explicar o que é e o que não é um dashboard.
- Planejar a tela a partir de perguntas.
- Organizar visão geral, filtro e detalhe em uma grade.
- Testar um protótipo em papel.

## Conceitos

**Dashboard** é uma tela com as informações mais importantes para um objetivo, acompanhadas de relance. Se os dados não mudam ou ninguém volta a olhar, faça um relatório.

**Visão geral, filtro, detalhe** (Shneiderman, 1996). De cima para baixo, da pergunta mais ampla para a mais específica. A maioria dos acessos deve terminar no primeiro nível.

**Grade de 12 colunas:** divide bem por 2, 3, 4 e 6. Tamanho é importância. O canto superior esquerdo é do mais importante.

**Ponto de partida:** uma tela, três a cinco cartões, dois ou três gráficos, no máximo quatro filtros.

**Textos obrigatórios:** título com escopo, data dos dados, definição curta, fonte e aviso de limite. Em painel vivo, o título do bloco é uma **pergunta**, porque a afirmação envelhece.

**Papel antes da ferramenta.** No papel, as pessoas opinam sobre o conteúdo; na tela, sobre a cor.

## Exemplo resolvido: o painel da coordenadora de energia

**Uso:** reunião mensal, 15 minutos. **Decisão:** que loja visitar neste mês.

| Pergunta | Bloco | Colunas | Nível |
|---|---|---:|---:|
| O consumo está sob controle? | cartão: consumo por m² da rede, com meta | 3 | 1 |
| Quantas lojas subiram? | cartão: lojas acima do mesmo mês do ano anterior | 3 | 1 |
| Está mudando? | linha: consumo mensal, dois anos sobrepostos | 6 | 1 |
| Onde agir? | barras: variação por loja, ordenadas | 8 | 2 |
| O que mais olhar? | texto: definições e avisos | 4 | 2 |
| Que números levar à visita? | tabela: loja, área, consumo, variação | 12 | 3 |

**Conferir a grade:** $3+3+6=12$; $8+4=12$; 12. Tudo alinhado, sem sobreposição.

**O que saiu:** receita, ranking de consumo total e foto da loja. O ranking total saiu por um motivo: apontaria sempre L01, a maior, e não a que mudou.

**Teste em cinco passos:** mostrar por cinco segundos; dar uma tarefa (“que loja você visitaria?”); pedir que pense em voz alta; ficar calado; anotar onde a pessoa parou.

## Interpretação para gestão

Antes de pedir um painel, diga em que reunião ele será usado. Quando pedirem mais um bloco, pergunte qual sai. Se foi preciso explicar a tela, o painel falhou, e não o usuário.

## Erros comuns

- Abrir a ferramenta antes de escrever as perguntas.
- Fazer um painel para todos os públicos.
- Imitar o painel do carro.
- Usar escalas diferentes em gráficos vizinhos do mesmo indicador.
- Publicar sem data de atualização.

## Limites da análise

- As quantidades sugeridas são ponto de partida. Quem usa todo dia aguenta mais densidade.
- Grade correta não garante pergunta correta. Isso só o usuário responde.
- No celular, os blocos empilham. Confira se a ordem de leitura sobrevive.

## Continue

- Laboratório web: [Conserte este painel](../web/modulos/layout/index.html)
- Notebook: [lab31_layout](../laboratorios/unidade_04/lab31_layout.ipynb)
- Projeto, etapa 2: [protótipo em papel](../avaliacoes/projeto_dashboard.md)
- Exercícios: [lista da Unidade IV](../atividades/lista_unidade_04.md), questões 26 e 27
- Leituras: Few (2006), Shneiderman (1996) e Knaflic (2015), na [bibliografia da unidade](../referencias/bibliografia_unidade_04.md)
- Próxima: [aula 32](aula_32.md)
