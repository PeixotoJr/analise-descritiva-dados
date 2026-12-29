# ADD-A02 – Natureza e taxonomia dos dados

**Pré-requisitos:** unidade de observação e variável ([aula 1](aula_01.md)). **Base:** `clientes.csv` e `lojas_mensal.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Classificar variáveis em qualitativas ou quantitativas, discretas ou contínuas.
- Identificar a escala de medida.
- Escolher contas e gráficos permitidos em cada escala.
- Diferenciar dados estruturados, semiestruturados e não estruturados.

## Conceitos

O programa calcula a média de qualquer coluna de números. Ele não sabe o que os números significam. O **significado** define o tipo, e não a forma como o valor foi digitado.

**Duas perguntas classificam quase tudo:**

1. Faz sentido somar ou tirar a diferença? Se não, a variável é **qualitativa**, mesmo escrita com algarismos, como CEP e matrícula.
2. Entre dois valores vizinhos cabe outro? Se não, é **discreta** (número de reclamações). Se sim, é **contínua** (consumo de energia).

**Escalas de medida**, na proposta de Stevens. Cada uma acrescenta uma propriedade à anterior:

| Escala | Acrescenta | Permite | Centro usual | Exemplo |
|---|---|---|---|---|
| Nominal | identidade | contar | moda | canal, cidade |
| Ordinal | ordem | ordenar | mediana | nota de satisfação |
| Intervalar | distância | somar e subtrair | média | temperatura em °C |
| Razão | zero absoluto | multiplicar e dividir | média | receita, prazo, idade |

**Teste da razão:** troque a unidade de medida. Se “o dobro” continuar sendo o dobro, a escala é de razão. Trocar kWh por Wh mantém o dobro; trocar °C por °F, não. Por isso “a temperatura subiu 10%” não é informação.

**Variável 0 ou 1** é nominal, mas tem um atalho útil: a média é a proporção de uns. Em `clientes.csv`, a média de `cancelou` é a taxa de cancelamento: 255 de 1.200, ou 21,3%.

**Estrutura:** tabela com colunas fixas é dado estruturado. JSON e e-mail têm rótulos, mas forma variável: semiestruturado. Texto livre, áudio e foto são não estruturados e precisam virar variáveis. Essa conversão é uma decisão de medida: outra pessoa classificaria igual?

## Exemplo resolvido: classificar `lojas_mensal.csv`

| Coluna | Duas perguntas | Classificação | Resumo adequado |
|---|---|---|---|
| `loja` | L02 menos L01 não existe | qualitativa nominal | contagem |
| `mes` | tem ordem e distância; não tem zero absoluto | data, intervalar | linha no tempo |
| `area_m2` | soma faz sentido; cabe valor entre dois vizinhos | contínua, razão | média, quartis |
| `funcionarios` | soma faz sentido; não há meia pessoa | discreta, razão | média, mediana |
| `temperatura_c` | diferença faz sentido; o zero é convenção | contínua, intervalar | média; nunca porcentagem |
| `receita_mil` | o zero é nenhuma receita | contínua, razão | média, variação percentual |

**Armadilha da base:** `area_m2` não muda ao longo dos 24 meses. Tratar as 288 linhas como 288 áreas independentes repete 24 vezes a mesma informação de cada uma das 12 lojas.

**E a satisfação, de 1 a 5?** A escala garante a ordem, não a distância. Comece pela distribuição: a maioria escolheu 4 ou 5 (58,8%), e poucos ficaram em 1 ou 2 (12,0%). A mediana é 4. A média, 3,67, serve para acompanhar a evolução, desde que se avise que ela trata as distâncias como iguais.

## Interpretação para gestão

Classificar bem é metade da escolha do gráfico e evita constranger quem apresenta. Colete na escala mais rica possível e simplifique depois: a renda vira faixa, mas a faixa não volta a ser renda.

**Privacidade faz parte da classificação.** Além de tipo e escala, pergunte se a coluna identifica alguém. Nome e CPF identificam sozinhos. Cidade, idade e renda, juntas, também podem identificar. Se a variável não muda a decisão, não colete.

## Erros comuns

- Calcular média de código.
- Perder o zero à esquerda ao abrir a base em planilha.
- Calcular porcentagem em escala intervalar.
- Mostrar média de nota sem mostrar a distribuição.

## Limites da análise

- A classificação depende do uso. Idade em anos completos é contínua por natureza e discreta no registro: anote a escolha.
- As quatro escalas são um guia, e não uma lei. A média de escala ordinal é discutida há décadas.
- A orientação sobre dados pessoais é didática. Casos concretos pedem apoio jurídico ou do encarregado de dados.

## Continue

- Notebook: [lab02_taxonomia](../laboratorios/unidade_01/lab02_taxonomia.ipynb)
- Exercícios: [lista da Unidade I](../atividades/lista_unidade_01.md), questões 5 a 9
- [Dicionário de dados](../docs/dicionario-de-dados.md), com tipo e escala de cada coluna
- Leituras: Anderson et al. (2020), Doane e Seward (2014) e Stevens (1946), na [bibliografia da unidade](../referencias/bibliografia_unidade_01.md)
- Próxima: [aula 3](aula_03.md)
