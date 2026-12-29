# ADD-A36 – Apresentação dos projetos e síntese final

**Pré-requisitos:** todo o curso; em especial, conclusões ([aula 35](aula_35.md)) e incerteza ([aula 15](aula_15.md)). **Base:** `painel_pedidos.csv`, da Rede Aroeira (empresa fictícia, dados sintéticos).

## Objetivos

- Defender decisões analíticas diante de perguntas difíceis.
- Avaliar o trabalho de outros com critérios.
- Integrar o percurso, do dado bruto à decisão.
- Identificar o que ainda precisa aprender.

## Conceitos

**A banca quer saber três coisas:** o que devo decidir? Por que devo acreditar? O que pode dar errado?

**Quatro passos de uma boa resposta:** reconhecer a pergunta, dar a evidência, dizer o limite, propor o próximo passo. Quando não souber: “não temos esse dado; para responder, precisaríamos de…”. É uma resposta completa. Inventar é a única errada.

**Dez perguntas para levar do curso:**

1. Que decisão isso apoia?
2. O que é uma linha?
3. De onde vieram os dados, e quem falta?
4. Por cento de quê?
5. Média ou mediana? E a variação?
6. Comparado a quê?
7. Quantos casos?
8. Pode ser acaso ou outra variável?
9. O gráfico é honesto e legível para todos?
10. O que me faria mudar de ideia?

## Exemplo resolvido: “o teste de vocês vai responder alguma coisa?”

Nas aulas, a proposta foi testar uma nova promessa de prazo no aplicativo, por 60 dias, com metade dos clientes escolhida por sorteio. Um membro da banca pergunta se isso basta.

1. **Quantos pedidos?** A base tem 515 pedidos do aplicativo no ano. Em 60 dias, seriam cerca de 85, ou **42 por grupo**.
2. **Que diferença se espera ver?** No melhor caso, o aplicativo chegaria à taxa do site: de 21,4% para 13,8%, uma queda de 7,5 pontos.
3. **Qual é a margem?** Com 42 por grupo, o erro-padrão da diferença é de 8,3 pontos, e a margem de 95%, de **16,2 pontos**. O teste não distinguiria sucesso de acaso.
4. **E com 500 por grupo?** A margem cai para 4,7 pontos. Aí, sim, uma queda de 7,5 apareceria.

**Resposta à banca:** “Boa pergunta. A nossa base é uma **amostra** de pedidos. Se a operação inteira do aplicativo tiver pelo menos mil pedidos em 60 dias, o prazo basta. Se tiver menos, o teste precisa durar mais. Vamos confirmar o volume real antes de começar.”

**Por que essa resposta é boa?** Ela reconhece o limite, mostra a conta e diz o que falta saber. O grupo ganha confiança justamente por não defender o prazo original a qualquer custo.

## Interpretação para gestão

Desconfie da equipe que tem resposta para tudo. Pergunte sempre que resultado a faria mudar de ideia. E lembre o limite do curso: a análise descritiva diz o que há e onde olhar. Para saber o **efeito** de uma ação, é preciso teste ou desenho causal.

## Erros comuns

- Discutir com quem pergunta.
- Prometer o que os dados não mostram.
- Usar $R^2$ ou acurácia como único argumento.
- Publicar texto de IA sem conferência.

## Limites da análise

- A conta da margem é aproximada e supõe pedidos independentes. O mesmo cliente pode fazer vários.
- O teste mede atraso em relação à promessa. Prometer mais dias reduz o atraso sem entregar mais rápido. Meça também o prazo e as vendas.
- O sorteio deve ser por cliente, e não por pedido, para que ninguém receba duas promessas.

## Continue

- Notebook: [lab35_validacao](../laboratorios/unidade_04/lab35_validacao.ipynb)
- Projeto: [entrega final e rubrica](../avaliacoes/projeto_dashboard.md)
- Exercícios: [lista da Unidade IV](../atividades/lista_unidade_04.md), todas, como revisão
- Leituras: Anderson et al. (2020), Doane e Seward (2014) e Few (2006), na [bibliografia da unidade](../referencias/bibliografia_unidade_04.md)
- Volta ao começo: [aula 1](aula_01.md)
