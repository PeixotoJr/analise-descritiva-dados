# ADD-A20 – Matriz de confusão, corte e responsabilidade

**Pré-requisitos:** regressão logística ([aula 19](aula_19.md)), condicional ([aula 3](aula_03.md)) e valor esperado ([aula 4](aula_04.md)). **Base:** `clientes.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Montar e ler uma matriz de confusão.
- Calcular acurácia, precisão, sensibilidade e especificidade.
- Escolher o corte pelo custo de cada erro.
- Avaliar o modelo em dados novos.
- Discutir equidade, privacidade e limites de uso.

## Conceitos

O modelo entrega probabilidades. A decisão exige um **corte**: a partir de que valor agir. O 0,50 é só o padrão dos programas.

**Matriz de confusão** (*confusion matrix*) cruza o que aconteceu com o que o modelo apontou:

| | Apontado | Não apontado |
|---|---|---|
| Cancelou | verdadeiro positivo (VP) | falso negativo (FN) |
| Ficou | falso positivo (FP) | verdadeiro negativo (VN) |

| Medida | Pergunta | Conta |
|---|---|---|
| Acurácia | quantos acertos ao todo? | $(VP+VN)/n$ |
| Precisão | dos apontados, quantos cancelam? | $VP/(VP+FP)$ |
| Sensibilidade | dos que cancelam, quantos achei? | $VP/(VP+FN)$ |
| Especificidade | dos que ficam, quantos deixei em paz? | $VN/(VN+FP)$ |

Precisão e sensibilidade têm o mesmo numerador e denominadores diferentes. É a troca da aula 3.

**A armadilha da acurácia:** nos 360 clientes de teste, 75 cancelaram. Dizer que ninguém cancela acerta 79,2% e não encontra ninguém.

**Curva ROC e AUC** avaliam o modelo sem escolher corte. A AUC é a chance de o modelo dar risco maior a quem saiu do que a quem ficou. Aqui, 0,66: modesto. Sorteio daria 0,50.

**Corte pelo dinheiro.** Se a ação custa $c$, evita uma fração $f$ das saídas e o cliente vale $v$, compensa agir quando $f\cdot p\cdot v>c$:

$$p>\frac{c}{f\cdot v}$$

## Exemplo resolvido: três cortes para a mesma campanha

Uma visita técnica custa R$ 20, evita 40% das saídas, e o cliente mantido vale R$ 250. Os valores são hipotéticos.

**Corte teórico:** $20/(0{,}40\times250)=0{,}20$.

| Corte | VP | FP | FN | VN | Precisão | Sensibilidade | Resultado |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,10 | 73 | 230 | 2 | 55 | 24,1% | 97,3% | R$ 1.240 |
| 0,20 | 46 | 103 | 29 | 182 | 30,9% | 61,3% | R$ 1.620 |
| 0,30 | 25 | 34 | 50 | 251 | 42,4% | 33,3% | R$ 1.320 |

O resultado é $0{,}40\times250\times VP-20\times(VP+FP)$. Com corte de 0,20: $4.600-2.980=1.620$.

**Leitura:** corte baixo acha quase todos e incomoda muita gente. Corte alto incomoda pouco e perde a maioria. O melhor dos três coincide com o teórico, e visitar **todos** os 360 daria só R$ 300.

**E se a visita evitasse 20% das saídas?** O corte teórico subiria para 0,40, e a campanha com corte 0,20 daria **prejuízo** de R$ 680. A hipótese mais frágil é justamente essa fração: meça-a com um grupo sorteado que não recebe a visita.

## Interpretação para gestão

Não pergunte só quanto o modelo acerta. Pergunte o que acontece com quem ele erra, e quem paga. Na retenção, a empresa paga os dois erros. Ao bloquear uma conta ou negar um crédito, o falso positivo é pago por outra pessoa, e dinheiro não basta como critério: exige revisão humana.

**Equidade.** Compare a sensibilidade por grupo, com o número de casos. Retirar uma variável do modelo não garante tratamento igual, porque outras carregam a informação.

**Privacidade.** A LGPD, no art. 20, prevê o direito de pedir revisão de decisões tomadas só por tratamento automatizado. A orientação aqui é didática: casos concretos pedem apoio jurídico.

## Erros comuns

- Relatar só a acurácia, sem comparar com “dizer sempre o mais comum”.
- Usar 0,50 por hábito.
- Avaliar nos dados de treino.
- Chamar de imparcial porque é um algoritmo.

## Limites da análise

- Os cortes foram comparados no próprio teste, para fins didáticos. Em projeto real, escolha em um conjunto e avalie em outro.
- Com 75 cancelamentos, as medidas oscilam. A diferença entre R$ 1.620 e R$ 1.320 pode ser acaso.
- Depois da campanha, os dados mudam: quem ficou, ficou por causa dela? Sem grupo de comparação, não há resposta.

## Continue

- Laboratório web: [Para quem ligar? Escolha o corte](../web/modulos/corte/index.html)
- Notebook: [lab20_matriz_confusao](../laboratorios/unidade_03/lab20_matriz_confusao.ipynb)
- Exercícios: [lista da Unidade III](../atividades/lista_unidade_03.md), questões 28 a 30
- Leituras: Belfiore (2015) e a LGPD (Lei nº 13.709/2018), na [bibliografia da unidade](../referencias/bibliografia_unidade_03.md)
- Próxima: [aula 21](aula_21.md)
