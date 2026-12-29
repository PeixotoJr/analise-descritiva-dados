# ADD-A05 – Qualidade dos dados: erros, vazios e repetições

**Pré-requisitos:** escala de medida ([aula 2](aula_02.md)) e condicional ([aula 3](aula_03.md)). **Base:** `pedidos_bruto.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos com defeitos inseridos de propósito).

## Objetivos

- Auditar uma base segundo cinco dimensões de qualidade.
- Tratar duplicatas com critério explícito.
- Distinguir os três mecanismos de ausência.
- Escolher um tratamento para os vazios e registrar a escolha.

## Conceitos

Dado ruim raramente trava o programa. Ele entrega um número plausível e falso.

| Dimensão | Pergunta | Em `pedidos_bruto.csv` |
|---|---|---|
| Completude | Falta algo? | 256 prazos e 90 totais vazios |
| Unicidade | Há repetição? | 60 linhas idênticas |
| Validade | O valor é possível? | 8 quantidades negativas |
| Consistência | Os campos concordam? | canal com 6 grafias; 12 totais diferentes de quantidade × preço |
| Atualidade | É do período certo? | 2025, com datas em dois formatos |

Uma sexta dimensão, a **exatidão**, não se verifica olhando a base: é preciso conferir na origem.

**Duplicata** se decide pela **chave**, a coluna que deveria ser única. Mesma chave e mesmos campos: remova uma. Chaves diferentes e campos iguais: podem ser duas compras de verdade; mantenha. Mesma chave e campos em conflito: investigue.

**Por que o valor falta?** O tratamento depende do motivo, e não da quantidade. A classificação é de Rubin:

| Mecanismo | A ausência depende de | Consequência |
|---|---|---|
| MCAR | nada; é acaso | perde precisão, não distorce |
| MAR | outra variável observada | dá para corrigir usando essa variável |
| MNAR | do próprio valor que falta | distorce, e os dados sozinhos não resolvem |

**Ordem de preferência:** buscar na origem; recalcular por uma fórmula; preencher por grupo, com uma coluna que marque o que foi estimado; excluir.

## Exemplo resolvido: o prazo que falta

Depois de padronizar o canal e remover as repetições, faltam 255 prazos em 3.000 pedidos: 8,5%. Parece pouco.

1. **Falta igual em todos os canais?** Não. No aplicativo faltam 128 de 515, ou 24,9%. Na loja, 93 de 1.604, ou 5,8%. No site, 34 de 881, ou 3,9%.
2. **Que mecanismo é compatível com isso?** A ausência depende do canal, que é observado. Não é MCAR. Pode ser MAR; não dá para descartar MNAR só com a base.
3. **Que tratamento?** Se o canal explica a ausência, use o canal. Compare as opções com a verdade, que só conhecemos porque a base é sintética:

| Tratamento | Média geral (dias) | Média do aplicativo (dias) |
|---|---:|---:|
| Verdade | 3,81 | 5,88 |
| Excluir os vazios | 3,76 | 5,91 |
| Preencher com zero | 3,44 | 4,44 |
| Mediana geral | 3,69 | 5,19 |
| Mediana do canal | 3,82 | 5,93 |

**Conclusão:** zero foi o pior. Ele inventa entregas instantâneas e melhora justamente o canal com pior registro. A mediana do canal chegou mais perto entre os preenchimentos, mas os 255 valores continuam sendo estimativas e precisam ser marcados.

**Já o total vazio volta exato.** Há uma regra entre os campos: total = quantidade × preço. Corrija antes o sinal da quantidade; do contrário, o total recalculado sai negativo.

## Interpretação para gestão

Peça a auditoria antes do primeiro gráfico: cabe em uma página. E trate a causa: corrigir na análise resolve uma vez; corrigir na origem resolve sempre. Uma lista suspensa no lugar do campo livre elimina a maior parte das grafias diferentes.

## Erros comuns

- Preencher vazio com zero.
- Apagar toda linha com algum vazio sem contar quantas se perdem, e de que grupo.
- Corrigir direto na planilha, sem registro.
- Limpar até o resultado ficar do jeito esperado. Defina as regras antes de olhar o resultado.

## Limites da análise

- Na vida real não existe a linha “Verdade”. Compare tratamentos e avise se a conclusão muda.
- Preencher com um valor central diminui a variação, mesmo dentro do grupo.
- Quem falta nos dados costuma ser quem já é mal atendido. Nenhuma fórmula resolve isso sozinha.

## Continue

- Laboratório web: [O que cada defeito faz com o resultado](../web/modulos/limpeza/index.html)
- Notebook: [lab05_qualidade](../laboratorios/unidade_01/lab05_qualidade.ipynb)
- Exercícios: [lista da Unidade I](../atividades/lista_unidade_01.md), questões 20 a 23
- Leituras: Becker (2015) e Rubin (1976), na [bibliografia da unidade](../referencias/bibliografia_unidade_01.md)
- Próxima: [aula 6](aula_06.md)
