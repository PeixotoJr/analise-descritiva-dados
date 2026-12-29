# ADD-A22 – Princípios de design da informação

**Pré-requisitos:** percepção visual ([aula 21](aula_21.md)). **Base:** `lojas_mensal.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Identificar ruído visual e removê-lo.
- Criar hierarquia de leitura.
- Escrever títulos que afirmam a mensagem.
- Formatar números para o leitor.

## Conceitos

**Dado e ruído.** Tufte propõe comparar a tinta que mostra dados com a tinta total. Na prática, uma pergunta basta: se eu apagar isto, o leitor perde informação? Não perde, apague. Perde pouco, clareie. Perde muito, destaque.

O objetivo é facilitar a leitura, e não economizar tinta. Um gráfico sem eixo nem unidade é limpo e inútil.

**Hierarquia.** Primeiro a mensagem, depois a evidência, por último o contexto. Tamanho, peso, cor e espaço criam essa ordem.

**Título que afirma** diz o que ver. “Consumo por loja” descreve. “Só uma loja aumentou o consumo em mais de 5%” afirma. Unidade e período vão no subtítulo.

**Precisão útil.** Mostre a casa decimal que muda a decisão. Unidade uma vez só. Nome por extenso, na língua do leitor.

**Mínimo obrigatório:** título, unidade, período e fonte.

## Exemplo resolvido: uma tabela que esconde a notícia

A coordenação de energia recebe todo mês esta tabela, em ordem de código:

| LOJA | KWH24 | KWH25 | VAR |
|---|---|---|---|
| L01 | 288674 | 284396 | −0,014819 |
| L02 | 117709 | 115215 | −0,021188 |
| L04 | 178735 | 182080 | 0,018715 |
| L06 | 214676 | 211641 | −0,014138 |
| L12 | 134844 | 142174 | 0,054359 |

**Quatro mudanças:** ordenar pela coluna da mensagem; arredondar; escrever a unidade uma vez; afirmar no título.

**L12 aumentou o consumo em 5%; as outras quase não mudaram**

| Energia, mil kWh | 2024 | 2025 | Variação |
|---|---:|---:|---:|
| L12 | 134,8 | 142,2 | **+5,4%** |
| L04 | 178,7 | 182,1 | +1,9% |
| L06 | 214,7 | 211,6 | −1,4% |
| L01 | 288,7 | 284,4 | −1,5% |
| L02 | 117,7 | 115,2 | −2,1% |

**O que ficou de fora?** Sete lojas, o consumo por metro quadrado e a receita. Foi uma escolha, e alguém precisa assumi-la. A tabela completa vai para o anexo.

## Interpretação para gestão

Simplificar é escolher. Ao pedir um relatório, diga qual pergunta ele responde e exija que o título traga a resposta. Os títulos, lidos em sequência, devem contar a história.

## Erros comuns

- Aceitar o padrão do programa como versão final.
- Enfeitar para “ficar mais bonito”.
- Usar rótulo em todas as barras e também grade: é repetição.
- Limpar tanto que some a unidade ou o período.

## Limites da análise

- O título que afirma não pode ir além do gráfico. “L12 consumiu mais” cabe; “L12 desperdiça” não cabe.
- A proporção dado-tinta é um princípio, e não uma medida a maximizar.
- O que é ruído para um público pode ser essencial para outro.

## Continue

- Notebook: [lab22_redesenho](../laboratorios/unidade_04/lab22_redesenho.ipynb)
- Exercícios: [lista da Unidade IV](../atividades/lista_unidade_04.md), questões 4 a 6
- Leituras: Tufte (2001) e Knaflic (2015), na [bibliografia da unidade](../referencias/bibliografia_unidade_04.md)
- Próxima: [aula 23](aula_23.md)
