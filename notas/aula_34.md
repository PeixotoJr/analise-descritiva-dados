# ADD-A34 – Dashboards para públicos diferentes e Google AI Studio

**Pré-requisitos:** design de dashboards ([aula 31](aula_31.md)) e filtros ([aula 33](aula_33.md)). **Base:** `painel_pedidos.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Diferenciar painel executivo, analítico e operacional.
- Escrever um comando estruturado para uma IA generativa.
- Auditar a resposta contra os dados.
- Decidir que dados podem ser enviados e declarar o uso.

## Conceitos

| | Executivo | Analítico | Operacional |
|---|---|---|---|
| Pergunta | estamos bem? | por quê? onde? | o que faço agora? |
| Conteúdo | poucos KPIs com meta | cortes, filtros, tabelas | fila, alertas, prazos |
| Texto | uma frase de síntese | definições | instrução curta |

**Regra de ouro:** mesma fonte e mesmas fórmulas em todas as versões.

**Alerta bom** tem persistência, amostra mínima, dono e ação.

**Google AI Studio** é o ambiente do Google para testar os modelos Gemini e criar protótipos. É diferente do Data Studio: um gera texto e código, o outro mostra dados.

**Comando verificável:** papel, contexto, dados, tarefa, regras e formato. Peça a **conta** de cada número, proíba causas e autorize a resposta “não há dado”.

**Método de auditoria:** numere, localize, recalcule, corte. Cada número precisa de uma linha na tabela. Cada “porque” precisa de uma evidência.

**Antes de colar dados:** o serviço é só para maiores de 18 anos. Na versão gratuita, pessoas do Google podem ler o que você envia, e a empresa pode aproveitá-lo em seus produtos. Por isso, nada de dado pessoal, sensível ou sigiloso. Confira os termos em vigor.

## Exemplo resolvido: o número certo que engana

Texto fictício, criado para esta nota, sobre as entregas em até sete dias:

> “(1) O aplicativo é mais rápido que o site: 76,3% contra 77,8%. (2) Na loja, 99,9% dos pedidos chegam em até sete dias. (3) Portanto, a loja quase não tem atraso.”

| Frase | Conferência | Veredito |
|---|---|---|
| 1 | os números existem, mas 76,3% é **menor** que 77,8% | leitura invertida |
| 2 | 1.602 de 1.604 | certa |
| 3 | atraso é passar do prazo **prometido**: 88 dos 1.602 atrasaram, 5,5% | conceito trocado |

**O que um verificador automático diria?** Que todos os números têm origem na tabela. E é verdade. Os dois erros estão na **leitura**, e não nos números.

**Mais um cuidado com a frase 1:** mesmo corrigida, a diferença entre site e aplicativo é de 1,5 ponto. Os intervalos de 95% se sobrepõem quase por inteiro: 72,5% a 79,8% no aplicativo e 74,9% a 80,4% no site. A frase que sobrevive é: “site e aplicativo entregam em ritmo parecido”.

**Regras a acrescentar ao comando:** defina cada indicador e peça que toda comparação diga qual número é o maior.

## Interpretação para gestão

A IA pode escrever o rascunho. Não pode assinar o parecer: quem assina responde. Tenha uma regra escrita sobre que dados podem ser enviados, porque a equipe já usa. E declare o uso: ferramenta, data, para quê, o que foi conferido e por quem.

## Erros comuns

- Reduzir o painel analítico e chamá-lo de executivo.
- Copiar o texto da IA sem recalcular.
- Perguntar à IA se a resposta dela está certa e parar aí.
- Colar dados de clientes em ferramenta gratuita.

## Limites da análise

- Os modelos podem responder de formas diferentes ao mesmo comando. Um teste não descreve todos.
- Os termos de uso e os produtos mudam. O resumo daqui é didático e não substitui o texto oficial.
- Sem acesso, ou com menos de 18 anos, audite o texto desta nota. O aprendizado é o mesmo.

## Continue

- Notebook: [lab34_paineis_ia](../laboratorios/unidade_04/lab34_paineis_ia.ipynb)
- Guia: [Google AI Studio com segurança](../guias/guia_google_ai_studio.md)
- Exercícios: [lista da Unidade IV](../atividades/lista_unidade_04.md), questões 29 e 30
- Leituras: Few (2006), guia do Google AI Studio e termos de uso da API Gemini, na [bibliografia da unidade](../referencias/bibliografia_unidade_04.md)
- Próxima: [aula 35](aula_35.md)
