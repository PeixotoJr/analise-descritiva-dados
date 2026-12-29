# ADD-A07 – População, amostra e frequências

**Pré-requisitos:** taxa ([aula 1](aula_01.md)) e mecanismos de ausência ([aula 5](aula_05.md)). **Base:** `clientes.csv` e `pedidos.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Distinguir população e amostra, parâmetro e estatística.
- Separar erro amostral de viés.
- Escolher um plano de amostragem.
- Construir e ler uma distribuição de frequências.

## Conceitos

**População** é o conjunto sobre o qual se quer concluir. Quem a define é a decisão, e não o arquivo recebido. **Amostra** é a parte observada. O **parâmetro** é o valor da população, fixo e em geral desconhecido. A **estatística** é o valor da amostra, e muda a cada sorteio.

**Dois erros muito diferentes:**

| | Erro amostral | Viés |
|---|---|---|
| Origem | acaso do sorteio | forma de selecionar ou medir |
| Direção | para qualquer lado | sempre para o mesmo lado |
| Mais respostas | reduzem | não resolvem |

A oscilação típica da média, com sorteio simples, é aproximadamente

$$\frac{s}{\sqrt n}$$

Para a renda dos clientes, $s$ é R$ 2.565. Com 100 clientes, a média oscila cerca de R$ 257; com 400, R$ 128. Quadruplicar a amostra corta a oscilação só pela metade.

**Vieses comuns:** não resposta (só os extremos respondem), conveniência (quem estava na loja), cobertura (quem não usa o aplicativo fica fora), sobrevivência (só os clientes que ficaram) e a própria redação da pergunta.

**Planos com sorteio** permitem medir o erro: simples, sistemático, estratificado e por conglomerados. Na amostra de conveniência, não há como.

**Distribuição de frequências** mostra quantos casos caem em cada valor ou faixa:

| Frequência | Símbolo | Responde |
|---|---|---|
| Absoluta | $f$ | quantos? |
| Relativa | $f/n$ | que parte? Permite comparar grupos |
| Acumulada | $F$ | quantos até este valor? |

Cada classe inclui o limite inferior e exclui o superior. A acumulada só faz sentido quando há ordem.

## Exemplo resolvido: a pesquisa que exagera

A rede convida os 1.200 clientes para dar uma nota de 1 a 5. Quem ama ou odeia responde mais. As chances de resposta abaixo são hipotéticas.

| Nota | Clientes | Chance de responder | Respostas esperadas |
|---:|---:|---:|---:|
| 1 | 18 | 60% | 10,8 |
| 2 | 126 | 40% | 50,4 |
| 3 | 351 | 8% | 28,1 |
| 4 | 441 | 12% | 52,9 |
| 5 | 264 | 45% | 118,8 |
| Total | 1.200 | | 261,0 |

1. **Taxa de resposta:** $261/1.200=21{,}8\%$.
2. **Nota 5 entre quem responde:** $118{,}8/261=45{,}5\%$. Entre todos, 22,0%.
3. **Notas 1 e 2 entre quem responde:** 23,4%. Entre todos, 12,0%.
4. **Média de quem responde:** 3,84. Média verdadeira: 3,67.

**E com dez vezes mais convites?** As respostas esperadas também seriam dez vezes maiores, e as proporções, as mesmas. A média continuaria em 3,84. O viés é de cerca de 0,2 ponto, com 261 ou com 2.610 respostas.

**Conclusão:** a média quase disfarça o problema, porque os dois extremos estão inflados. A distribuição denuncia: os satisfeitos moderados sumiram. O remédio é ir atrás de quem não respondeu, e não mandar mais convites.

## Interpretação para gestão

Antes de ler o resultado de uma pesquisa, pergunte: vale para quem? Quantos foram convidados e quantos responderam? Quem ficou de fora pensa igual? Dez mil respostas enviesadas são uma resposta errada, dita com muita confiança.

## Erros comuns

- Generalizar de quem respondeu para todos.
- Achar que amostra grande corrige viés.
- Mostrar porcentagem sem dizer sobre quantos: 50% de 4 clientes são 2.
- Criar classes que se sobrepõem ou esconder a faixa vazia.

## Limites da análise

- As chances de resposta foram inventadas para a aula. Em uma pesquisa real, elas são desconhecidas, e o viés não aparece em nenhuma conta.
- A fórmula $s/\sqrt n$ supõe sorteio e uma população bem maior que a amostra.
- Ter “todos os dados” costuma querer dizer todos os que o sistema registrou. Quem desistiu da compra não está lá.

## Continue

- Laboratório web: [Mais respostas resolvem?](../web/modulos/amostragem/index.html)
- Notebook: [lab07_amostragem](../laboratorios/unidade_02/lab07_amostragem.ipynb)
- Exercícios: [lista da Unidade II](../atividades/lista_unidade_02.md), questões 1 a 4
- Leituras: Anderson et al. (2020) e Martins e Donaire (2012), na [bibliografia da unidade](../referencias/bibliografia_unidade_02.md)
- Próxima: [aula 8](aula_08.md)
