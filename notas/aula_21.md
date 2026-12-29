# ADD-A21 – Fundamentos da visualização e percepção

**Pré-requisitos:** tabelas e gráficos da distribuição ([aula 8](aula_08.md)). **Base:** `lojas_mensal.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Explicar quando um gráfico vence uma tabela, e o contrário.
- Separar marcas e canais visuais.
- Ordenar os canais pela precisão com que os lemos.
- Usar atributos pré-atentivos e agrupamento para guiar o olhar.

## Conceitos

**Explorar ou explicar.** O gráfico de exploração é para você: rápido e em quantidade. O de explicação é para outra pessoa: um só, escolhido e cuidado.

**Tabela ou gráfico?** Tabela, se o leitor precisa do valor exato ou se há poucos números. Gráfico, se importa a forma, a tendência ou a exceção.

**Marca** é o que se desenha: ponto, linha, barra. **Canal** é como a marca varia. Para quantidades, os canais têm precisão diferente. A ordem costuma ser:

1. posição em uma escala comum;
2. comprimento;
3. ângulo;
4. área;
5. claridade da cor.

Tom de cor não entra na lista: vermelho não é “mais” que azul. Tom serve para categorias.

**Atributos pré-atentivos** são percebidos antes da atenção consciente: cor, tamanho, orientação. O efeito depende da raridade. Se tudo é vermelho, nada é.

**Gestalt.** O olho agrupa o que está perto, o que é parecido, o que está cercado e o que está ligado. Por isso o rótulo ao lado da linha vence a legenda distante.

## Exemplo resolvido: dois círculos para duas lojas

L01 vende em média R$ 606 mil por mês, e L02, R$ 338 mil. Um cartaz mostra um círculo para cada loja.

1. **Quantas vezes L01 é maior?** $606{,}4/337{,}8=1{,}80$ vez.
2. **O erro comum** é multiplicar o **raio** por 1,80. A área cresce com o quadrado: $1{,}80^2=3{,}22$. O leitor vê mais que o triplo onde há menos que o dobro.
3. **O certo** é multiplicar o raio pela raiz: $\sqrt{1{,}80}=1{,}34$.

**E por que não usar barras?** Porque com barras a conta some: 1,80 vez a altura parece 1,80 vez. Mesmo com a área certa, tendemos a subestimar a diferença entre círculos.

## Interpretação para gestão

Antes de aprovar um gráfico, faça o **teste dos três segundos**: mostre a alguém, esconda e pergunte o que a pessoa viu. Se a resposta não for a mensagem, o problema está no desenho. Peça **um** destaque por gráfico, e o resto em cinza.

## Erros comuns

- Pôr o dado principal na cor ou na área.
- Dar uma cor a cada barra quando o eixo já diz o nome.
- Ligar com linha categorias que não têm ordem.
- Levar à reunião os gráficos de exploração.

## Limites da análise

- A ordem dos canais vem de médias de experimentos. Ela varia com a pessoa, o tamanho e a tarefa.
- Canal menos preciso ainda serve: o mapa de calor usa claridade para mostrar centenas de valores de uma vez.
- Com mais de três ou quatro variáveis em um gráfico, o leitor desiste. Faça dois.

## Continue

- Laboratório web: [Seu olho mede bem?](../web/modulos/percepcao/index.html)
- Notebook: [lab21_percepcao](../laboratorios/unidade_04/lab21_percepcao.ipynb)
- Exercícios: [lista da Unidade IV](../atividades/lista_unidade_04.md), questões 1 a 3
- Leituras: Munzner (2014) e Cleveland e McGill (1984), na [bibliografia da unidade](../referencias/bibliografia_unidade_04.md)
- Próxima: [aula 22](aula_22.md)
