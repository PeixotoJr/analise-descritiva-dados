# ADD-A11 – Variância, desvio-padrão e coeficiente de variação

**Pré-requisitos:** média ([aula 9](aula_09.md)) e intervalo interquartil ([aula 10](aula_10.md)). **Base:** `lojas_mensal.csv` e `clientes.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Calcular variância e desvio-padrão em seis passos.
- Explicar por que se eleva ao quadrado e por que se divide por $n-1$.
- Comparar dispersões com o coeficiente de variação.
- Traduzir dispersão em risco para o negócio.

## Conceitos

O **desvio** é a distância de um valor até a média, com sinal. Somar desvios não serve: a soma é sempre zero. Elevar ao quadrado resolve, e a raiz, no fim, devolve a unidade original.

$$s^2=\frac{\sum(x_i-\bar x)^2}{n-1}\qquad s=\sqrt{s^2}\qquad CV=\frac{s}{\bar x}$$

O **desvio-padrão** (*standard deviation*) é, aproximadamente, a distância típica até a média. A **variância** é etapa de cálculo: sua unidade é ao quadrado, e ninguém entende “reais ao quadrado”.

**Por que $n-1$?** A amostra mede os desvios a partir da própria média, que está sempre no meio dela. Eles saem pequenos demais. Dividir por $n-1$ corrige isso, em média. Com $n$ grande, tanto faz.

**Coeficiente de variação** divide o desvio-padrão pela média. Não tem unidade, e por isso compara reais com dias ou loja grande com loja pequena. Exige escala de razão e média longe de zero.

**Quantos ficam perto da média?** Na forma normal, 68% a até 1 desvio-padrão, 95% a até 2 e 99,7% a até 3. Para qualquer forma, a desigualdade de Chebyshev garante ao menos $1-1/k^2$ dos dados a até $k$ desvios-padrão: 75% para $k=2$.

## Exemplo resolvido 1: seis passos

Entregas de um motoboy em cinco dias: 22, 25, 19, 28, 26.

| $x$ | $x-\bar x$ | $(x-\bar x)^2$ |
|---:|---:|---:|
| 22 | −2 | 4 |
| 25 | +1 | 1 |
| 19 | −5 | 25 |
| 28 | +4 | 16 |
| 26 | +2 | 4 |
| 120 | 0 | 50 |

1. **Média:** $120/5=24$.
2. **Desvios:** somam zero. Confira sempre.
3. **Quadrados** e 4. **soma:** 50.
5. **Variância:** $50/4=12{,}5$.
6. **Raiz:** $s=3{,}5$ entregas. $CV=14{,}7\%$.

**Leitura:** em um dia comum, ele faz umas 24 entregas, 3 ou 4 para mais ou para menos.

## Exemplo resolvido 2: qual loja tem consumo de energia mais instável?

Consumo mensal, em kWh, durante 24 meses:

| Loja | Área (m²) | Média | $s$ | $CV$ |
|---|---:|---:|---:|---:|
| L01, a maior | 1.771 | 23.878 | 1.124 | 4,7% |
| L09 | 604 | 11.130 | 1.060 | 9,5% |
| L02, a menor | 497 | 9.705 | 877 | 9,0% |

- **Pelo desvio-padrão,** L01 parece a mais instável.
- **Pelo CV,** ela é a mais estável das três. L09 oscila o dobro em relação ao próprio tamanho.
- **Para a conta da rede,** o que pesa são os kWh: use $s$. **Para comparar lojas,** use o CV.

**Conclusão:** a investigação começa por L09. Ela tem porte próximo ao de L02 e varia mais, tanto em kWh quanto em proporção.

## Interpretação para gestão

Dispersão é risco, e risco tem custo: capital de giro, estoque parado, equipe ociosa ou fila. Separe a variação previsível da imprevisível. A primeira, como a do Natal, se resolve com planejamento. A segunda pede folga. Ao pedir a média, peça junto quanto costuma variar.

## Erros comuns

- Comparar desvios-padrão de grupos com médias muito diferentes.
- Apresentar variância ao público.
- Aplicar 68–95–99,7 sem olhar a forma.
- Calcular CV de temperatura em °C, lucro ou nota.
- Trocar as funções: o NumPy divide por $n$ por padrão; o pandas, por $n-1$.

## Limites da análise

- Um único extremo infla o desvio-padrão muito mais que o $IQR$. Se os dois discordam, procure o extremo.
- Na renda dos clientes, $\bar x-2s$ dá valor negativo: impossível. Em dados assimétricos, prefira percentis.
- Não existe corte universal para um “CV bom”. Compare com processos parecidos.

## Continue

- Laboratório web: [O desvio-padrão, quadrado por quadrado](../web/modulos/dispersao/index.html)
- Notebook: [lab11_dispersao](../laboratorios/unidade_02/lab11_dispersao.ipynb)
- Exercícios: [lista da Unidade II](../atividades/lista_unidade_02.md), questões 18 a 22
- Convenções: [n ou n − 1](../docs/convencoes-de-calculo.md)
- Leituras: Levine, Stephan e Szabat (2016) e Martins e Donaire (2012), na [bibliografia da unidade](../referencias/bibliografia_unidade_02.md)
- Próxima: [aula 12](aula_12.md)
