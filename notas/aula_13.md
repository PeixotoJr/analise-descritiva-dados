# ADD-A13 – Correlação: associação não é causa

**Pré-requisitos:** desvio-padrão ([aula 11](aula_11.md)) e forma da distribuição ([aula 12](aula_12.md)). **Base:** `lojas_mensal.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Descrever um gráfico de dispersão: direção, forma, força e exceções.
- Calcular e interpretar o coeficiente de correlação.
- Distinguir associação, explicação e causalidade.
- Identificar confundidores e o paradoxo de Simpson.

## Conceitos

Comece pelo gráfico. Depois, meça. A soma dos produtos dos desvios é positiva quando $x$ e $y$ costumam estar do mesmo lado das suas médias:

$$S_{xy}=\sum(x_i-\bar x)(y_i-\bar y)\qquad r=\frac{S_{xy}}{\sqrt{S_{xx}\,S_{yy}}}$$

O **coeficiente de Pearson** vai de −1 a 1 e não tem unidade. O sinal dá a direção; o módulo, a proximidade de uma **reta**. Ele não diz quanto $y$ muda, não vê curvas e não aponta quem causa quem.

**Três degraus:**

| Degrau | Exige | Serve para |
|---|---|---|
| Associação | dados | descrever |
| Explicação | modelo e controle de outras variáveis | prever, comparar |
| Causalidade | experimento ou desenho cuidadoso | intervir |

**Quando $x$ e $y$ andam juntos,** há quatro explicações a considerar: $x$ causa $y$; $y$ causa $x$; um terceiro fator, o **confundidor**, move os dois; ou é acaso, sobretudo quando se testam muitas variáveis.

**Paradoxo de Simpson:** a direção no total é oposta à direção dentro de cada grupo. Ocorre quando o grupo influencia as duas variáveis.

## Exemplo resolvido: ligar mais luzes vende mais?

Nos 288 registros, energia e receita têm $r=0{,}66$. É mais do que marketing e receita, com 0,45. Um gerente sugere aumentar o consumo.

1. **Há um terceiro fator?** O porte. A área tem $r=0{,}98$ com a energia e 0,69 com a receita. Loja grande gasta mais e vende mais.
2. **Vale dentro de cada loja?** Para tirar o porte, desconte de cada registro a média da própria loja. A correlação entre os desvios de energia e de receita cai para −0,06: praticamente nada.
3. **O que move a energia dentro da loja?** A temperatura do mês: em todas as 12 lojas, a correlação é positiva, de 0,46 a 0,79.

**Conclusão:** a associação de 0,66 existe, mas descreve o tamanho das lojas. Nos meses em que uma loja gasta mais energia do que o normal dela, a receita não é maior. A proposta não tem apoio nos dados.

## Interpretação para gestão

Decidir uma verba é **intervir**, e a correlação só descreve. Antes de agir, faça quatro perguntas: pode ser o contrário? Há um terceiro fator? Vale dentro dos grupos? Quantas relações foram testadas até achar esta? Quando a decisão for cara, faça um teste: sorteie quem recebe a ação.

## Erros comuns

- Escrever “influencia”, “gera” ou “impacta” quando só há correlação.
- Concluir que $r$ perto de zero quer dizer “sem relação”.
- Calcular $r$ com códigos de categoria.
- Descartar uma correlação só porque “correlação não é causa”. Ela é uma pista.

## Limites da análise

- Descontar a média de cada loja elimina o que é fixo nela, como a área. Não elimina o que muda no tempo.
- Não existe tabela universal de correlação fraca e forte. Depende da área.
- Um ponto isolado pode criar a correlação sozinho. Séries que crescem no tempo também se correlacionam sem ter ligação.

## Continue

- Laboratório web: [O que a correlação vê, e o que ela não vê](../web/modulos/correlacao/index.html)
- Notebook: [lab13_correlacao](../laboratorios/unidade_03/lab13_correlacao.ipynb)
- Exercícios: [lista da Unidade III](../atividades/lista_unidade_03.md), questões 1 a 4
- Leituras: Anderson et al. (2020) e Manly e Alberto (2019), na [bibliografia da unidade](../referencias/bibliografia_unidade_03.md)
- Próxima: [aula 14](aula_14.md)
