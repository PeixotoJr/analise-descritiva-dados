# ADD-A25 – Histogramas, densidades e formas da distribuição

**Pré-requisitos:** classes e histograma ([aula 8](aula_08.md)) e percentis ([aula 10](aula_10.md)). **Base:** `pedidos.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Avaliar o efeito da largura das classes.
- Comparar grupos com histogramas, densidades e acumuladas.
- Ler percentis na curva acumulada.
- Decidir quando usar escala logarítmica.

## Conceitos

**Largura da classe.** Larga demais esconde estrutura; estreita demais mostra ruído como se fosse estrutura. Teste três. O que aparece em todas merece ser contado.

**Dois morros** quase sempre são dois grupos misturados. Procure o grupo antes de calcular a média.

**Densidade** é o histograma alisado, com área total 1. Sobrepõe bem dois ou três grupos, mas a suavidade também é escolha.

**Curva acumulada** (ECDF) responde “quantos por cento até aqui?”. Na vertical, lê-se a porcentagem; na horizontal, o percentil. Não depende de classe.

**Escala logarítmica:** distâncias iguais são **razões** iguais. De 100 a 200 há o mesmo espaço que de 1.000 a 2.000. Serve para valores de várias ordens de grandeza. Não serve para zeros, negativos nem barras. Avise sempre no eixo.

## Exemplo resolvido: frete grátis para 30% dos pedidos de móveis

A diretora quer dar frete grátis a cerca de 30% dos pedidos de móveis. Qual é o valor mínimo?

1. **Traduzir:** 30% acima do limite são 70% abaixo. Procura-se o percentil 70.
2. **Ler na acumulada:** o percentil 70 é R$ 1.343. Um limite fácil de comunicar é **R$ 1.350**.
3. **Conferir:** 29,7% dos pedidos de móveis passam de R$ 1.350.
4. **E nas outras categorias?**

| Categoria | Acima de R$ 1.350 |
|---|---:|
| Informática | 42,1% |
| Móveis | 29,7% |
| Eletro | 12,6% |
| Utilidades | 0,0% |
| Rede | 17,8% |

**Leitura:** o mesmo limite é generoso em informática e inútil em utilidades. Se a regra for uma só para a loja toda, quem decide precisa saber disso.

## Interpretação para gestão

Metas e limites pedem percentil, e não média. “Prazo médio de 6 dias” promete pouco. “Entregamos 90% em até 9 dias” é um compromisso que se pode cobrar. Para público geral, prefira o histograma: densidade e violino exigem explicação.

## Erros comuns

- Aceitar o número de classes do programa sem testar outro.
- Comparar contagens de grupos de tamanhos diferentes.
- Usar escala logarítmica sem aviso no eixo.
- Resumir por uma média o que tem dois morros.

## Limites da análise

- A curva descreve o passado. Com o frete grátis, parte dos clientes aumentaria o pedido até o limite, e a distribuição mudaria.
- O exemplo não considera o custo do frete, que em móveis pode ser alto.
- Densidade e violino enganam com poucas observações.

## Continue

- Notebook: [lab25_distribuicoes](../laboratorios/unidade_04/lab25_distribuicoes.ipynb)
- Exercícios: [lista da Unidade IV](../atividades/lista_unidade_04.md), questões 13 e 14
- Leituras: Doane e Seward (2014), Tukey (1977) e Munzner (2014), na [bibliografia da unidade](../referencias/bibliografia_unidade_04.md)
- Próxima: [aula 26](aula_26.md)
