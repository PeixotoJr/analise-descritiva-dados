# ADD-A16 – Regressão linear múltipla

**Pré-requisitos:** inferência ([aula 15](aula_15.md)) e variáveis indicadoras ([aula 6](aula_06.md)). **Base:** `lojas_mensal.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Interpretar coeficientes parciais: “mantidas as demais”.
- Usar variáveis indicadoras para categorias.
- Comparar modelos com $R^2$ ajustado e erro típico.
- Explicar o que muda quando uma variável entra.

## Conceitos

O modelo múltiplo usa várias explicativas ao mesmo tempo. O critério continua sendo a menor soma de quadrados:

$$\hat y=b_0+b_1x_1+b_2x_2+\dots+b_kx_k$$

**Coeficiente parcial** é a diferença média em $y$ por unidade de $x_j$, entre casos **iguais nas outras** variáveis do modelo.

**Categoria** entra como 0 ou 1, com uma indicadora a menos que o número de categorias. A que fica de fora é a referência, e os coeficientes se leem contra ela.

**Modelo da rede,** com os 288 registros e receita em R$ mil:

| Variável | Coeficiente | Erro-padrão | Leitura, mantidas as demais |
|---|---:|---:|---|
| Intercepto | 79,3 | 7,3 | ponto de apoio |
| Marketing (R$ mil) | 4,49 | 0,19 | R$ 4,5 mil por R$ 1 mil |
| Área (m²) | 0,205 | 0,005 | R$ 205 por m² |
| Novembro ou dezembro | 173,1 | 5,3 | R$ 173 mil a mais no mês |

**Comparar modelos.** O $R^2$ nunca cai quando se acrescenta uma variável, nem que seja ruído. O ajustado cobra um preço por variável:

$$\bar R^2=1-(1-R^2)\frac{n-1}{n-k-1}$$

**Viés de variável omitida** ocorre quando a variável esquecida afeta $y$ **e** está ligada a um $x$ que ficou. Sem uma das duas condições, a omissão só aumenta o ruído.

**Interação** permite que o efeito de uma variável dependa de outra. Inclua-a porque o negócio a sugere.

## Exemplo resolvido: o mistério da loja L01

Na [aula 14](aula_14.md), L01 vendeu R$ 81 mil abaixo do previsto pela área. Teria um gerente ruim? Em junho, ela gastou só R$ 16,4 mil em marketing; L03, quase do mesmo tamanho, gastou R$ 43,8 mil.

| | L01 | L03 |
|---|---:|---:|
| Intercepto | 79,3 | 79,3 |
| Marketing | $4{,}49\times16{,}4=73{,}7$ | $4{,}49\times43{,}8=196{,}8$ |
| Área | $0{,}205\times1.771=362{,}7$ | $0{,}205\times1.693=346{,}7$ |
| Junho (0) | 0 | 0 |
| **Previsto** | **515,7** | **622,9** |
| Observado | 510,1 | 647,0 |
| Resíduo novo | −5,6 | +24,1 |
| Resíduo só com a área | −80,9 | +73,7 |

As parcelas usam os coeficientes sem arredondar.

**Conclusão:** L01 vendeu quase o esperado para uma loja daquele tamanho com **aquela verba**. A diferença atribuída ao gerente era, em boa parte, diferença de marketing. Quem decidiu a verba?

## Interpretação para gestão

Cada variável incluída torna a comparação mais justa. Antes de avaliar pessoas por um resíduo, pergunte o que o modelo não sabe. E não compare o tamanho dos coeficientes para achar o mais importante, porque as unidades são diferentes. Use variações realistas: R$ 10 mil a mais de marketing vêm com R$ 45 mil; 100 m² a mais, com R$ 20 mil.

## Erros comuns

- Esquecer o “mantidas as demais”.
- Incluir como explicativa algo que é consequência de $y$, como a comissão sobre a venda.
- Incluir todas as indicadoras de uma categoria.
- Jogar tudo no modelo e ver o que “dá significante”.

## Limites da análise

- Aluguel, margem, localização e concorrência não estão na base.
- O modelo supõe que R$ 1 mil de marketing rende o mesmo em qualquer loja e época. Os dados sugerem que rende mais no fim do ano.
- Coeficiente parcial continua sendo associação. “Mantidas as demais” vale só para as que estão no modelo.

## Continue

- Laboratório web: [Você consegue vencer os mínimos quadrados?](../web/modulos/minimos-quadrados/index.html), para rever o critério
- Notebook: [lab16_multipla](../laboratorios/unidade_03/lab16_multipla.ipynb)
- Exercícios: [lista da Unidade III](../atividades/lista_unidade_03.md), questões 13 a 16
- Leituras: Doane e Seward (2014) e Manly e Alberto (2019), na [bibliografia da unidade](../referencias/bibliografia_unidade_03.md)
- Próxima: [aula 17](aula_17.md)
