# ADD-A12 – Assimetria, curtose e parecer descritivo

**Pré-requisitos:** média e mediana ([aula 9](aula_09.md)), percentis ([aula 10](aula_10.md)) e desvio-padrão ([aula 11](aula_11.md)). **Base:** `clientes.csv`, `pedidos.csv` e `lojas_mensal.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Interpretar assimetria e curtose sem decorar rótulos.
- Ligar a forma da distribuição a uma decisão.
- Reconhecer os limites de qualquer resumo numérico.
- Redigir um parecer descritivo.

## Conceitos

Dois conjuntos podem ter a mesma média, o mesmo desvio-padrão e formas opostas. O quarteto de Anscombe (1973) mostra isso com quatro bases “iguais” no resumo e muito diferentes no gráfico.

**Assimetria** diz para que lado vai a cauda. Positiva: à direita. Negativa: à esquerda. Dinheiro, tempo e contagem costumam ter cauda à direita, porque têm piso e não têm teto.

$$g_1=\frac{m_3}{m_2^{3/2}}\qquad m_k=\frac1n\sum(x_i-\bar x)^k\qquad A_P=\frac{3(\bar x-\text{mediana})}{s}$$

O cubo mantém o sinal do desvio. $A_P$ é a versão rápida, de Pearson. As duas têm escalas diferentes: não as compare entre si.

**Curtose** mede o peso das **caudas**, e não a altura do pico. O excesso de curtose da normal é zero. Positivo quer dizer mais extremos do que na normal.

| Variável | Assimetria | Excesso de curtose | Leitura |
|---|---:|---:|---|
| Idade dos clientes | 0,18 | −0,26 | quase simétrica |
| Prazo à distância | 0,44 | 0,01 | cauda leve à direita |
| Renda dos clientes | 1,96 | 6,93 | cauda longa à direita |
| Valor do pedido | 2,14 | 9,15 | cauda longa e muitos extremos |

## Exemplo resolvido 1: assimetria à mão

Tempo de atendimento de cinco clientes, em minutos: 4, 6, 6, 7, 17.

| $x$ | $d=x-8$ | $d^2$ | $d^3$ |
|---:|---:|---:|---:|
| 4 | −4 | 16 | −64 |
| 6 | −2 | 4 | −8 |
| 6 | −2 | 4 | −8 |
| 7 | −1 | 1 | −1 |
| 17 | 9 | 81 | 729 |
| 40 | 0 | 106 | 648 |

$m_2=106/5=21{,}2$ e $m_3=648/5=129{,}6$. Então $g_1=129{,}6/21{,}2^{1{,}5}=1{,}33$: cauda à direita.

Um único valor decidiu o sinal: o 17 contribui com 729, e os outros quatro, com −81. Com poucos dados, a assimetria retrata o extremo, e não a forma. O pandas corrige para amostra pequena e daria 1,98.

## Exemplo resolvido 2: do número ao parecer

**Pedido da diretoria:** como está o prazo de entrega à distância?

> **Metade dos pedidos à distância chega em até 6 dias, mas mais de um em cada dez leva 9 dias ou mais.** Analisamos os 1.396 pedidos do site e do aplicativo em 2025. A metade central levou de 4 a 7 dias. A distribuição tem um só pico e cauda leve à direita: os atrasos longos existem, mas são poucos, e 82 pedidos passaram de 9 dias. Prometer a média, de 5,9 dias, falharia com 37,1% dos clientes. **Limites:** a base não traz o prazo prometido nem o bairro de entrega, e por isso não explica as demoras.

O parecer tem cinco partes: a resposta em uma frase, os dados usados, a evidência, a exceção e os limites. “Assimetria de 0,44” virou “os atrasos longos existem, mas são poucos”.

## Interpretação para gestão

| O que você vê | O que pode ser | O que fazer |
|---|---|---|
| Simétrica, um pico | processo estável | média e desvio-padrão |
| Cauda à direita | dinheiro, tempo, contagem | mediana e percentis |
| Dois picos | dois processos misturados | separar os grupos |
| Caudas pesadas | eventos raros e grandes | reservar folga |
| Corte abrupto | limite de sistema ou meta | perguntar a quem registra |

A forma levanta a hipótese. A conversa com a operação confirma.

## Erros comuns

- Resumir sem olhar o gráfico.
- Chamar de assimétrica à direita a que tem o **pico** à direita.
- Dizer que curtose alta é “mais pontuda”.
- Despejar todas as medidas no parecer e deixar a resposta para o fim.

## Limites da análise

- Com poucas observações, assimetria e curtose oscilam muito. Não conclua por elas.
- Nenhuma medida substitui o histograma.
- “Não dá para saber com estes dados” é uma conclusão legítima. Diga o que falta.

## Continue

- Laboratório web: [Mesma média, mesmo desvio, outra história](../web/modulos/forma/index.html)
- Notebook: [lab12_forma](../laboratorios/unidade_02/lab12_forma.ipynb)
- Exercícios: [lista da Unidade II](../atividades/lista_unidade_02.md), questões 23 a 26
- Convenções: [curtose](../docs/convencoes-de-calculo.md)
- Leituras: Belfiore (2015), Anscombe (1973) e Westfall (2014), na [bibliografia da unidade](../referencias/bibliografia_unidade_02.md)
- Próxima: [aula 13](aula_13.md)
