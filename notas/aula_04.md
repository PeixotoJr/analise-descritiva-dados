# ADD-A04 – Probabilidade II: Bayes, valor esperado e distribuições

**Pré-requisitos:** probabilidade condicional ([aula 3](aula_03.md)). **Dados:** hipotéticos, criados para a aula.

## Objetivos

- Atualizar uma probabilidade com informação nova.
- Comparar decisões pelo valor esperado.
- Reconhecer problemas binomiais e normais.
- Explicar o que é uma simulação de Monte Carlo.

## Conceitos

**Teorema de Bayes.** Conhecemos a chance de o alerta disparar quando há fraude, $P(E\mid F)$. A decisão pede o contrário: a chance de ser fraude quando o alerta dispara, $P(F\mid E)$.

$$P(F\mid E)=\frac{P(F)\,P(E\mid F)}{P(F)\,P(E\mid F)+P(\bar F)\,P(E\mid\bar F)}$$

São três entradas: a **taxa-base** $P(F)$, a **sensibilidade** $P(E\mid F)$ e o **falso alarme** $P(E\mid\bar F)$. O caminho mais seguro é contar 1.000 casos em vez de usar porcentagens.

**Valor esperado** é a média de longo prazo, com peso na probabilidade:

$$E(X)=\sum_i x_i\,P(X=x_i)$$

Serve para decisões repetidas, com perdas suportáveis. Não prevê o próximo caso e ignora o risco.

**Binomial** conta quantos “sins” aparecem em $n$ tentativas, com a mesma chance $p$ e sem que uma influencie a outra:

$$P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}\qquad E(X)=np$$

**Normal** descreve bem a soma de muitas causas pequenas. O escore $z=(x-\mu)/\sigma$ diz a quantos desvios-padrão um valor está da média. Renda, valor de pedido e tempo de espera costumam ter cauda longa: olhe o histograma antes de supor normalidade.

**Monte Carlo** é sortear, repetir e contar, quando a conta exata é difícil. Para uma proporção, o erro típico é $\sqrt{p(1-p)/n}$: para cortá-lo pela metade, é preciso quadruplicar as repetições.

## Exemplo resolvido: onde ligar o alerta de fraude?

Um sistema acusa 90% das fraudes e, por engano, 5% dos pedidos honestos.

**Em todos os pedidos,** com 2% de fraudes. De 1.000:

- 20 são fraude; o sistema acusa 18.
- 980 são honestos; o sistema acusa 49.
- São 67 alertas, e 18 estão certos: $18/67=26{,}9\%$.

**Só nos pedidos de risco,** como valor alto e endereço novo, em que 10% são fraude. De 1.000:

- 100 são fraude; o sistema acusa 90.
- 900 são honestos; o sistema acusa 45.
- São 135 alertas, e 90 estão certos: $90/135=66{,}7\%$.

O sistema é o mesmo. O que mudou foi a taxa-base.

**O que fazer com o alerta nos pedidos de risco?** O pedido honesto rende R$ 200, a fraude custa R$ 800 e verificar custa R$ 15. Supomos que a verificação sempre acerta.

| Decisão | Conta | Valor esperado |
|---|---|---:|
| Aprovar direto | $0{,}333\times200-0{,}667\times800$ | −R$ 466,67 |
| Cancelar direto | nada entra, nada sai | R$ 0,00 |
| Verificar | $0{,}333\times200-15$ | R$ 51,67 |

**Conclusão:** mesmo com dois terços dos alertas certos, vale verificar, porque um terço dos acusados é honesto e a verificação é barata.

## Interpretação para gestão

Alerta não é sentença. Antes de comprar um sistema que “acerta 90%”, pergunte: 90% de quê? Qual é a taxa-base aqui? Quem paga quando ele erra? Se o cliente honesto é barrado, o custo não aparece na planilha do fornecedor.

## Erros comuns

- Ignorar a taxa-base: “acerta 90%, então é 90% fraude”.
- Ler o valor esperado como previsão do próximo caso.
- Usar a binomial quando um caso puxa o outro, como atrasos em dia de chuva.
- Apresentar uma simulação sem dizer as hipóteses.

## Limites da análise

- O resultado é tão bom quanto a taxa-base, que muitas vezes é um palpite. Refaça a conta com valores vizinhos.
- Verificação perfeita não existe. Se ela falhar muito, o valor esperado cai.
- O exemplo não inclui o cliente ofendido nem a fila do atendimento.

## Continue

- Laboratório web: [O alerta disparou. É fraude?](../web/modulos/bayes/index.html)
- Notebook: [lab04_monte_carlo](../laboratorios/unidade_01/lab04_monte_carlo.ipynb)
- Exercícios: [lista da Unidade I](../atividades/lista_unidade_01.md), questões 15 a 19
- Leituras: Oliveira (2017) e Anderson et al. (2020), na [bibliografia da unidade](../referencias/bibliografia_unidade_01.md)
- Próxima: [aula 5](aula_05.md)
