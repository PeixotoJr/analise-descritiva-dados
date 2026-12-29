# ADD-A19 – Regressão logística: sigmoide e chances

**Pré-requisitos:** regressão múltipla ([aula 16](aula_16.md)) e probabilidade ([aula 3](aula_03.md)). **Base:** `clientes.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Explicar por que a reta falha com resposta sim ou não.
- Converter probabilidade, chance e log-chance.
- Interpretar razões de chances.
- Calcular à mão a probabilidade prevista de um cliente.

## Conceitos

Quando a resposta é sim ou não, queremos uma probabilidade. A reta não respeita os limites: pode prever −14% ou 120%.

**Três formas de dizer a mesma coisa:**

| Probabilidade $p$ | Chance (*odds*) $p/(1-p)$ | Log-chance |
|---:|---:|---:|
| 0,10 | 0,11 | −2,20 |
| 0,50 | 1,00 | 0,00 |
| 0,80 | 4,00 | +1,39 |

Só a log-chance vai a qualquer valor. A regressão logística ajusta a reta a ela e volta para a probabilidade com a **sigmoide**, a curva em S:

$$z=b_0+b_1x_1+\dots\qquad p=\frac{1}{1+e^{-z}}$$

**Razão de chances** (*odds ratio*) é $e^{b}$. Somar 1 a $x$ **multiplica a chance** por esse fator. O valor sem efeito é 1, e não zero: um intervalo que contém 1 é inconclusivo.

**Modelo de cancelamento,** com os 1.200 clientes:

| Variável | Coeficiente | Razão de chances | IC de 95% |
|---|---:|---:|---:|
| Satisfação (1 a 5) | −0,431 | 0,65 | 0,56 a 0,76 |
| Reclamações | 0,376 | 1,46 | 1,22 a 1,74 |
| Meses de casa | −0,018 | 0,98 | 0,97 a 0,99 |
| Prefere o aplicativo | 0,172 | 1,19 | 0,83 a 1,70 |

O intercepto é 0,359.

## Exemplo resolvido: quanto pesa a reclamação?

Três clientes iguais em tudo: nota 3, 24 meses de casa, não preferem o aplicativo. O que muda é o número de reclamações.

1. **Parte comum:** $0{,}359-0{,}431\times3-0{,}0184\times24=-1{,}377$, com os coeficientes sem arredondar.
2. **Some 0,376 por reclamação** e converta:

| Reclamações | $z$ | Chance | Probabilidade |
|---:|---:|---:|---:|
| 0 | −1,38 | 0,25 | 20,2% |
| 1 | −1,00 | 0,37 | 26,9% |
| 3 | −0,25 | 0,78 | 43,8% |

3. **Razão de chances de uma reclamação:** $0{,}37/0{,}25$ dá cerca de 1,46.
4. **Em probabilidade,** a primeira reclamação leva de 20,2% a 26,9%: um terço a mais, e não 46%.
5. **Três reclamações** multiplicam a chance por $1{,}46^3=3{,}1$. A probabilidade pouco mais que dobra.

**Conclusão para o gerente:** “entre clientes com esse perfil, a probabilidade prevista de cancelar é de 20% sem reclamação e de 44% com três”. Quase ninguém entende razão de chances de ouvido; todos entendem essa frase.

## Interpretação para gestão

Comunique em probabilidade, com um perfil concreto. A previsão descreve um **grupo** de clientes parecidos, e não o destino de uma pessoa. E o modelo não promete que resolver a reclamação segura o cliente: isso é causa, e pede teste.

## Erros comuns

- Ler o coeficiente como mudança na probabilidade.
- Dizer que razão de chances 2 “dobra a probabilidade”.
- Procurar o zero, em vez do 1, no intervalo da razão de chances.
- Usar como explicativa algo que só se sabe depois do cancelamento.

## Limites da análise

- O efeito em probabilidade depende do ponto de partida: é maior perto de 50% e quase nulo nas pontas.
- Multicolinearidade, variável omitida e extrapolação continuam valendo aqui.
- Um modelo bom demais costuma ter uma coluna que vazou o futuro.

## Continue

- Laboratório web: [Dobrar a chance é dobrar a probabilidade?](../web/modulos/logistica/index.html)
- Notebook: [lab19_logistica](../laboratorios/unidade_03/lab19_logistica.ipynb)
- Exercícios: [lista da Unidade III](../atividades/lista_unidade_03.md), questões 24 a 27
- Leituras: Belfiore (2015) e Levine, Stephan e Szabat (2016), na [bibliografia da unidade](../referencias/bibliografia_unidade_03.md)
- Próxima: [aula 20](aula_20.md)
