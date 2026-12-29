# ADD-A14 – Regressão linear simples e mínimos quadrados

**Pré-requisitos:** correlação ([aula 13](aula_13.md)). **Base:** `lojas_mensal.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Escrever o modelo de regressão simples e nomear suas partes.
- Explicar o critério de mínimos quadrados.
- Calcular intercepto e inclinação à mão.
- Interpretar os coeficientes com unidade.
- Reconhecer quando a previsão é extrapolação.

## Conceitos

A regressão descreve a **resposta** $y$ como uma parte que depende de $x$ mais tudo o que ficou de fora:

$$y=\beta_0+\beta_1x+\varepsilon\qquad \hat y=b_0+b_1x\qquad e=y-\hat y$$

As letras gregas são da população. $b_0$ e $b_1$ são as estimativas da amostra. O **resíduo** $e$ é a distância vertical entre o ponto e a reta.

**Mínimos quadrados** (*least squares*) escolhe a reta com a menor soma de resíduos ao quadrado:

$$b_1=\frac{S_{xy}}{S_{xx}}\qquad b_0=\bar y-b_1\bar x$$

O quadrado impede que erros para cima e para baixo se anulem, e a conta tem solução única. O preço é que um ponto extremo puxa a reta com força.

**Inclinação não é força.** $b_1$ tem unidade e diz quanto; $r$ não tem unidade e diz quão perto da reta. Em centavos, a inclinação seria cem vezes maior, com o mesmo $r$.

**Regressão à média:** um resultado extremo costuma ter um pouco de sorte. Na medida seguinte, tende a voltar para perto do normal, com ou sem bronca.

## Exemplo resolvido: quanto vende uma loja do seu tamanho?

Receita de junho de 2025 ($y$, em R$ mil) e área ($x$, em m²) das 12 lojas. As somas já estão calculadas:

| Medida | Valor |
|---|---:|
| $\bar x$ | 1.047,08 |
| $\bar y$ | 426,54 |
| $S_{xy}$ | 465.318 |
| $S_{xx}$ | 2.048.211 |

1. **Inclinação:** $b_1=465.318/2.048.211=0{,}2272$.
2. **Intercepto:** $b_0=426{,}54-0{,}2272\times1.047{,}08=188{,}7$, com a inclinação sem arredondar.
3. **Reta:** receita prevista $=188{,}7+0{,}2272\times$ área.
4. **Leitura da inclinação:** entre as 12 lojas, em junho, cada 100 m² a mais está associado, em média, a R$ 22,7 mil a mais de receita no mês.
5. **Previsão para 1.100 m²:** R$ 438,6 mil. A área está na faixa observada, de 497 a 1.771 m².
6. **Resíduos que chamam atenção:**

| Loja | Área (m²) | Observado | Previsto | Resíduo |
|---|---:|---:|---:|---:|
| L01 | 1.771 | 510,1 | 591,0 | −80,9 |
| L03 | 1.693 | 647,0 | 573,3 | +73,7 |
| L12 | 665 | 394,4 | 339,7 | +54,7 |

**Conclusão:** L01, a maior loja, vendeu R$ 81 mil abaixo do esperado para o seu tamanho. Isso é uma pergunta, e não uma sentença: a reta só conhece a área. Guarde o caso para a [aula 16](aula_16.md).

**E uma loja de 3.000 m²?** A reta daria R$ 870 mil. Nenhum dado sustenta esse número: a maior loja tem 1.771 m². Fora da faixa, a reta é palpite.

## Interpretação para gestão

O resíduo é informação gerencial: compara cada loja com o que se espera dela, e não com a média geral. Toda previsão precisa vir com o erro típico, assunto da próxima aula. E escreva “está associado a”, nunca “gera”.

## Erros comuns

- Interpretar o intercepto quando $x=0$ não ocorre. Não existe loja de 0 m².
- Esquecer a unidade da inclinação.
- Prever fora da faixa observada.
- Inverter a equação para achar $x$ a partir de $y$: é outra regressão.

## Limites da análise

- São 12 lojas em um único mês. Outro mês daria outra reta.
- A reta supõe que cada metro a mais vale o mesmo em loja pequena e em loja grande.
- Receita não é lucro: faltam aluguel e margem.

## Continue

- Laboratório web: [Você consegue vencer os mínimos quadrados?](../web/modulos/minimos-quadrados/index.html)
- Notebook: [lab14_mqo](../laboratorios/unidade_03/lab14_mqo.ipynb)
- Exercícios: [lista da Unidade III](../atividades/lista_unidade_03.md), questões 5 a 8
- Leituras: Levine, Stephan e Szabat (2016) e Doane e Seward (2014), na [bibliografia da unidade](../referencias/bibliografia_unidade_03.md)
- Próxima: [aula 15](aula_15.md)
