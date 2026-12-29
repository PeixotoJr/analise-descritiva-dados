# ADD-A35 – Oficina do projeto: validar e comunicar

**Pré-requisitos:** Data Studio ([aula 32](aula_32.md)), filtros ([aula 33](aula_33.md)) e integridade ([aula 28](aula_28.md)). **Base:** `painel_pedidos.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Conferir os números por um caminho independente.
- Conduzir um teste de uso de cinco minutos.
- Priorizar correções por impacto e esforço.
- Redigir conclusões com limites explícitos.

## Conceitos

**Quem fez não consegue ver.** O autor sabe onde está cada coisa. Por isso é o pior testador.

**Quatro estações:**

1. **Conferir** por outro caminho: planilha ou Python, e não o próprio painel.
2. **Testar** com alguém de fora: cinco segundos, três tarefas, silêncio.
3. **Revisar** o trabalho de outro grupo: fato, efeito, sugestão.
4. **Concluir** em quatro partes: achado, evidência, limite, ação.

**Boa tarefa** é uma pergunta de trabalho: “estamos cumprindo a meta?”. “Clique no filtro” é instrução, e não teste.

**Prioridade.** Bloqueio: número errado, dado pessoal exposto, painel que não abre. Grave: leva a decisão errada. Leve: incomoda, mas não engana. Escolha três correções e termine-as.

**Proporção:** quanto mais cara e irreversível a ação, mais forte precisa ser a evidência.

## Exemplo resolvido: dezembro entrou duas vezes

Para atualizar o painel, alguém reenviou o arquivo só de dezembro, que já estava lá. Quais verificações percebem?

| Verificação | Certo | Painel | Percebe? |
|---|---:|---:|---|
| Número de pedidos | 3.000 | 3.269 | sim |
| Soma do valor | 2.630.385,50 | 2.839.319,86 | sim |
| Taxa de atraso | 10,7% | 10,8% | quase não |
| Pedidos em fevereiro | 231 | 231 | **não** |
| Pedidos em dezembro | 269 | 538 | sim |

1. **O erro no total** é de 9,0%. Dezembro dobrou.
2. **A taxa quase não mudou**, porque as linhas repetidas têm atraso parecido com o resto. Quem confere só a taxa aprova o painel.
3. **O mês de fevereiro bate**, porque o erro está em outro mês. Por isso se confere também o período **mais recente**, que é o que acabou de ser atualizado.
4. **Corrigir na origem:** remover o arquivo repetido, e não criar um filtro que esconda o problema.

**Leitura:** nenhuma verificação pega tudo. Um conjunto pequeno e variado pega quase tudo.

## Interpretação para gestão

Peça a tabela de verificação antes de abrir o painel. Prefira limite específico a genérico: “a base não traz o prazo prometido” dá confiança; “os dados têm limitações”, não. Problema conhecido e declarado é limite. Escondido e descoberto é falha.

## Erros comuns

- Testar com quem já conhece o painel.
- Defender o painel durante o teste.
- Corrigir a cor e deixar a taxa errada.
- Mudar o painel uma hora antes de apresentar.

## Limites da análise

- Um teste com uma pessoa encontra tropeços, mas não mede a frequência deles.
- A conferência compara o painel com a base. Se a base estiver errada, os dois erram juntos.
- Depois de corrigir, confira de novo. Correção apressada é fonte de erro novo.

## Continue

- Notebook: [lab35_validacao](../laboratorios/unidade_04/lab35_validacao.ipynb)
- Projeto: [enunciado, etapas e rubrica](../avaliacoes/projeto_dashboard.md)
- Leituras: Few (2006) e Knaflic (2015), na [bibliografia da unidade](../referencias/bibliografia_unidade_04.md)
- Próxima: [aula 36](aula_36.md)
