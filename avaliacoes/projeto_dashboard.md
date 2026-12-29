# Projeto final (AV3) – Dashboard empresarial

**Formato:** grupos de 3 ou 4. **Aulas:** 30 a 36. **Valor sugerido do projeto:** 10,0. O peso do projeto e da prova escrita dentro da AV3 é definido pelo professor.
**Ferramenta:** Data Studio (antigo Looker Studio) ou Streamlit. O Google AI Studio pode ser usado para crítica e protótipo, **com registro**.

## Desafio

Construir um painel que ajude **uma pessoa** a tomar **uma decisão** que se repete, e defendê-lo diante de uma diretoria.

## Temas

| Tema | Base | Decisão |
|---|---|---|
| A. Entregas da Rede Aroeira | `datasets/painel/painel_pedidos.csv` | Onde agir para reduzir atrasos |
| B. Metas das lojas | `datasets/painel/painel_lojas.csv` | Que lojas precisam de apoio |
| C. Retenção de clientes | `datasets/clientes.csv` (sintética) | Quem deve receber o programa |
| D. Tema próprio | Base pública com fonte e licença, ou dados de empresa **com autorização por escrito e sem dados pessoais** | Definida pelo grupo e aprovada pelo professor |

No tema A, o exemplo das aulas não pode ser só repetido: escolham outra decisão, outro recorte ou outro indicador principal.

## Etapas

| Etapa | Aula | Entrega |
|---|---:|---|
| 1. Fichas | 30 | Público, decisão e três fichas de indicador (resultado, processo, equilíbrio) |
| 2. Protótipo | 31 | Perguntas, desenho em papel, registro do teste e segunda versão |
| 3. Primeira página | 32 | Painel com três indicadores e tabela das cinco verificações |
| 4. Validação | 35 | Registro do `lab35_validacao`: conferência, teste de uso, revisão e três correções |
| 5. Banca | 36 | Apresentação de 6 min e 4 min de perguntas |

## Requisitos mínimos do painel

1. Título com escopo, data dos dados, fonte e definição dos indicadores.
2. De 3 a 5 cartões com referência ou meta justificada.
3. Um gráfico de evolução e um de comparação.
4. De 2 a 4 filtros e aviso para grupos pequenos.
5. Numerador e denominador visíveis em pelo menos uma taxa.
6. Nenhum dado pessoal desnecessário.

## Entrega final

Link com acesso de leitura e PDF do painel; base e dicionário de dados; fichas; registro de validação; relatório de até três páginas (decisão, achado, evidência, limite, ação); declaração de autoria e de uso de IA.

## Ficha do indicador (modelo)

| Campo | Preencher |
|---|---|
| Indicador e objetivo |  |
| Fórmula (numerador / denominador) |  |
| Inclui e exclui |  |
| Fonte e granularidade |  |
| Frequência |  |
| Referência e meta, com a origem da meta |  |
| Sentido |  |
| Dono |  |
| Ação se piorar |  |
| Como poderia ser burlado |  |
| Indicador de equilíbrio |  |

## Declaração de uso de IA (modelo)

| Data | Ferramenta | Para quê | Dados enviados | O que foi conferido | Quem conferiu |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

Se não houve uso: “O grupo não usou IA generativa neste projeto.” O grupo responde por todo número e texto, com ou sem IA. Omitir o uso reduz o critério “Defesa e responsabilidade” a zero.

## Rubrica

| Critério | Peso | Insuficiente (0–40%) | Adequado (50–80%) | Excelente (90–100%) |
|---|---:|---|---|---|
| Problema e público | 1,5 | Tema genérico, sem decisão | Decisão e usuário definidos | Decisão real, com momento de uso e consequência |
| Dados e cálculos | 2,0 | Números que não batem | Granularidade e taxas corretas | Verificação independente completa, com registro |
| Indicadores | 1,5 | Lista de métricas | Fichas completas | Metas justificadas e indicador de equilíbrio |
| Design e integridade | 1,5 | Poluído ou enganoso | Hierarquia clara, eixos corretos | Entendido em segundos, acessível, com definições |
| Interatividade | 1,0 | Ausente ou confusa | Filtros úteis | Filtros ligados a perguntas e aviso de grupo pequeno |
| Conclusão e limites | 1,5 | Opinião ou causa sem base | Quatro partes presentes | Ação proporcional à evidência e limite específico |
| Defesa e responsabilidade | 1,0 | Não explica o próprio trabalho | Responde com dados | Reconhece o que não sabe, cuida da privacidade e declara a IA |

**Teto por falha grave:** número principal errado limita “Dados e cálculos” a 40%; dado pessoal exposto limita “Defesa e responsabilidade” a zero.
**Avaliação individual:** o professor pode ajustar a nota em até 20% pela arguição de cada membro.
