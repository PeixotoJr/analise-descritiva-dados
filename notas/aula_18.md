# ADD-A18 – Multicolinearidade e escolha do modelo

**Pré-requisitos:** regressão múltipla ([aula 16](aula_16.md)) e diagnóstico ([aula 17](aula_17.md)). **Base:** `lojas_mensal.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Reconhecer a multicolinearidade e suas consequências.
- Calcular e interpretar o VIF.
- Detectar sobreajuste comparando treino e teste.
- Defender a escolha de um modelo conforme o objetivo.

## Conceitos

**Multicolinearidade** é a situação em que as explicativas contam quase a mesma história. O efeito conjunto fica bem medido; a repartição entre elas, não. Os erros-padrão crescem e os coeficientes balançam, mas a previsão quase não sofre.

O **VIF** (*variance inflation factor*) mede isso. $R_j^2$ é o ajuste da regressão de $x_j$ contra as outras explicativas:

$$VIF_j=\frac{1}{1-R_j^2}$$

A raiz do VIF diz quantas vezes o erro-padrão cresceu. Alerta acima de 5 ou 10 é convenção, e não lei.

**Sobreajuste** é decorar a sorte da amostra. Cada variável inútil melhora o passado e piora o futuro. Por isso se julga o modelo em dados que ele **não** viu: ajusta-se no **treino** e avalia-se no **teste**.

**Primeiro o objetivo.** Para prever, importa o erro em dados novos, e a multicolinearidade incomoda pouco. Para entender um efeito, importa não omitir confundidor, e a multicolinearidade incomoda muito.

## Exemplo resolvido: a equipe gasta energia?

Três modelos para o consumo mensal (kWh), todos com a temperatura do mês:

| | A: área | B: equipe | C: as duas |
|---|---:|---:|---:|
| Área (por m²) | 11,10 | – | 11,11 |
| erro-padrão | 0,10 | – | 0,34 |
| Funcionários (cada um) | – | 520,4 | −0,7 |
| erro-padrão | – | 11,0 | 16,9 |
| $R^2$ | 0,976 | 0,890 | 0,976 |
| Erro em 2024, usado no ajuste | 718 | 1.580 | 718 |
| Erro em 2025, dados novos | 739 | 1.538 | 739 |

1. **O modelo B diz** que cada funcionário “gasta” 520 kWh por mês. **O modelo C diz** que não gasta nada: −0,7, com intervalo de −34 a +33.
2. **Por que mudou tanto?** Área e funcionários têm correlação de 0,95. No modelo B, os funcionários carregam o efeito da área, que ficou de fora.
3. **VIF da área no modelo C:** $R_j^2=0{,}910$, logo $1/(1-0{,}910)=11{,}1$. A raiz é 3,3: o erro-padrão da área passou de 0,10 para 0,34.
4. **Quem prevê melhor?** A e C empatam em 2025. B erra o dobro.

**Escolha:** o modelo A. É o mais simples entre os que preveem bem. Aqui, ao contrário do que acontece com a receita, os dados respondem à pergunta sobre a equipe: mesmo no melhor caso do intervalo, 33 kWh por pessoa é pouco diante de um consumo médio de quase 16 mil.

**A conta que o modelo B sugeriria** seria demitir para economizar energia. O consumo acompanha o tamanho e a temperatura da loja, e não o número de pessoas.

## Interpretação para gestão

Quando duas variáveis andam sempre juntas, dá para medir a dupla, mas não o mérito de cada uma. A saída não é um método mais sofisticado, e sim dados diferentes: varie uma sem mexer na outra. Desconfie de modelo apresentado só com o desempenho nos dados em que foi construído.

## Erros comuns

- Concluir que a variável não importa porque o valor-p subiu.
- Excluir variável só porque o VIF passou de 10.
- Achar que mais dados iguais resolvem.
- Olhar o teste várias vezes até gostar do resultado. Ele vira treino.

## Limites da análise

- Remover uma variável relevante para limpar o VIF cria viés de omissão.
- A previsão só continua boa enquanto as variáveis andarem juntas como antes.
- Testar em um único ano não garante os próximos.

## Continue

- Notebook: [lab18_multicolinearidade](../laboratorios/unidade_03/lab18_multicolinearidade.ipynb)
- Exercícios: [lista da Unidade III](../atividades/lista_unidade_03.md), questões 21 a 23
- Leituras: Manly e Alberto (2019) e Doane e Seward (2014), na [bibliografia da unidade](../referencias/bibliografia_unidade_03.md)
- Próxima: [aula 19](aula_19.md)
