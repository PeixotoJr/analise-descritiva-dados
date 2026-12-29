# ADD-A32 – Oficina de Data Studio: dados e primeira página

**Pré-requisitos:** preparação dos dados ([aula 5](aula_05.md)) e KPIs ([aula 30](aula_30.md)). **Base:** `pedidos.csv` e `clientes.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Identificar a granularidade de cada tabela.
- Criar campos calculados com a agregação certa.
- Montar a primeira página do painel.
- Conferir os números e compartilhar com cuidado.

## Conceitos

O **Data Studio** é o antigo Looker Studio. Funciona no navegador e exige conta Google. Menus mudam; os conceitos abaixo valem em qualquer ferramenta.

**Dimensão** é o que separa (canal, mês). **Métrica** é o que se agrega (soma, contagem, média).

**Granularidade** responde: o que é uma linha? É a pergunta mais importante antes de conectar a tabela.

**Taxa é soma sobre soma.** Escreva a agregação na fórmula:

```text
SUM(atrasou) / COUNT(id_pedido)
```

Assim a taxa se recalcula a cada filtro. Nunca suba porcentagem pronta.

**Cinco verificações** antes de publicar: um total, uma soma, uma taxa, um filtro e uma data.

**Compartilhar** envolve duas permissões: quem vê a tela e com que credencial a tela lê os dados. Link aberto é publicação. Leve ao painel só os campos necessários.

## Exemplo resolvido: o que muda quando se juntam pedidos e clientes

Um analista junta `pedidos.csv` (3.000 linhas) com `clientes.csv` (1.200 linhas) para ter “tudo em uma tabela só”. Depois calcula medidas de clientes.

| Medida | Certo, por cliente | Na tabela juntada, por pedido |
|---|---:|---:|
| Número de clientes | 1.200 | 3.000 linhas, 1.099 clientes distintos |
| Satisfação média | 3,67 | 3,67 |
| Renda média | R$ 4.307 | R$ 4.336 |
| Cancelamento | 21,3% | 22,2% |

1. **O que é uma linha agora?** Um pedido. Quem comprou cinco vezes conta cinco vezes.
2. **Quem sumiu?** Os 101 clientes sem pedido no ano. São justamente os que mais interessam à retenção.
3. **A armadilha:** a satisfação bateu. Quem conferisse só essa linha aprovaria a tabela. Um número certo não valida os outros.

**Solução:** duas fontes no painel. Pedidos respondem sobre atraso e valor; clientes, sobre satisfação e cancelamento. Se for preciso juntar, resuma os pedidos por cliente **antes**, e mantenha todos os clientes.

## Interpretação para gestão

Guarde uma fonte oficial por assunto: dez cópias geram dez verdades. Quando o painel discordar da planilha, não pergunte quem errou. Pergunte o que é uma linha em cada um.

## Erros comuns

- Conectar antes de dizer o que é uma linha.
- Subir porcentagem pronta e tirar a média.
- Reenviar o arquivo inteiro para atualizar: no envio de CSV, o novo se soma ao anterior.
- Combinar tabelas só porque a ferramenta permite.

## Limites da análise

- Conferir a conta não confere a coleta. Um atraso não registrado continua invisível.
- Os limites e menus do Data Studio mudam. Consulte a documentação oficial.
- `pedidos.csv` é uma amostra. Seu total não bate, nem deve bater, com a receita de `lojas_mensal.csv`.

## Continue

- Notebook: [lab32_data_studio](../laboratorios/unidade_04/lab32_data_studio.ipynb)
- Guia: [Data Studio passo a passo](../guias/guia_data_studio.md)
- Projeto: [enunciado, etapas e rubrica](../avaliacoes/projeto_dashboard.md)
- Leituras: documentação do Data Studio, Wickham (2014) e Few (2006), na [bibliografia da unidade](../referencias/bibliografia_unidade_04.md)
- Próxima: [aula 33](aula_33.md)
