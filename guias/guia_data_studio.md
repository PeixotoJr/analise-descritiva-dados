# Guia – Primeira página no Data Studio (antigo Looker Studio)

**Aula 32.** Tempo: 50 min. **Você precisa de:** conta Google e o arquivo `datasets/painel/painel_pedidos.csv`.

> **Nome:** em abril de 2026 o Google voltou a chamar o Looker Studio de **Data Studio**. É o mesmo produto. O endereço é `datastudio.google.com`.
> **Menus:** foram conferidos na documentação em dezembro de 2026, em inglês. Os nomes em português e a posição dos botões podem variar. Este roteiro **não foi executado** dentro da ferramenta; faça-o uma vez antes da aula.

## 1. Conectar os dados

1. Entre em `datastudio.google.com`.
2. *Create* (Criar) → *Data source* (Fonte de dados).
3. Escolha o conector *CSV file upload* e envie `painel_pedidos.csv`.
4. Espere o envio terminar e clique em *Connect* (Conectar).

**O conector não aparece?** A documentação informa que o recurso está sendo liberado aos poucos. Alternativa:

1. Crie uma Google Planilha.
2. **Antes de importar**, vá em *Arquivo → Configurações* e mude a localidade para **Estados Unidos**. O CSV usa ponto decimal; na localidade Brasil, `941.22` pode ser lido como texto ou outro número.
3. *Arquivo → Importar*, envie o CSV e, no Data Studio, use o conector *Google Sheets*.

**Regras do upload:** UTF-8; vírgula como separador; cabeçalho só com letras, números e `_`; até 100 MB por conjunto. Arquivo novo é **acrescentado** ao anterior, sem remover repetidos: não envie o mesmo arquivo duas vezes.

## 2. Revisar os campos

| Campo | Tipo | Agregação padrão |
|---|---|---|
| id_pedido | Texto | nenhuma |
| data | Data | – |
| canal, categoria, cidade | Texto | – |
| valor_total | Número (moeda, BRL) | Soma |
| prazo_entrega_dias | Número | Média |
| atrasou | Número | Soma |

## 3. Criar os campos calculados

Na fonte de dados: *Add a field* → *Add calculated field*. Digite o nome e a fórmula.

```
Taxa de atraso
SUM(atrasou) / COUNT(id_pedido)

Ticket medio
SUM(valor_total) / COUNT(id_pedido)

Ate 7 dias
SUM(CASE WHEN prazo_entrega_dias <= 7 THEN 1 ELSE 0 END) / COUNT(id_pedido)

Aviso
CASE WHEN COUNT(id_pedido) < 30 THEN "grupo pequeno" ELSE "ok" END
```

Formate `Taxa de atraso` e `Ate 7 dias` como porcentagem com uma casa.

## 4. Montar a página

1. Crie o relatório a partir da fonte. Escolha um tema claro e ligue a grade.
2. **Título:** “Entregas da Rede Aroeira, jan. a dez. 2025”.
3. **Quatro cartões** (*scorecard*): Taxa de atraso, Até 7 dias, Pedidos (contagem de id_pedido) e Ticket médio. Escreva a meta abaixo de cada um: 8%, 90%, –, R$ 900 (hipóteses didáticas).
4. **Série temporal:** dimensão `data`, por mês; métrica Taxa de atraso; linha de referência em 8%; eixo a partir do zero.
5. **Barras:** dimensão `canal`; métrica Taxa de atraso; ordem decrescente.
6. **Tabela:** canal, categoria, contagem de pedidos, soma de `atrasou`, Taxa de atraso, Aviso.
7. **Controles:** período e lista de canal, no alto.
8. **Rodapé:** “Dados sintéticos. Atraso: entregue após o prazo prometido. Dados até 31/12/2025.”

## 5. Conferir

| Verificação | Esperado |
|---|---:|
| Pedidos | 3.000 |
| Soma de valor_total | R$ 2.630.385,50 |
| Taxa de atraso | 10,7% |
| Até 7 dias | 89,3% |
| Ticket médio | R$ 877 |
| Taxa com o filtro Aplicativo | 21,4% (110 de 515) |
| Site / Loja | 13,8% (122 de 881) / 5,5% (88 de 1.604) |
| Pedidos em fevereiro | 231 |

| Mês | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pedidos | 239 | 231 | 258 | 241 | 264 | 255 | 229 | 258 | 253 | 278 | 225 | 269 |
| Atraso (%) | 8,4 | 13,0 | 12,8 | 13,3 | 9,8 | 8,6 | 11,4 | 9,3 | 11,1 | 10,1 | 8,0 | 12,3 |

| Sintoma | Causa provável |
|---|---|
| 6.000 pedidos | arquivo enviado duas vezes |
| 13,6% de atraso | média das taxas dos canais |
| Valor absurdo | ponto decimal lido errado |
| Mês com número estranho | dia e mês trocados na data |
| Cartão não muda com o filtro | fontes diferentes ou filtro local |

O notebook `lab32_data_studio` faz essa comparação e sugere a causa.

## 6. Interação

- Teste o filtro de canal e recarregue a página: os controles voltam ao padrão.
- Ligue o filtro cruzado nas barras e escreva no título: “clique em um canal para filtrar”.
- Escolha Aplicativo e um mês: quantos pedidos restaram? O aviso apareceu na tabela?

## 7. Compartilhar

1. Compartilhe com o professor como **leitor**. Prefira pessoas específicas a “qualquer um com o link”.
2. Confira a **credencial da fonte**: do proprietário (o leitor vê os dados sem ter acesso ao arquivo) ou do leitor.
3. Baixe o PDF: é a reserva para o dia da banca.
4. Abra em outra conta ou janela anônima e refaça duas verificações.

**Fontes:** documentação do Data Studio, em `docs.cloud.google.com/data-studio` (páginas *welcome*, *upload-csv-files*, *about-calculated-fields* e *explore-your-data*), acesso em dez. 2026.
