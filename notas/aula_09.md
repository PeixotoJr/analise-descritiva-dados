# ADD-A09 – Média, mediana e moda

**Pré-requisitos:** escalas ([aula 2](aula_02.md)) e forma da distribuição ([aula 8](aula_08.md)). **Base:** `clientes.csv` e `pedidos.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Calcular e interpretar média, mediana e moda.
- Prever como cada uma reage a um valor extremo.
- Usar média ponderada quando os grupos têm tamanhos diferentes.
- Escolher a medida conforme os dados e a decisão.

## Conceitos

| Medida | O que é | Escala mínima | Boa para |
|---|---|---|---|
| Média | o valor de cada um, se o total fosse repartido por igual | intervalar | totais |
| Mediana | o valor do meio: metade abaixo, metade acima | ordinal | o típico, com cauda longa |
| Moda | o valor mais frequente | nominal | o mais comum |

$$\bar x=\frac{\sum x_i}{n}$$

A média é um **ponto de equilíbrio**: as distâncias dos dois lados se anulam. Por isso um valor distante a puxa com força. A mediana só conta quantos casos há de cada lado.

**Média e mediana denunciam a forma.** A média é puxada para o lado da cauda. Na renda dos clientes, a média é R$ 4.307 e a mediana, R$ 3.690: cauda à direita, e 60,8% ganham menos que a média. É um indício, não uma prova: confirme no histograma.

**Média ponderada.** Cada grupo pesa conforme o que representa:

$$\bar x_p=\frac{\sum w_i x_i}{\sum w_i}$$

**Média geométrica.** Serve para taxas que se multiplicam, como crescimento e juros. Subir 50% e depois cair 50% dá média comum zero, mas o resultado é uma perda de 25%.

**Efeito de composição.** Todas as categorias podem subir e a média geral cair, se crescer a fatia das mais baratas. Quando uma média geral se mexer, abra por grupo antes de explicar.

## Exemplo resolvido: quando o peso importa?

A diretora recebe os resultados por canal e quer os da rede.

| Canal | Pedidos | Valor médio (R$) | Atrasos |
|---|---:|---:|---:|
| Aplicativo | 515 | 861,58 | 21,4% |
| Site | 881 | 879,85 | 13,8% |
| Loja | 1.604 | 880,00 | 5,5% |

1. **Valor médio, sem peso:** $(861{,}58+879{,}85+880{,}00)/3=873{,}81$.
2. **Valor médio, com peso:** $(515\times861{,}58+881\times879{,}85+1.604\times880{,}00)/3.000=876{,}80$.
3. **Atraso, sem peso:** 13,6%.
4. **Atraso, com peso:** 320 atrasos em 3.000 pedidos, ou 10,7%.

No valor médio, o erro é de R$ 2,99, quase nada, porque os canais são parecidos. No atraso, a média simples exagera em 2,9 pontos percentuais: trata o aplicativo, que tem o pior resultado e menos pedidos, como se fosse do tamanho da loja.

**Conclusão:** ignorar o peso engana quando os grupos diferem no tamanho **e** no resultado. Como só se descobre isso depois de calcular, pondere sempre.

## Interpretação para gestão

Defina a medida antes de ver o resultado, a partir da decisão. Orçar a folha pede média, porque só ela, vezes o número de casos, devolve o total. Descrever o cliente pede mediana. Comprar tamanhos de uniforme pede moda. Se as medidas divergem, a divergência é a história: mostre as duas e explique.

## Erros comuns

- Dizer “a maioria” quando se calculou a média.
- Tirar média simples de médias, taxas ou porcentagens.
- Achar a mediana sem ordenar os dados.
- Fazer média de medianas: ela não dá a mediana do conjunto.

## Limites da análise

- Centro sem dispersão conta meia história. As aulas 10 e 11 completam.
- Com dois picos, nenhuma medida única descreve o típico. Separe os grupos.
- A média aparada, que descarta as pontas, ajuda contra extremos legítimos, mas exige dizer quanto foi descartado.

## Continue

- Laboratório web: [Qual é o cliente típico?](../web/modulos/centro/index.html)
- Notebook: [lab09_tendencia_central](../laboratorios/unidade_02/lab09_tendencia_central.ipynb)
- Exercícios: [lista da Unidade II](../atividades/lista_unidade_02.md), questões 9 a 13
- Convenções: [taxa: soma sobre soma](../docs/convencoes-de-calculo.md)
- Leituras: Anderson et al. (2020) e Freund (2006), na [bibliografia da unidade](../referencias/bibliografia_unidade_02.md)
- Próxima: [aula 10](aula_10.md)
