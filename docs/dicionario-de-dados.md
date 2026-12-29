# Dicionário de dados

A **Rede Aroeira é fictícia** e todos os dados são **sintéticos**, gerados por `scripts/gerar_datasets.py` e `scripts/gerar_dados_painel.py` com semente fixa. Nenhuma linha descreve uma pessoa ou empresa real, e nenhum resultado vale como fato do mercado.

Arquivos em UTF-8, com vírgula como separador e ponto decimal.

## `clientes.csv`

1.200 linhas. **Uma linha é um cliente.** Use para cancelamento e satisfação.

| Coluna | Tipo e escala | Valores | Descrição |
|---|---|---|---|
| `id_cliente` | qualitativa nominal | 10001 a 11200 | código; não se soma nem se tira média |
| `idade` | quantitativa, razão | 18 a 82 | anos completos |
| `cidade` | qualitativa nominal | 5 cidades do Ceará | |
| `canal_preferido` | qualitativa nominal | Loja, Site, Aplicativo | preferência declarada |
| `renda_mensal` | quantitativa, razão | 711,70 a 23.943,21 | R$ |
| `meses_relacionamento` | quantitativa, razão | 1 a 120 | tempo como cliente |
| `satisfacao` | qualitativa ordinal | 1 a 5 | nota; prefira mediana e proporções |
| `reclamacoes` | quantitativa discreta, razão | 0 a 5 | quantidade |
| `cancelou` | qualitativa nominal binária | 0 ou 1 | 1 = cancelou |

## `pedidos.csv`

3.000 linhas. **Uma linha é um pedido** de 2025. É uma amostra: seu total não bate, nem deve bater, com a receita das lojas.

| Coluna | Tipo e escala | Valores | Descrição |
|---|---|---|---|
| `id_pedido` | qualitativa nominal | 500001 a 503000 | código único |
| `data` | data | 2025 | AAAA-MM-DD |
| `id_cliente` | qualitativa nominal | chave de `clientes.csv` | um cliente pode ter vários pedidos |
| `categoria` | qualitativa nominal | Eletro, Móveis, Informática, Utilidades | |
| `canal` | qualitativa nominal | Loja, Site, Aplicativo | onde o pedido foi feito |
| `quantidade` | quantitativa discreta, razão | 1 a 7 | itens |
| `preco_unitario` | quantitativa, razão | 35,53 a 3.236,81 | R$ |
| `valor_total` | quantitativa, razão | 36,01 a 6.726,32 | R$; quantidade × preço |
| `prazo_entrega_dias` | quantitativa, razão | 0 a 14 | dias até a entrega |
| `atrasou` | qualitativa nominal binária | 0 ou 1 | 1 = entregue após o prazo prometido |

O prazo **prometido** não está na base. Por isso ela não explica a causa dos atrasos.

## `pedidos_bruto.csv`

3.060 linhas, com defeitos inseridos de propósito para as aulas 5 e 6. Mesmas colunas de `pedidos.csv`. Encontrar e tratar os defeitos é o exercício: não use esta base em análises sem prepará-la.

## `lojas_mensal.csv`

288 linhas. **Uma linha é uma loja em um mês**: 12 lojas em 24 meses, de janeiro de 2024 a dezembro de 2025.

| Coluna | Tipo e escala | Valores | Descrição |
|---|---|---|---|
| `loja` | qualitativa nominal | L01 a L12 | |
| `mes` | data | primeiro dia do mês | |
| `area_m2` | quantitativa, razão | 497 a 1.771 | não muda no tempo |
| `funcionarios` | quantitativa discreta, razão | 13 a 40 | não muda no tempo |
| `marketing_mil` | quantitativa, razão | 8,1 a 44,8 | R$ mil no mês |
| `temperatura_c` | quantitativa, intervalar | 26,0 a 29,9 | média do mês, °C |
| `receita_mil` | quantitativa, razão | 207,7 a 907,9 | R$ mil no mês, sem corrigir inflação |
| `consumo_kwh` | quantitativa, razão | 8.310 a 25.353 | energia no mês |

## `painel/painel_pedidos.csv`

3.000 linhas. **Uma linha é um pedido**, pronta para o Data Studio: sem código de cliente e com a cidade.

| Coluna | Descrição |
|---|---|
| `id_pedido` | trate como texto |
| `data`, `canal`, `categoria`, `valor_total`, `prazo_entrega_dias`, `atrasou` | como em `pedidos.csv` |
| `cidade` | cidade do cliente |

## `painel/painel_lojas.csv`

144 linhas. **Uma linha é uma loja em um mês de 2025.**

| Coluna | Descrição |
|---|---|
| `loja`, `mes`, `area_m2`, `receita_mil` | como em `lojas_mensal.csv` |
| `receita_2024_mil` | receita da mesma loja, no mesmo mês de 2024 |
| `meta_mil` | 5% acima de 2024; é uma **hipótese didática** |
