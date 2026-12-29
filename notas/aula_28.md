# ADD-A28 – Cor, acessibilidade e gráficos enganosos

**Pré-requisitos:** design ([aula 22](aula_22.md)) e barras e linhas ([aula 24](aula_24.md)). **Base:** `lojas_mensal.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Escolher a paleta pela função da cor.
- Verificar contraste e leitura por pessoas daltônicas.
- Reconhecer os truques mais comuns.
- Redigir um laudo de integridade gráfica.

## Conceitos

**Cor tem função:** separar categorias, mostrar quantidade ou destacar. Se o eixo já identifica, não precisa de cor. A mesma categoria tem a mesma cor em todo o relatório.

**Daltonismo.** A dificuldade mais comum é separar vermelho e verde. Em levantamentos com europeus brancos, ela aparece em cerca de 8% dos homens e 0,4% das mulheres; em homens de origem chinesa e japonesa, em 4% a 6,5% (Birch, 2012). Não achamos aqui um número confiável para o Brasil. A regra não depende dele: nunca use a cor como única pista.

**Contraste.** $L$ é a luminância relativa, de 0 a 1:

$$C=\frac{L_{\text{claro}}+0{,}05}{L_{\text{escuro}}+0{,}05}$$

A WCAG 2.1, nível AA, pede 4,5 para texto normal e 3 para texto grande e elementos gráficos.

**Cinco truques** que enganam com números verdadeiros: eixo cortado; recorte seletivo do período; dois eixos verticais; 3D ou área; acumulado no lugar do mensal. O mais grave não é visual: é sugerir **causa** no título.

## Exemplo resolvido: vermelho sobre azul-marinho

A equipe quer destacar uma palavra em vermelho (#D70000) sobre um cartão azul-marinho (#132190). As duas cores são da identidade visual do curso.

1. **Luminâncias:** vermelho 0,1445; azul-marinho 0,0324.
2. **Contraste:** $(0{,}1445+0{,}05)/(0{,}0324+0{,}05)=2{,}36$.
3. **Veredito:** abaixo de 3. Não serve nem para texto grande.

| Par | Contraste | Texto normal | Gráfico |
|---|---:|---|---|
| Vermelho sobre azul-marinho | 2,36 | não | não |
| Vermelho sobre branco | 5,40 | sim | sim |
| Branco sobre azul-marinho | 12,74 | sim | sim |
| Azul-claro sobre azul-marinho | 6,21 | sim | sim |

**Leitura:** duas cores boas podem formar um par ruim. O que se avalia é o par. Para destacar sobre o azul-marinho, use branco em negrito ou azul-claro.

**E lado a lado?** Vermelho e verde da mesma paleta parecem muito diferentes para a maioria. Na simulação de deuteranopia do laboratório web, a distância entre as cores cai a menos da metade.

## Interpretação para gestão

Antes de publicar, imprima em cinza e leia do fundo da sala. Peça sempre o período anterior equivalente, a taxa no lugar da contagem e o mensal no lugar do acumulado. Na dúvida, faça a pergunta final: se o leitor visse os dados completos, ele se sentiria enganado?

## Erros comuns

- Usar a cor como única pista.
- Escrever em cinza-claro o que precisa ser lido.
- Acusar de má-fé: a maioria dos gráficos ruins é descuido.
- Corrigir o eixo e manter o título exagerado.

## Limites da análise

- A simulação de daltonismo é aproximada e não substitui a opinião de quem tem a condição.
- Passar no contraste não garante leitura: tamanho da letra e projetor também contam.
- O laudo julga o gráfico, e não a intenção de quem o fez.

## Continue

- Laboratório web: [Todos conseguem ler o seu gráfico?](../web/modulos/cor/index.html)
- Notebook: [lab28_cor_integridade](../laboratorios/unidade_04/lab28_cor_integridade.ipynb)
- Desafio: [laudo de integridade gráfica](../avaliacoes/desafio_integridade_grafica.md)
- Exercícios: [lista da Unidade IV](../atividades/lista_unidade_04.md), questões 19 a 21
- Leituras: Tufte (2001), WCAG 2.1 (2018), Knaflic (2015) e Birch (2012), na [bibliografia da unidade](../referencias/bibliografia_unidade_04.md)
- Próxima: [aula 29](aula_29.md)
