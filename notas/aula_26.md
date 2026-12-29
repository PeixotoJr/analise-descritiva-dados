# ADD-A26 – Boxplots e comparação entre grupos

**Pré-requisitos:** quartis e boxplot ([aula 10](aula_10.md)) e intervalo de confiança ([aula 15](aula_15.md)). **Base:** `pedidos.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Comparar vários grupos com boxplots.
- Reconhecer o que o boxplot esconde.
- Distinguir variação dos dados e incerteza da média.
- Escrever a comparação sem exagerar.

## Conceitos

Leia nesta ordem: medianas, caixas, hastes, pontos. Cada parte do boxplot guarda perto de 25% dos dados. Parte comprida significa dados **espalhados**, e não mais dados.

**O que ele esconde:** a forma (dois morros viram uma caixa), as lacunas e o tamanho do grupo. Por isso, escreva o $n$ no rótulo.

| Tamanho do grupo | Prefira |
|---|---|
| até 20 | só os pontos |
| 20 a 200 | boxplot com pontos |
| mais de 200 | boxplot ou violino |

São faixas de orientação, e não regra.

**Variação não é incerteza.** O desvio-padrão diz quanto os **pedidos** variam. O erro-padrão, $s/\sqrt n$, diz quanto sabemos da **média**. Mais dados reduzem o segundo e não mudam o primeiro. Barra de erro sem legenda não diz nada.

## Exemplo resolvido: o cliente do aplicativo compra menos?

O ticket médio do aplicativo é o menor dos três. Alguém propõe cupons para “elevar o ticket do app”.

| Canal | $n$ | Q1 | Mediana | Q3 | Média | Desvio-padrão | Erro-padrão |
|---|---:|---:|---:|---:|---:|---:|---:|
| Loja | 1.604 | 329 | 779 | 1.170 | 880 | 720 | 18 |
| Site | 881 | 355 | 774 | 1.166 | 880 | 693 | 23 |
| Aplicativo | 515 | 362 | 756 | 1.198 | 862 | 656 | 29 |

1. **Medianas:** 756 a 779. As caixas quase coincidem.
2. **Diferença das médias** entre loja e aplicativo: R$ 18. O erro-padrão da diferença é $\sqrt{18^2+29^2}\approx34$. A diferença cabe com folga no acaso.
3. **Variação:** o desvio-padrão passa de R$ 650 em todos os canais. Um pedido qualquer fica longe da média do seu canal.

**Frase para a diretoria:** “O valor dos pedidos é parecido nos três canais: metade fica entre cerca de R$ 330 e R$ 1.200. Os dados não mostram um problema de ticket no aplicativo.”

O cupom resolveria um problema que não existe. O problema do aplicativo é o atraso.

## Interpretação para gestão

Não premie nem puna por diferença pequena entre medianas com caixas sobrepostas. Para prometer algo a **um** cliente, olhe a variação. Para falar do canal como um todo, olhe a incerteza da média.

## Erros comuns

- Ler a caixa maior como “mais dados”.
- Esconder o tamanho do grupo ou os atípicos sem avisar.
- Usar boxplot onde há dois morros.
- Mostrar barra de erro sem dizer o que ela é.

## Limites da análise

- Aqui, cada boxplot mistura categorias baratas e caras. A comparação justa também olha dentro de cada categoria.
- Não achar diferença não prova que os canais sejam iguais. O intervalo diz o tamanho da diferença que ainda é possível.
- O boxplot exige um público que já viu um. Para os demais, use mediana e faixa central em texto.

## Continue

- Notebook: [lab26_boxplots](../laboratorios/unidade_04/lab26_boxplots.ipynb)
- Exercícios: [lista da Unidade IV](../atividades/lista_unidade_04.md), questões 15 e 16
- Leituras: Tukey (1977), Doane e Seward (2014) e Anderson et al. (2020), na [bibliografia da unidade](../referencias/bibliografia_unidade_04.md)
- Próxima: [aula 27](aula_27.md)
