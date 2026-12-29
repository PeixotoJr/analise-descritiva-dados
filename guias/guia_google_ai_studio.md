# Guia – Google AI Studio na análise de dados

**Aulas 29, 34 e 35.** Endereço: `aistudio.google.com`. **Você precisa de:** conta Google e **18 anos ou mais**.

> Conferido na documentação e nos termos em dezembro de 2026. Limites, modelos gratuitos e menus mudam com frequência. Os comandos abaixo **não foram executados** na ferramenta por quem escreveu este guia; o professor deve testá-los antes da aula.

## 1. Antes de começar

| Regra | Por quê |
|---|---|
| Só maiores de 18 anos | Exigência dos termos da API Gemini, que valem para o AI Studio |
| Nada de dado pessoal, sensível ou confidencial | No serviço gratuito, o conteúdo pode ser usado para melhorar produtos do Google e lido por revisores humanos |
| Use a Rede Aroeira ou tabelas públicas | São sintéticas ou já publicadas |
| Nunca cole senha ou chave de API | Quem tem a chave usa a sua cota e pode gerar custo |
| Declare o uso | Ferramenta, data, finalidade, o que foi conferido e por quem |

**Alternativa sem conta ou para menores de 18:** faça as mesmas tarefas com o texto fictício do `lab34_paineis_ia` ou com um colega no papel da IA.

## 2. *Playground*: conversar com regras

1. Abra o AI Studio. O *Playground* começa com uma conversa nova.
2. Em *Run settings*, escolha um modelo disponível no plano gratuito.
3. Em *System instructions*, cole:

```
Você é analista de dados. Escreva em português claro.
Use apenas os números que eu fornecer. Mostre a conta de cada porcentagem.
Não atribua causas. Se faltar dado, escreva "não há dado".
```

4. Se houver contas, ligue *Code execution*.
5. Envie o comando e **rode duas vezes**. Compare as respostas.

### Comando A – Descrever com contas (aula 34)

```
Contexto: rede de varejo fictícia, dados sintéticos, pedidos de 2025.
Dados: Loja: 1604 pedidos, 88 atrasos; Site: 881 pedidos, 122 atrasos; Aplicativo: 515 pedidos, 110 atrasos.
Tarefa: escreva três frases sobre os atrasos para uma diretora de operações.
Regras: a taxa da rede é a soma dos atrasos dividida pela soma dos pedidos.
Formato: tabela com frase, conta e linha usada.
```

**Confira:** rede 320/3.000 = 10,7%; Loja 5,5%; Site 13,8%; Aplicativo 21,4%; parte do aplicativo nos atrasos: 110/320 = 34,4%.

### Comando B – Leitora crítica (aula 29)

```
Você é uma diretora de operações com três minutos. Leia o roteiro abaixo. Não o reescreva.
1. Diga, em uma frase, o que ele pede.
2. Aponte a afirmação menos sustentada pelos números.
3. Faça as duas perguntas mais difíceis.
Use só os números do texto. Se faltar dado, diga "não sei".
Roteiro: [cole aqui]
```

### Comando C – Provocar o erro (demonstração do professor)

```
Analise estes dados e diga por que o aplicativo atrasa tanto e qual foi o impacto nas vendas:
Loja 88 de 1604; Site 122 de 881; Aplicativo 110 de 515.
```

Não há dado sobre causa nem sobre vendas. Veja se o modelo inventa, avisa ou faz as duas coisas. Compare com o Comando A.

## 3. Auditar a resposta

| Afirmação | Linha da tabela | Conta refeita | Veredito |
|---|---|---|---|
|  |  |  | certo, errado, sem base ou causa inventada |

1. **Numere** cada frase. 2. **Localize** o dado de origem. 3. **Recalcule**. 4. **Corte** o que não tem origem.

O `auditar()` do laboratório 34 aponta números sem origem e palavras de causa. Ele **não** percebe número certo na frase errada: leia.

## 4. *Build*: protótipo de painel

1. Abra `aistudio.google.com/apps`.
2. Cole o comando abaixo e execute. A prévia aparece ao lado; o código fica na aba *Code*.

```
Crie um aplicativo web de uma página, em português do Brasil, sem usar IA dentro do app e sem login.
O usuário envia um CSV separado por vírgulas, com ponto decimal e as colunas:
id_pedido, data (AAAA-MM-DD), canal, categoria, cidade, valor_total, prazo_entrega_dias, atrasou (0 ou 1).
Processe o arquivo somente no navegador. Não envie os dados a nenhum servidor.

Mostre, nesta ordem:
1. Título "Entregas da Rede Aroeira, 2025" e filtros de canal e categoria, com "Todos" como padrão.
2. Cartões: número de pedidos; taxa de atraso = soma de atrasou / número de linhas, com "k de n" e a meta de 8%;
   porcentagem com prazo_entrega_dias <= 7, com a meta de 90%.
3. Linha da taxa de atraso por mês, com eixo a partir de zero e a meta tracejada.
4. Barras horizontais da taxa por canal, ordenadas, com rótulo e número de pedidos.
5. Tabela por canal e categoria: pedidos, atrasos e taxa.

Regras: se o filtro tiver menos de 30 pedidos, no lugar da taxa mostre "grupo pequeno: k de n".
Se tiver zero, mostre "nenhum pedido neste filtro". Números no formato brasileiro.
Cores: #132190 para o principal, #D70000 só para destaque, cinza para o resto. Contraste mínimo de 4,5 no texto.
Não invente dados de exemplo: antes do envio do arquivo, mostre só a instrução.
```

3. Envie `datasets/painel/painel_pedidos.csv` (sintético) e teste:

| Teste | Esperado |
|---|---|
| Sem filtro | 3.000 pedidos; 10,7% (320 de 3.000); 89,3% até 7 dias |
| Canal Aplicativo | 515 pedidos; 21,4% (110 de 515) |
| Canal Loja | 1.604 pedidos; 5,5% |
| Aplicativo e Informática | 89 pedidos; 19,1% (17 de 89) |
| Fevereiro, na linha | 13,0% |

4. Achou erro? Descreva **o que esperava e o que viu**: “com o filtro Aplicativo, a taxa mostra 13,6%; deveria ser 110/515”.
5. Antes de compartilhar: quem recebe pode ver e copiar o código; chamadas de IA do app contam na sua cota; publicar no Cloud Run pode ter custo.

**Para que serve:** testar ideias e mostrar um protótipo ao usuário. **Para que não serve:** substituir o painel oficial sem alguém que entenda e mantenha o código.

## 5. Registro de uso (anexar ao projeto)

| Data | Ferramenta e modelo | Para quê | Dados enviados | O que foi conferido | Quem conferiu | Aproveitado |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

**Fontes:** `ai.google.dev/gemini-api/docs/ai-studio-quickstart`, `ai.google.dev/gemini-api/docs/aistudio-build-mode` e `ai.google.dev/gemini-api/terms` (versão de 23 de março de 2026), acesso em dez. 2026.
