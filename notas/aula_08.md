# ADD-A08 – Tabelas e gráficos da distribuição

**Pré-requisitos:** distribuição de frequências ([aula 7](aula_07.md)) e condicional ([aula 3](aula_03.md)). **Base:** `clientes.csv` e `pedidos.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Diferenciar gráfico de barras e histograma.
- Escolher o número de classes e testar o efeito da escolha.
- Corrigir classes desiguais com densidade.
- Ler porcentagens em uma ogiva e em uma tabela cruzada.

## Conceitos

**Barras** servem para categorias: há espaço entre elas, a ordem é escolha sua e a **altura** é a frequência. O **histograma** serve para quantidades: as barras são coladas, a ordem é a do número e a **área** é a frequência. No histograma, um vão quer dizer que não houve casos ali.

**Quantas classes?** Não há número certo, só pontos de partida:

| Regra | Conta | Nos 3.000 pedidos |
|---|---|---|
| Raiz | $k=\sqrt n$ | 55 classes |
| Sturges | $k=1+\log_2 n$ | 13 classes |
| Freedman–Diaconis | largura $=2\,IQR/\sqrt[3]{n}$ | largura de R$ 115 |

Poucas classes escondem grupos. Classes demais mostram ruído. Desenhe com três larguras, prefira limites redondos e, se a história mudar, mostre a que revela a estrutura.

**Classes desiguais** exigem densidade, isto é, frequência ÷ largura. Sem ela, a classe larga parece cheia só por ser larga.

**Ogiva** é a curva da porcentagem acumulada. Responde “quantos até este valor?”. Marque o limite superior de cada classe.

**Tabela cruzada** mostra duas variáveis juntas. Normalize pela variável que explica: “dado que é móvel, por onde se compra?” pede porcentagem da linha de móveis.

## Exemplo resolvido: a renda dos clientes, só pela tabela

| Renda (R$) | Clientes | Largura | Clientes por R$ 1.000 | Acumulado |
|---|---:|---:|---:|---:|
| 0 a 2.000 | 156 | 2.000 | 78,0 | 13,0% |
| 2.000 a 4.000 | 511 | 2.000 | 255,5 | 55,6% |
| 4.000 a 6.000 | 304 | 2.000 | 152,0 | 80,9% |
| 6.000 a 8.000 | 129 | 2.000 | 64,5 | 91,7% |
| 8.000 a 12.000 | 82 | 4.000 | 20,5 | 98,5% |
| 12.000 a 24.000 | 18 | 12.000 | 1,5 | 100,0% |

1. **Onde a renda se concentra?** Pela densidade, entre R$ 2.000 e R$ 4.000.
2. **Por que não usar a contagem?** As duas últimas classes são duas e seis vezes mais largas. Com altura igual à contagem, a de 8.000 a 12.000 pareceria maior que metade da vizinha. Pela densidade, ela tem menos de um terço: 20,5 contra 64,5.
3. **Metade ganha até quanto?** O cliente 600 está na segunda classe. Faltam $600-156=444$ dos 511 clientes dela: $2.000+\dfrac{444}{511}\times2.000=3.738$.
4. **O valor exato**, com todos os dados, é R$ 3.690. A estimativa errou cerca de 1%, porque supõe os clientes espalhados por igual na classe.

**Conclusão:** a forma tem um pico entre R$ 2 mil e R$ 4 mil e uma cauda longa à direita. Um em cada doze clientes ganha R$ 8 mil ou mais.

## Interpretação para gestão

Dois picos quase sempre querem dizer dois processos misturados. No valor dos pedidos, um pico é de utensílio barato e o outro, de bem durável: uma regra única de frete grátis não serve aos dois. E “sem diferença” também é resultado: a divisão entre canais é quase igual em todas as categorias, o que dispensa campanha separada por esse motivo.

## Erros comuns

- Aceitar o número de classes que o programa escolheu.
- Desenhar classes desiguais com altura igual à contagem.
- Calcular a média de uma distribuição com dois picos e chamá-la de típica.
- Normalizar a tabela cruzada pelo lado errado.

## Limites da análise

- Quem escolhe a largura influencia a leitura. Diga qual usou.
- Tabela por classes perde informação: com os dados originais, use-os.
- Um pico pequeno pode ser acaso. Confirme separando os grupos ou com outra amostra.

## Continue

- Laboratório web: [Quem escolhe a classe escolhe a história](../web/modulos/histograma/index.html)
- Notebook: [lab08_histogramas](../laboratorios/unidade_02/lab08_histogramas.ipynb)
- Exercícios: [lista da Unidade II](../atividades/lista_unidade_02.md), questões 5 a 8
- Leituras: Levine, Stephan e Szabat (2016) e Doane e Seward (2014), na [bibliografia da unidade](../referencias/bibliografia_unidade_02.md)
- Próxima: [aula 9](aula_09.md)
