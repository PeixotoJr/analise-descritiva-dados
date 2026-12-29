# Cronograma detalhado dos 36 encontros

Encontros de 120 min. “Complementar” = obra a indicar na própria aula. Os capítulos devem ser conferidos na edição da Minha Biblioteca.


# Unidade I – Natureza e pré-processamento de dados


## Aula 01 – Dados e Decisão: da Pergunta à Evidência

- **Objetivos de aprendizagem:** Relacionar dado, informação e decisão; Distinguir análises descritiva, diagnóstica, preditiva e prescritiva; Formular pergunta analisável.
- **Conteúdo programático:** Papel dos dados nos negócios; ciclo Problema→Dados→Análise→Visualização→Interpretação→Decisão; unidade de observação; variabilidade.
- **Conceitos fundamentais:** dado, informação, unidade de observação, variável, variabilidade.
- **Conhecimentos prévios:** Nenhum.
- **Exemplo empresarial:** Rede Aroeira: a receita caiu ou só oscilou?
- **Atividade prática:** Reescrever perguntas vagas como perguntas analisáveis.
- **Laboratório:** lab01_primeiro_contato (Python/pandas, filtros).
- **Exercícios:** Lista U1, 1–4.
- **Evidência de aprendizagem:** Pergunta analisável com variável, unidade, período e decisão.
- **Referências:** Becker; Anderson et al.

## Aula 02 – Natureza e Taxonomia dos Dados

- **Objetivos de aprendizagem:** Classificar variáveis por tipo e escala; Escolher operações permitidas em cada escala; Diferenciar dados estruturados e não estruturados.
- **Conteúdo programático:** Qualitativos e quantitativos; discretos e contínuos; escalas nominal, ordinal, intervalar e de razão; formatos; dados pessoais (LGPD).
- **Conceitos fundamentais:** tipo, escala, domínio, estrutura.
- **Conhecimentos prévios:** Aula 1.
- **Exemplo empresarial:** A “média do CEP” e a nota de satisfação.
- **Atividade prática:** Dicionário de dados da base de pedidos.
- **Laboratório:** lab02_taxonomia (seleção de variável e resumo válido).
- **Exercícios:** Lista U1, 5–9.
- **Evidência de aprendizagem:** Dicionário de dados classificado e justificado.
- **Referências:** Anderson et al.; Doane e Seward; Stevens (1946).

## Aula 03 – Probabilidade I: Eventos, Tabelas e Condicionais

- **Objetivos de aprendizagem:** Calcular probabilidades a partir de tabelas; Aplicar regras da soma e do produto; Verificar independência.
- **Conteúdo programático:** Experimento, espaço amostral, evento; enfoques; soma, complemento, condicional, produto, independência.
- **Conceitos fundamentais:** evento, P(A|B), independência.
- **Conhecimentos prévios:** Frações e porcentagens.
- **Exemplo empresarial:** Atraso de entrega por canal.
- **Atividade prática:** Condicionais em tabela satisfação × cancelamento.
- **Laboratório:** lab03_probabilidade (Lei dos Grandes Números e condicional).
- **Exercícios:** Lista U1, 10–14.
- **Evidência de aprendizagem:** Interpretação correta de P(A|B) e P(B|A).
- **Referências:** Oliveira; Levine et al.

## Aula 04 – Probabilidade II: Bayes, Valor Esperado e Distribuições

- **Objetivos de aprendizagem:** Atualizar probabilidades com Bayes; Decidir por valor esperado; Usar binomial e normal em problemas de negócio.
- **Conteúdo programático:** Teorema de Bayes; variável aleatória; valor esperado; binomial; normal; Monte Carlo.
- **Conceitos fundamentais:** taxa-base, valor esperado, z.
- **Conhecimentos prévios:** Aula 3.
- **Exemplo empresarial:** Alerta de fraude e nível de estoque.
- **Atividade prática:** Bayes com contagens e decisão sobre cupom.
- **Laboratório:** lab04_monte_carlo (estoque e Bayes); app Streamlit da unidade.
- **Exercícios:** Lista U1, 15–19.
- **Evidência de aprendizagem:** Decisão de estoque justificada por probabilidade.
- **Referências:** Doane e Seward; Oliveira.

## Aula 05 – Qualidade dos Dados: Erros, Vazios e Repetições

- **Objetivos de aprendizagem:** Auditar uma base por dimensões de qualidade; Distinguir mecanismos de ausência; Tratar duplicatas com critério.
- **Conteúdo programático:** Dimensões da qualidade; padronização; duplicidade; MCAR, MAR, MNAR; exclusão e imputação.
- **Conceitos fundamentais:** completude, unicidade, validade, consistência, mecanismo de ausência.
- **Conhecimentos prévios:** Aulas 2 e 3.
- **Exemplo empresarial:** Prazo de entrega ausente nos pedidos do aplicativo.
- **Atividade prática:** Auditoria de 6 linhas em papel.
- **Laboratório:** lab05_qualidade (tratamentos comparados ao dado verdadeiro).
- **Exercícios:** Lista U1, 20–23.
- **Evidência de aprendizagem:** Relatório de qualidade com decisões registradas.
- **Referências:** Becker; Rubin (1976).

## Aula 06 – Outliers, Transformação e Preparação dos Dados

- **Objetivos de aprendizagem:** Detectar outliers por cercas e escore z; Decidir entre corrigir, manter ou separar; Transformar e padronizar variáveis.
- **Conteúdo programático:** IQR; escore z; erro × valor extremo; log; min-max; padronização; codificação; dados organizados; pipeline.
- **Conceitos fundamentais:** outlier, cerca, padronização, transformação, reprodutibilidade.
- **Conhecimentos prévios:** Aulas 2 e 5.
- **Exemplo empresarial:** A vírgula perdida que inflou o ticket médio em 37%.
- **Atividade prática:** Cercas à mão e três explicações para um extremo.
- **Laboratório:** lab06_outliers_transformacao (cercas, log e pipeline).
- **Exercícios:** Lista U1, 24–28; Estudo de caso 1.
- **Evidência de aprendizagem:** Base limpa reprodutível e registro de decisões.
- **Referências:** Tukey (1977); Wickham (2014).

# Unidade II – Modelagem estatística


## Aula 07 – População, Amostra e Frequências

- **Objetivos de aprendizagem:** Distinguir parâmetro e estatística; Reconhecer viés de seleção; Construir distribuição de frequências.
- **Conteúdo programático:** População e amostra; amostragem; frequências absoluta, relativa e acumulada; classes.
- **Conceitos fundamentais:** parâmetro, estatística, viés, classe.
- **Conhecimentos prévios:** Unidade I.
- **Exemplo empresarial:** Pesquisa de satisfação só com quem respondeu.
- **Atividade prática:** Tabela de frequências com 20 prazos do site.
- **Laboratório:** lab07_amostragem (erro amostral por n).
- **Exercícios:** Lista U2, 1–4.
- **Evidência de aprendizagem:** Tabela de frequências correta e crítica à amostra.
- **Referências:** Anderson et al.; Martins e Donaire.

## Aula 08 – Tabelas e Gráficos da Distribuição

- **Objetivos de aprendizagem:** Construir histograma, ogiva e barras; Avaliar o efeito do número de classes; Ler tabelas cruzadas.
- **Conteúdo programático:** Barras × histograma; densidade; ogiva; número de classes; tabelas cruzadas.
- **Conceitos fundamentais:** classe, densidade, ogiva.
- **Conhecimentos prévios:** Aula 7.
- **Exemplo empresarial:** Perfil de ticket por categoria.
- **Atividade prática:** Mesmo dado, três larguras de classe.
- **Laboratório:** lab08_histogramas (controle de classes).
- **Exercícios:** Lista U2, 5–8.
- **Evidência de aprendizagem:** Histograma legível e interpretado.
- **Referências:** Levine et al.; Doane e Seward.

## Aula 09 – Média, Mediana e Moda

- **Objetivos de aprendizagem:** Calcular e interpretar medidas de centro; Escolher a medida conforme distribuição; Usar média ponderada.
- **Conteúdo programático:** Média, média ponderada e aparada, mediana, moda; sensibilidade a extremos.
- **Conceitos fundamentais:** centro, robustez, ponderação.
- **Conhecimentos prévios:** Aulas 7 e 8.
- **Exemplo empresarial:** Renda “média” do cliente e definição de público.
- **Atividade prática:** Salários: que medida cada interessado escolheria?
- **Laboratório:** lab09_tendencia_central (arrastar valores).
- **Exercícios:** Lista U2, 9–13.
- **Evidência de aprendizagem:** Escolha justificada da medida.
- **Referências:** Anderson et al.; Freund.

## Aula 10 – Quartis, Percentis e Boxplot

- **Objetivos de aprendizagem:** Calcular quartis e percentis; Construir boxplot; Definir metas por percentil.
- **Conteúdo programático:** Posição; percentis; amplitude; IQR; cinco números; boxplot.
- **Conceitos fundamentais:** quantil, IQR, cinco números.
- **Conhecimentos prévios:** Aula 9.
- **Exemplo empresarial:** Prazo de entrega prometido no P90.
- **Atividade prática:** Boxplots manuais de dois turnos, com 11 valores cada.
- **Laboratório:** lab10_quantis (promessa de prazo).
- **Exercícios:** Lista U2, 14–17.
- **Evidência de aprendizagem:** Promessa de prazo sustentada por percentil.
- **Referências:** Tukey (1977); Doane e Seward.

## Aula 11 – Variância, Desvio-Padrão e Coeficiente de Variação

- **Objetivos de aprendizagem:** Calcular dispersão manualmente; Explicar n−1; Comparar riscos com CV.
- **Conteúdo programático:** Desvios; variância; desvio-padrão; graus de liberdade; CV; regra empírica e Chebyshev.
- **Conceitos fundamentais:** dispersão, graus de liberdade, risco relativo.
- **Conhecimentos prévios:** Aulas 9 e 10.
- **Exemplo empresarial:** Duas lojas com a mesma média e riscos diferentes.
- **Atividade prática:** Dois fornecedores: dispersão em 6 passos.
- **Laboratório:** lab11_dispersao (comparação de cenários).
- **Exercícios:** Lista U2, 18–22.
- **Evidência de aprendizagem:** Comparação de risco com CV interpretado.
- **Referências:** Levine et al.; Martins e Donaire.

## Aula 12 – Assimetria, Curtose e Parecer Descritivo

- **Objetivos de aprendizagem:** Interpretar assimetria e curtose; Integrar medidas em um parecer; Reconhecer limites do resumo numérico.
- **Conteúdo programático:** Assimetria; curtose; formas; quarteto de Anscombe; parecer descritivo.
- **Conceitos fundamentais:** forma, cauda, parecer.
- **Conhecimentos prévios:** Aulas 7 a 11.
- **Exemplo empresarial:** Parecer descritivo sobre as 12 lojas.
- **Atividade prática:** Associar histogramas a medidas.
- **Laboratório:** lab12_forma (gerador de distribuições).
- **Exercícios:** Lista U2, 23–26; AV1.
- **Evidência de aprendizagem:** AV1: parecer descritivo de uma página.
- **Referências:** Belfiore; Anderson et al.

# Unidade III – Modelos de regressão para estatística inferencial


## Aula 13 – Correlação: Associação não é Causa

- **Objetivos de aprendizagem:** Calcular e interpretar r; Distinguir associação de causalidade; Identificar confundidores.
- **Conteúdo programático:** Dispersão; covariância; Pearson e Spearman; confundimento; paradoxo de Simpson.
- **Conceitos fundamentais:** covariância, r, confundidor.
- **Conhecimentos prévios:** Unidade II.
- **Exemplo empresarial:** Marketing e receita sobem juntos em dezembro.
- **Atividade prática:** Treinamento e erros: r à mão com 5 pares.
- **Laboratório:** lab13_correlacao (r ajustável e Simpson).
- **Exercícios:** Lista U3, 1–4.
- **Evidência de aprendizagem:** Explicação alternativa para uma correlação.
- **Referências:** Anderson et al.; Manly e Alberto.

## Aula 14 – Regressão Linear Simples e Mínimos Quadrados

- **Objetivos de aprendizagem:** Escrever o modelo; Calcular coeficientes por MQO; Prever dentro da faixa observada.
- **Conteúdo programático:** Modelo; resíduo; critério de mínimos quadrados; interpolação e extrapolação.
- **Conceitos fundamentais:** intercepto, inclinação, resíduo, MQO.
- **Conhecimentos prévios:** Aula 13.
- **Exemplo empresarial:** Receita em função do investimento em marketing.
- **Atividade prática:** Área e energia: reta à mão com 5 lojas.
- **Laboratório:** lab14_mqo (reta móvel e soma de quadrados).
- **Exercícios:** Lista U3, 5–8.
- **Evidência de aprendizagem:** Reta estimada à mão e interpretada.
- **Referências:** Levine et al.; Doane e Seward.

## Aula 15 – Ajuste e Inferência na Regressão

- **Objetivos de aprendizagem:** Interpretar R² e erro-padrão; Testar a inclinação; Construir intervalo de confiança.
- **Conteúdo programático:** SQT, SQReg, SQRes; R²; erro-padrão; teste t; intervalo; significância × relevância.
- **Conceitos fundamentais:** R², erro-padrão, valor-p, intervalo.
- **Conhecimentos prévios:** Aulas 4 e 14.
- **Exemplo empresarial:** O efeito do marketing é distinguível de zero?
- **Atividade prática:** Completar e interpretar uma saída de regressão.
- **Laboratório:** lab15_inferencia (reamostragem da reta).
- **Exercícios:** Lista U3, 9–12.
- **Evidência de aprendizagem:** Relato do efeito com incerteza.
- **Referências:** Anderson et al.; Belfiore.

## Aula 16 – Regressão Linear Múltipla

- **Objetivos de aprendizagem:** Interpretar coeficientes parciais; Usar variáveis indicadoras; Comparar modelos com R² ajustado.
- **Conteúdo programático:** Modelo múltiplo; efeito “mantidas as demais”; indicadoras; R² ajustado.
- **Conceitos fundamentais:** coeficiente parcial, indicadora, R² ajustado.
- **Conhecimentos prévios:** Aula 15.
- **Exemplo empresarial:** Receita por marketing, área e mês de pico.
- **Atividade prática:** Modelo de salários: prever e interpretar.
- **Laboratório:** lab16_multipla (seleção de variáveis).
- **Exercícios:** Lista U3, 13–16.
- **Evidência de aprendizagem:** Interpretação parcial sem linguagem causal indevida.
- **Referências:** Doane e Seward; Manly e Alberto.

## Aula 17 – Pressupostos, Resíduos e Diagnóstico

- **Objetivos de aprendizagem:** Listar pressupostos; Diagnosticar por gráficos de resíduos; Propor correções.
- **Conteúdo programático:** Linearidade; independência; homocedasticidade; normalidade; alavancagem e influência; erros robustos.
- **Conceitos fundamentais:** resíduo, homocedasticidade, influência.
- **Conhecimentos prévios:** Aula 16.
- **Exemplo empresarial:** Erro maior nas lojas maiores.
- **Atividade prática:** Resíduos por faixa de distância: o que falha?
- **Laboratório:** lab17_diagnostico (violações sob controle).
- **Exercícios:** Lista U3, 17–20.
- **Evidência de aprendizagem:** Laudo de diagnóstico.
- **Referências:** Belfiore; Levine et al.

## Aula 18 – Multicolinearidade e Escolha do Modelo

- **Objetivos de aprendizagem:** Detectar multicolinearidade com VIF; Explicar suas consequências; Escolher especificação defensável.
- **Conteúdo programático:** VIF; coeficientes instáveis; variável omitida; parcimônia.
- **Conceitos fundamentais:** VIF, instabilidade, parcimônia.
- **Conhecimentos prévios:** Aulas 16 e 17.
- **Exemplo empresarial:** Área e número de funcionários medem quase a mesma coisa.
- **Atividade prática:** Três modelos de satisfação de hotéis.
- **Laboratório:** lab18_multicolinearidade (correlação entre preditores).
- **Exercícios:** Lista U3, 21–23.
- **Evidência de aprendizagem:** Escolha de modelo com justificativa.
- **Referências:** Manly e Alberto; Doane e Seward.

## Aula 19 – Regressão Logística: Sigmoide e Chances

- **Objetivos de aprendizagem:** Explicar por que a reta falha para sim/não; Converter probabilidade, odds e log-odds; Interpretar razão de chances.
- **Conteúdo programático:** Função sigmoide; odds; log-odds; razão de chances; probabilidade prevista.
- **Conceitos fundamentais:** sigmoide, odds, razão de chances.
- **Conhecimentos prévios:** Aulas 3, 4 e 16.
- **Exemplo empresarial:** Risco de cancelamento de clientes.
- **Atividade prática:** Oferta de seguro: probabilidade e razão de chances.
- **Laboratório:** lab19_logistica (curva sigmoide ajustável).
- **Exercícios:** Lista U3, 24–27.
- **Evidência de aprendizagem:** Probabilidade prevista calculada à mão.
- **Referências:** Belfiore; Levine et al.

## Aula 20 – Matriz de Confusão, Corte e Responsabilidade

- **Objetivos de aprendizagem:** Calcular acurácia, precisão e sensibilidade; Escolher corte por custo; Discutir limites éticos.
- **Conteúdo programático:** Matriz de confusão; métricas; corte; classes desbalanceadas; equidade; LGPD; limitações.
- **Conceitos fundamentais:** corte, precisão, sensibilidade, responsabilidade.
- **Conhecimentos prévios:** Aula 19.
- **Exemplo empresarial:** A quem oferecer desconto de retenção?
- **Atividade prática:** Triagem de currículos: medidas e equidade.
- **Laboratório:** lab20_matriz_confusao (corte e custo).
- **Exercícios:** Lista U3, 28–30; AV2.
- **Evidência de aprendizagem:** AV2: modelo, diagnóstico e recomendação responsável.
- **Referências:** Belfiore; Lei 13.709/2018.

# Unidade IV – Visualização de dados e dashboards


## Aula 21 – Fundamentos da Visualização e Percepção

- **Objetivos de aprendizagem:** Explicar por que visualizar; Ordenar codificações por precisão; Reconhecer atributos pré-atentivos.
- **Conteúdo programático:** Tabela ou gráfico; marcas e canais; precisão perceptiva; Gestalt.
- **Conceitos fundamentais:** marca, canal, pré-atenção.
- **Conhecimentos prévios:** Unidade II.
- **Exemplo empresarial:** Encontrar a loja problema em 3 segundos.
- **Atividade prática:** Teste dos três segundos, em dupla.
- **Laboratório:** lab21_percepcao (experimento com a turma).
- **Exercícios:** Lista U4, 1–3.
- **Evidência de aprendizagem:** Justificativa do canal visual escolhido.
- **Referências:** Anderson et al.; complementar.

## Aula 22 – Princípios de Design da Informação

- **Objetivos de aprendizagem:** Reduzir ruído; Construir hierarquia; Refazer um gráfico ruim.
- **Conteúdo programático:** Proporção dado-tinta; hierarquia; alinhamento; títulos que afirmam.
- **Conceitos fundamentais:** ruído, hierarquia, título-mensagem.
- **Conhecimentos prévios:** Aula 21.
- **Exemplo empresarial:** Relatório mensal que ninguém lê.
- **Atividade prática:** Crítica e redesenho em dupla.
- **Laboratório:** lab22_redesenho (ligar e desligar elementos).
- **Exercícios:** Lista U4, 4–6.
- **Evidência de aprendizagem:** Antes e depois comentado.
- **Referências:** Complementar.

## Aula 23 – A Escolha do Gráfico

- **Objetivos de aprendizagem:** Mapear pergunta para gráfico; Eliminar escolhas inadequadas.
- **Conteúdo programático:** Comparação, composição, distribuição, relação, evolução; tipo da variável.
- **Conceitos fundamentais:** tarefa analítica.
- **Conhecimentos prévios:** Aulas 2 e 21.
- **Exemplo empresarial:** Cinco perguntas do diretor comercial.
- **Atividade prática:** Baralho pergunta × gráfico.
- **Laboratório:** lab23_seletor (mesmos dados, vários gráficos).
- **Exercícios:** Lista U4, 7–9.
- **Evidência de aprendizagem:** Matriz pergunta–gráfico.
- **Referências:** Levine et al.; Doane e Seward.

## Aula 24 – Barras e Linhas

- **Objetivos de aprendizagem:** Comparar categorias; Mostrar evolução; Evitar distorção de eixo.
- **Conteúdo programático:** Barras agrupadas e empilhadas; ordenação; linha; eixo zero; índice base 100; média móvel.
- **Conceitos fundamentais:** base zero, tendência, sazonalidade.
- **Conhecimentos prévios:** Aula 23.
- **Exemplo empresarial:** Receita das lojas ao longo de 24 meses.
- **Atividade prática:** Eixo truncado: calcular a distorção.
- **Laboratório:** lab24_barras_linhas (eixo e média móvel).
- **Exercícios:** Lista U4, 10–12.
- **Evidência de aprendizagem:** Par de gráficos sem distorção.
- **Referências:** Anderson et al.

## Aula 25 – Histogramas e Distribuições

- **Objetivos de aprendizagem:** Comparar distribuições; Escolher classes e escala.
- **Conteúdo programático:** Histograma, densidade, violino, acumulada; escala log.
- **Conceitos fundamentais:** suavização, escala.
- **Conhecimentos prévios:** Aulas 8 e 12.
- **Exemplo empresarial:** Ticket por categoria.
- **Atividade prática:** Comparar três representações.
- **Laboratório:** lab25_distribuicoes.
- **Exercícios:** Lista U4, 13–14.
- **Evidência de aprendizagem:** Escolha de representação justificada.
- **Referências:** Doane e Seward.

## Aula 26 – Boxplots e Comparação entre Grupos

- **Objetivos de aprendizagem:** Ler e comparar boxplots; Reconhecer o que ele esconde.
- **Conteúdo programático:** Boxplot agrupado; pontos sobrepostos; tamanho do grupo.
- **Conceitos fundamentais:** mediana, IQR, bimodalidade.
- **Conhecimentos prévios:** Aulas 10 e 25.
- **Exemplo empresarial:** Prazo de entrega por canal.
- **Atividade prática:** Dois dados distintos, mesmo boxplot.
- **Laboratório:** lab26_boxplots.
- **Exercícios:** Lista U4, 15–16.
- **Evidência de aprendizagem:** Comparação de grupos com ressalvas.
- **Referências:** Tukey (1977).

## Aula 27 – Dispersão e Mapas de Calor

- **Objetivos de aprendizagem:** Explorar relações; Tratar sobreposição; Ler matriz de correlação.
- **Conteúdo programático:** Dispersão, bolhas, transparência; mapa de calor; escalas de cor.
- **Conceitos fundamentais:** sobreposição, escala sequencial e divergente.
- **Conhecimentos prévios:** Aula 13.
- **Exemplo empresarial:** Vendas por dia da semana e mês.
- **Atividade prática:** Ler um mapa de calor.
- **Laboratório:** lab27_relacoes.
- **Exercícios:** Lista U4, 17–18.
- **Evidência de aprendizagem:** Padrão identificado e limitado.
- **Referências:** Manly e Alberto.

## Aula 28 – Cor, Acessibilidade e Gráficos Enganosos

- **Objetivos de aprendizagem:** Usar cor com função; Garantir acessibilidade; Detectar manipulação visual.
- **Conteúdo programático:** Paletas; daltonismo; contraste; 3D, eixo duplo, recorte seletivo.
- **Conceitos fundamentais:** cor semântica, integridade gráfica.
- **Conhecimentos prévios:** Aulas 22 e 24.
- **Exemplo empresarial:** Slide de vendas com eixo cortado.
- **Atividade prática:** Caça aos erros.
- **Laboratório:** lab28_cor_integridade (simulador).
- **Exercícios:** Lista U4, 19–21; Desafio individual.
- **Evidência de aprendizagem:** Laudo de integridade gráfica.
- **Referências:** Complementar.

## Aula 29 – Storytelling com Dados

- **Objetivos de aprendizagem:** Estruturar narrativa; Destacar a mensagem; Terminar com decisão.
- **Conteúdo programático:** Contexto, conflito, resolução; foco; anotação; público; IA como leitora crítica.
- **Conceitos fundamentais:** mensagem central, público, chamada à ação.
- **Conhecimentos prévios:** Aulas 21 a 28.
- **Exemplo empresarial:** Convencer a diretoria a mudar a promessa de prazo.
- **Atividade prática:** Roteiro em três quadros.
- **Laboratório:** lab29_storytelling (gráfico anotado).
- **Exercícios:** Lista U4, 22–23.
- **Evidência de aprendizagem:** Narrativa de 3 minutos.
- **Referências:** Becker; complementar.

## Aula 30 – Indicadores de Desempenho (KPIs)

- **Objetivos de aprendizagem:** Definir indicador completo; Diferenciar métrica e KPI; Antecipar efeitos perversos.
- **Conteúdo programático:** Fórmula, meta, fonte, frequência, dono; antecedentes e resultantes; taxas × totais.
- **Conceitos fundamentais:** KPI, meta, lei de Goodhart.
- **Conhecimentos prévios:** Unidade II.
- **Exemplo empresarial:** Cinco KPIs da Rede Aroeira.
- **Atividade prática:** Ficha de indicador.
- **Laboratório:** lab30_kpis (cartões e metas).
- **Exercícios:** Lista U4, 24–25; Projeto, etapa 1.
- **Evidência de aprendizagem:** Fichas de KPI do projeto.
- **Referências:** Freund; complementar.

## Aula 31 – Design de Dashboards

- **Objetivos de aprendizagem:** Planejar layout por perguntas; Aplicar hierarquia e grade.
- **Conteúdo programático:** Visão geral→filtro→detalhe; grade; densidade; protótipo em papel.
- **Conceitos fundamentais:** layout, hierarquia, fluxo de leitura.
- **Conhecimentos prévios:** Aulas 22 e 30.
- **Exemplo empresarial:** Painel da diretoria.
- **Atividade prática:** Protótipo em papel testado por colega.
- **Laboratório:** lab31_layout (grade e conferente).
- **Exercícios:** Lista U4, 26–27; Projeto, etapa 2.
- **Evidência de aprendizagem:** Protótipo validado.
- **Referências:** Complementar.

## Aula 32 – Dashboards no Data Studio (Looker Studio)

- **Objetivos de aprendizagem:** Conectar fontes; Criar campos calculados; Montar a primeira página.
- **Conteúdo programático:** Modelo de dados; granularidade; campos calculados; atualização.
- **Conceitos fundamentais:** granularidade, campo calculado.
- **Conhecimentos prévios:** Aulas 6 e 31.
- **Exemplo empresarial:** Painel de entregas que não batia com a planilha.
- **Atividade prática:** Montagem guiada (guias/guia_data_studio.md).
- **Laboratório:** lab32_data_studio (preparar e conferir).
- **Exercícios:** Projeto, etapa 3.
- **Evidência de aprendizagem:** Primeira página funcional.
- **Referências:** Complementar.

## Aula 33 – Filtros, Segmentação e Interatividade

- **Objetivos de aprendizagem:** Projetar filtros úteis; Evitar conclusões por recorte; Implementar em Streamlit.
- **Conteúdo programático:** Filtro global e local; segmentação; detalhamento; estado; amostra pequena.
- **Conceitos fundamentais:** segmento, detalhamento.
- **Conhecimentos prévios:** Aulas 31 e 32.
- **Exemplo empresarial:** Recorte com 14 pedidos leva a decisão errada.
- **Atividade prática:** Quando o filtro engana.
- **Laboratório:** lab33_filtros (e aba Analítico do app).
- **Exercícios:** Lista U4, 28.
- **Evidência de aprendizagem:** Filtro com aviso de amostra pequena.
- **Referências:** Complementar.

## Aula 34 – Painéis por Público e Google AI Studio

- **Objetivos de aprendizagem:** Adaptar o painel ao público; Escrever comando verificável; Auditar resposta de IA.
- **Conteúdo programático:** Executivo, analítico, operacional; alertas; Playground e Build; termos de uso e privacidade.
- **Conceitos fundamentais:** público, alerta, auditoria de IA.
- **Conhecimentos prévios:** Aulas 29 a 33.
- **Exemplo empresarial:** O mesmo dado para diretora e analista.
- **Atividade prática:** Converter analítico em executivo e auditar texto de IA.
- **Laboratório:** lab34_paineis_ia (e guias/guia_google_ai_studio.md).
- **Exercícios:** Lista U4, 29–30.
- **Evidência de aprendizagem:** Duas versões coerentes.
- **Referências:** Complementar.

## Aula 35 – Oficina do Projeto: Validar e Comunicar

- **Objetivos de aprendizagem:** Testar o painel com usuário; Corrigir por prioridade; Redigir conclusões responsáveis.
- **Conteúdo programático:** Teste de uso; revisão por pares; incerteza e limitações.
- **Conceitos fundamentais:** validação, revisão.
- **Conhecimentos prévios:** Aulas 30 a 34.
- **Exemplo empresarial:** Projeto do grupo.
- **Atividade prática:** Teste de 5 minutos entre grupos.
- **Laboratório:** lab35_validacao (gera o registro de validação).
- **Exercícios:** Projeto, etapa 4.
- **Evidência de aprendizagem:** Registro de testes e correções.
- **Referências:** Todas da unidade.

## Aula 36 – Apresentação dos Projetos e Síntese

- **Objetivos de aprendizagem:** Defender decisões analíticas; Avaliar trabalho alheio com critérios; Sintetizar o percurso.
- **Conteúdo programático:** Apresentações; arguição; síntese do ciclo analítico.
- **Conceitos fundamentais:** integração.
- **Conhecimentos prévios:** Todas.
- **Exemplo empresarial:** Projeto do grupo para a diretoria fictícia.
- **Atividade prática:** Banca com rubrica.
- **Laboratório:** Dashboard final do grupo.
- **Exercícios:** AV3.
- **Evidência de aprendizagem:** AV3: projeto aplicado de dashboard.
- **Referências:** Todas da disciplina.
