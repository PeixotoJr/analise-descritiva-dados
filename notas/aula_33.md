# ADD-A33 – Filtros, segmentação e interatividade

**Pré-requisitos:** incerteza ([aula 15](aula_15.md)), padrão e ruído ([aula 27](aula_27.md)) e Data Studio ([aula 32](aula_32.md)). **Base:** `painel_pedidos.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Escolher poucos filtros, ligados a perguntas.
- Avaliar um recorte pelo tamanho da amostra.
- Avisar o usuário quando o grupo é pequeno.
- Reconhecer o efeito de olhar muitos recortes.

## Conceitos

**Cada filtro multiplica** os recortes possíveis e **divide** a amostra. Mantenha só os que respondem a uma pergunta, com um padrão útil.

**O filtro muda o denominador.** “Dos pedidos do aplicativo, quantos atrasaram?” obedece ao filtro de canal. “Dos atrasos da rede, quantos são do aplicativo?” precisa ignorá-lo, ou mostrará 100%.

**Incerteza de uma taxa.** O intervalo de Wilson vale também para poucos casos. Com $p$ observado em $n$ casos e $z=1{,}96$:

$$\frac{p+\frac{z^2}{2n}\pm z\sqrt{\frac{p(1-p)}{n}+\frac{z^2}{4n^2}}}{1+\frac{z^2}{n}}$$

**Regra do curso:** com menos de 30 casos, mostre a contagem no lugar da porcentagem. É convenção, e não lei.

**Muitas tentativas.** Quem olha muitos recortes acha um extremo, mesmo que nada de diferente exista. Anote quantos você olhou.

**Privacidade.** Filtros combinados podem identificar uma pessoa, mesmo sem nome.

## Exemplo resolvido: doze recortes grandes, e nenhum culpado

Desta vez, os grupos são grandes: canal com categoria, 12 recortes, todos com mais de 80 pedidos. O pior é **aplicativo com utilidades**.

1. **Taxa:** $39/160=24{,}4\%$. Intervalo de 95%: de 18,4% a 31,6%.
2. **Comparado à rede** (10,7%): bem acima. Manchete pronta: “Utilidades no aplicativo atrasam mais que o dobro da rede”.
3. **Comparado ao próprio canal** (21,4%): o intervalo contém a taxa do aplicativo. A categoria não acrescenta diferença clara. O que destoa é o **canal**.

O mesmo acontece com o segundo candidato, **site com móveis**: 17,6% (33 de 188), de 12,8% a 23,6%. A taxa do site, 13,8%, está dentro.

**Leitura:** o grupo pequeno não é o único risco. Comparar com a referência errada também fabrica culpado. A manchete honesta fala do aplicativo, e não de utilidades.

## Interpretação para gestão

Um recorte é uma pista, e não uma prova. Antes de agir, faça três perguntas: quantos casos são? Comparado a que grupo? Quantos recortes você olhou até achar este? Decisão cara pede recorte grande ou repetição em outro período.

## Erros comuns

- Mostrar taxa sem o número de casos.
- Deixar filtro ativo sem indicação na tela.
- Filtrar até achar o que se queria provar.
- Comparar a parte com o todo que a contém, sem dizer.

## Limites da análise

- O limite de 30 não basta para eventos raros: 200 pedidos com 2 atrasos também dizem pouco.
- O intervalo supõe uma escolha feita antes de ver os dados. Para o pior de muitos recortes, ele é otimista.
- Conter a taxa do canal não prova igualdade: a diferença pode existir e ser pequena.

## Continue

- Laboratório web: [Três cliques até o culpado](../web/modulos/filtros/index.html)
- Notebook: [lab33_filtros](../laboratorios/unidade_04/lab33_filtros.ipynb)
- Exercícios: [lista da Unidade IV](../atividades/lista_unidade_04.md), questão 28
- Leituras: documentação do Data Studio, Shneiderman (1996) e Anderson et al. (2020), na [bibliografia da unidade](../referencias/bibliografia_unidade_04.md)
- Próxima: [aula 34](aula_34.md)
