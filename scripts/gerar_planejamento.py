"""Fonte única do planejamento: gera os .md de planejamento/, a tabela de aulas do README e os links dos laboratórios web.

Uso: python scripts/gerar_planejamento.py             grava
     python scripts/gerar_planejamento.py --conferir  só verifica se está tudo em dia
"""

import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
P = RAIZ / "planejamento"
U = {
    1: "I – Natureza e pré-processamento de dados",
    2: "II – Modelagem estatística",
    3: "III – Modelos de regressão para estatística inferencial",
    4: "IV – Visualização de dados e dashboards",
}
# título | objetivos | conteúdo | conceitos | prévios | exemplo empresarial | atividade | laboratório | exercícios | evidência | referências
A = [
    # UNIDADE I
    "Dados e Decisão: da Pergunta à Evidência|Relacionar dado, informação e decisão; Distinguir análises descritiva, diagnóstica, preditiva e prescritiva; Formular pergunta analisável|Papel dos dados nos negócios; ciclo Problema→Dados→Análise→Visualização→Interpretação→Decisão; unidade de observação; variabilidade|dado, informação, unidade de observação, variável, variabilidade|Nenhum|Rede Aroeira: a receita caiu ou só oscilou?|Reescrever perguntas vagas como perguntas analisáveis|lab01_primeiro_contato (Python/pandas, filtros)|Lista U1, 1–4|Pergunta analisável com variável, unidade, período e decisão|Becker; Anderson et al.",
    "Natureza e Taxonomia dos Dados|Classificar variáveis por tipo e escala; Escolher operações permitidas em cada escala; Diferenciar dados estruturados e não estruturados|Qualitativos e quantitativos; discretos e contínuos; escalas nominal, ordinal, intervalar e de razão; formatos; dados pessoais (LGPD)|tipo, escala, domínio, estrutura|Aula 1|A “média do CEP” e a nota de satisfação|Dicionário de dados da base de pedidos|lab02_taxonomia (seleção de variável e resumo válido)|Lista U1, 5–9|Dicionário de dados classificado e justificado|Anderson et al.; Doane e Seward; Stevens (1946)",
    "Probabilidade I: Eventos, Tabelas e Condicionais|Calcular probabilidades a partir de tabelas; Aplicar regras da soma e do produto; Verificar independência|Experimento, espaço amostral, evento; enfoques; soma, complemento, condicional, produto, independência|evento, P(A|B), independência|Frações e porcentagens|Atraso de entrega por canal|Condicionais em tabela satisfação × cancelamento|lab03_probabilidade (Lei dos Grandes Números e condicional)|Lista U1, 10–14|Interpretação correta de P(A|B) e P(B|A)|Oliveira; Levine et al.",
    "Probabilidade II: Bayes, Valor Esperado e Distribuições|Atualizar probabilidades com Bayes; Decidir por valor esperado; Usar binomial e normal em problemas de negócio|Teorema de Bayes; variável aleatória; valor esperado; binomial; normal; Monte Carlo|taxa-base, valor esperado, z|Aula 3|Alerta de fraude e nível de estoque|Bayes com contagens e decisão sobre cupom|lab04_monte_carlo (estoque e Bayes); app Streamlit da unidade|Lista U1, 15–19|Decisão de estoque justificada por probabilidade|Doane e Seward; Oliveira",
    "Qualidade dos Dados: Erros, Vazios e Repetições|Auditar uma base por dimensões de qualidade; Distinguir mecanismos de ausência; Tratar duplicatas com critério|Dimensões da qualidade; padronização; duplicidade; MCAR, MAR, MNAR; exclusão e imputação|completude, unicidade, validade, consistência, mecanismo de ausência|Aulas 2 e 3|Prazo de entrega ausente nos pedidos do aplicativo|Auditoria de 6 linhas em papel|lab05_qualidade (tratamentos comparados ao dado verdadeiro)|Lista U1, 20–23|Relatório de qualidade com decisões registradas|Becker; Rubin (1976)",
    "Outliers, Transformação e Preparação dos Dados|Detectar outliers por cercas e escore z; Decidir entre corrigir, manter ou separar; Transformar e padronizar variáveis|IQR; escore z; erro × valor extremo; log; min-max; padronização; codificação; dados organizados; pipeline|outlier, cerca, padronização, transformação, reprodutibilidade|Aulas 2 e 5|A vírgula perdida que inflou o ticket médio em 37%|Cercas à mão e três explicações para um extremo|lab06_outliers_transformacao (cercas, log e pipeline)|Lista U1, 24–28; Estudo de caso 1|Base limpa reprodutível e registro de decisões|Tukey (1977); Wickham (2014)",
    # UNIDADE II
    "População, Amostra e Frequências|Distinguir parâmetro e estatística; Reconhecer viés de seleção; Construir distribuição de frequências|População e amostra; amostragem; frequências absoluta, relativa e acumulada; classes|parâmetro, estatística, viés, classe|Unidade I|Pesquisa de satisfação só com quem respondeu|Tabela de frequências com 20 prazos do site|lab07_amostragem (erro amostral por n)|Lista U2, 1–4|Tabela de frequências correta e crítica à amostra|Anderson et al.; Martins e Donaire",
    "Tabelas e Gráficos da Distribuição|Construir histograma, ogiva e barras; Avaliar o efeito do número de classes; Ler tabelas cruzadas|Barras × histograma; densidade; ogiva; número de classes; tabelas cruzadas|classe, densidade, ogiva|Aula 7|Perfil de ticket por categoria|Mesmo dado, três larguras de classe|lab08_histogramas (controle de classes)|Lista U2, 5–8|Histograma legível e interpretado|Levine et al.; Doane e Seward",
    "Média, Mediana e Moda|Calcular e interpretar medidas de centro; Escolher a medida conforme distribuição; Usar média ponderada|Média, média ponderada e aparada, mediana, moda; sensibilidade a extremos|centro, robustez, ponderação|Aulas 7 e 8|Renda “média” do cliente e definição de público|Salários: que medida cada interessado escolheria?|lab09_tendencia_central (arrastar valores)|Lista U2, 9–13|Escolha justificada da medida|Anderson et al.; Freund",
    "Quartis, Percentis e Boxplot|Calcular quartis e percentis; Construir boxplot; Definir metas por percentil|Posição; percentis; amplitude; IQR; cinco números; boxplot|quantil, IQR, cinco números|Aula 9|Prazo de entrega prometido no P90|Boxplots manuais de dois turnos, com 11 valores cada|lab10_quantis (promessa de prazo)|Lista U2, 14–17|Promessa de prazo sustentada por percentil|Tukey (1977); Doane e Seward",
    "Variância, Desvio-Padrão e Coeficiente de Variação|Calcular dispersão manualmente; Explicar n−1; Comparar riscos com CV|Desvios; variância; desvio-padrão; graus de liberdade; CV; regra empírica e Chebyshev|dispersão, graus de liberdade, risco relativo|Aulas 9 e 10|Duas lojas com a mesma média e riscos diferentes|Dois fornecedores: dispersão em 6 passos|lab11_dispersao (comparação de cenários)|Lista U2, 18–22|Comparação de risco com CV interpretado|Levine et al.; Martins e Donaire",
    "Assimetria, Curtose e Parecer Descritivo|Interpretar assimetria e curtose; Integrar medidas em um parecer; Reconhecer limites do resumo numérico|Assimetria; curtose; formas; quarteto de Anscombe; parecer descritivo|forma, cauda, parecer|Aulas 7 a 11|Parecer descritivo sobre as 12 lojas|Associar histogramas a medidas|lab12_forma (gerador de distribuições)|Lista U2, 23–26; AV1|AV1: parecer descritivo de uma página|Belfiore; Anderson et al.",
    # UNIDADE III
    "Correlação: Associação não é Causa|Calcular e interpretar r; Distinguir associação de causalidade; Identificar confundidores|Dispersão; covariância; Pearson e Spearman; confundimento; paradoxo de Simpson|covariância, r, confundidor|Unidade II|Marketing e receita sobem juntos em dezembro|Treinamento e erros: r à mão com 5 pares|lab13_correlacao (r ajustável e Simpson)|Lista U3, 1–4|Explicação alternativa para uma correlação|Anderson et al.; Manly e Alberto",
    "Regressão Linear Simples e Mínimos Quadrados|Escrever o modelo; Calcular coeficientes por MQO; Prever dentro da faixa observada|Modelo; resíduo; critério de mínimos quadrados; interpolação e extrapolação|intercepto, inclinação, resíduo, MQO|Aula 13|Receita em função do investimento em marketing|Área e energia: reta à mão com 5 lojas|lab14_mqo (reta móvel e soma de quadrados)|Lista U3, 5–8|Reta estimada à mão e interpretada|Levine et al.; Doane e Seward",
    "Ajuste e Inferência na Regressão|Interpretar R² e erro-padrão; Testar a inclinação; Construir intervalo de confiança|SQT, SQReg, SQRes; R²; erro-padrão; teste t; intervalo; significância × relevância|R², erro-padrão, valor-p, intervalo|Aulas 4 e 14|O efeito do marketing é distinguível de zero?|Completar e interpretar uma saída de regressão|lab15_inferencia (reamostragem da reta)|Lista U3, 9–12|Relato do efeito com incerteza|Anderson et al.; Belfiore",
    "Regressão Linear Múltipla|Interpretar coeficientes parciais; Usar variáveis indicadoras; Comparar modelos com R² ajustado|Modelo múltiplo; efeito “mantidas as demais”; indicadoras; R² ajustado|coeficiente parcial, indicadora, R² ajustado|Aula 15|Receita por marketing, área e mês de pico|Modelo de salários: prever e interpretar|lab16_multipla (seleção de variáveis)|Lista U3, 13–16|Interpretação parcial sem linguagem causal indevida|Doane e Seward; Manly e Alberto",
    "Pressupostos, Resíduos e Diagnóstico|Listar pressupostos; Diagnosticar por gráficos de resíduos; Propor correções|Linearidade; independência; homocedasticidade; normalidade; alavancagem e influência; erros robustos|resíduo, homocedasticidade, influência|Aula 16|Erro maior nas lojas maiores|Resíduos por faixa de distância: o que falha?|lab17_diagnostico (violações sob controle)|Lista U3, 17–20|Laudo de diagnóstico|Belfiore; Levine et al.",
    "Multicolinearidade e Escolha do Modelo|Detectar multicolinearidade com VIF; Explicar suas consequências; Escolher especificação defensável|VIF; coeficientes instáveis; variável omitida; parcimônia|VIF, instabilidade, parcimônia|Aulas 16 e 17|Área e número de funcionários medem quase a mesma coisa|Três modelos de satisfação de hotéis|lab18_multicolinearidade (correlação entre preditores)|Lista U3, 21–23|Escolha de modelo com justificativa|Manly e Alberto; Doane e Seward",
    "Regressão Logística: Sigmoide e Chances|Explicar por que a reta falha para sim/não; Converter probabilidade, odds e log-odds; Interpretar razão de chances|Função sigmoide; odds; log-odds; razão de chances; probabilidade prevista|sigmoide, odds, razão de chances|Aulas 3, 4 e 16|Risco de cancelamento de clientes|Oferta de seguro: probabilidade e razão de chances|lab19_logistica (curva sigmoide ajustável)|Lista U3, 24–27|Probabilidade prevista calculada à mão|Belfiore; Levine et al.",
    "Matriz de Confusão, Corte e Responsabilidade|Calcular acurácia, precisão e sensibilidade; Escolher corte por custo; Discutir limites éticos|Matriz de confusão; métricas; corte; classes desbalanceadas; equidade; LGPD; limitações|corte, precisão, sensibilidade, responsabilidade|Aula 19|A quem oferecer desconto de retenção?|Triagem de currículos: medidas e equidade|lab20_matriz_confusao (corte e custo)|Lista U3, 28–30; AV2|AV2: modelo, diagnóstico e recomendação responsável|Belfiore; Lei 13.709/2018",
    # UNIDADE IV
    "Fundamentos da Visualização e Percepção|Explicar por que visualizar; Ordenar codificações por precisão; Reconhecer atributos pré-atentivos|Tabela ou gráfico; marcas e canais; precisão perceptiva; Gestalt|marca, canal, pré-atenção|Unidade II|Encontrar a loja problema em 3 segundos|Teste dos três segundos, em dupla|lab21_percepcao (experimento com a turma)|Lista U4, 1–3|Justificativa do canal visual escolhido|Anderson et al.; complementar",
    "Princípios de Design da Informação|Reduzir ruído; Construir hierarquia; Refazer um gráfico ruim|Proporção dado-tinta; hierarquia; alinhamento; títulos que afirmam|ruído, hierarquia, título-mensagem|Aula 21|Relatório mensal que ninguém lê|Crítica e redesenho em dupla|lab22_redesenho (ligar e desligar elementos)|Lista U4, 4–6|Antes e depois comentado|Complementar",
    "A Escolha do Gráfico|Mapear pergunta para gráfico; Eliminar escolhas inadequadas|Comparação, composição, distribuição, relação, evolução; tipo da variável|tarefa analítica|Aulas 2 e 21|Cinco perguntas do diretor comercial|Baralho pergunta × gráfico|lab23_seletor (mesmos dados, vários gráficos)|Lista U4, 7–9|Matriz pergunta–gráfico|Levine et al.; Doane e Seward",
    "Barras e Linhas|Comparar categorias; Mostrar evolução; Evitar distorção de eixo|Barras agrupadas e empilhadas; ordenação; linha; eixo zero; índice base 100; média móvel|base zero, tendência, sazonalidade|Aula 23|Receita das lojas ao longo de 24 meses|Eixo truncado: calcular a distorção|lab24_barras_linhas (eixo e média móvel)|Lista U4, 10–12|Par de gráficos sem distorção|Anderson et al.",
    "Histogramas e Distribuições|Comparar distribuições; Escolher classes e escala|Histograma, densidade, violino, acumulada; escala log|suavização, escala|Aulas 8 e 12|Ticket por categoria|Comparar três representações|lab25_distribuicoes|Lista U4, 13–14|Escolha de representação justificada|Doane e Seward",
    "Boxplots e Comparação entre Grupos|Ler e comparar boxplots; Reconhecer o que ele esconde|Boxplot agrupado; pontos sobrepostos; tamanho do grupo|mediana, IQR, bimodalidade|Aulas 10 e 25|Prazo de entrega por canal|Dois dados distintos, mesmo boxplot|lab26_boxplots|Lista U4, 15–16|Comparação de grupos com ressalvas|Tukey (1977)",
    "Dispersão e Mapas de Calor|Explorar relações; Tratar sobreposição; Ler matriz de correlação|Dispersão, bolhas, transparência; mapa de calor; escalas de cor|sobreposição, escala sequencial e divergente|Aula 13|Vendas por dia da semana e mês|Ler um mapa de calor|lab27_relacoes|Lista U4, 17–18|Padrão identificado e limitado|Manly e Alberto",
    "Cor, Acessibilidade e Gráficos Enganosos|Usar cor com função; Garantir acessibilidade; Detectar manipulação visual|Paletas; daltonismo; contraste; 3D, eixo duplo, recorte seletivo|cor semântica, integridade gráfica|Aulas 22 e 24|Slide de vendas com eixo cortado|Caça aos erros|lab28_cor_integridade (simulador)|Lista U4, 19–21; Desafio individual|Laudo de integridade gráfica|Complementar",
    "Storytelling com Dados|Estruturar narrativa; Destacar a mensagem; Terminar com decisão|Contexto, conflito, resolução; foco; anotação; público; IA como leitora crítica|mensagem central, público, chamada à ação|Aulas 21 a 28|Convencer a diretoria a mudar a promessa de prazo|Roteiro em três quadros|lab29_storytelling (gráfico anotado)|Lista U4, 22–23|Narrativa de 3 minutos|Becker; complementar",
    "Indicadores de Desempenho (KPIs)|Definir indicador completo; Diferenciar métrica e KPI; Antecipar efeitos perversos|Fórmula, meta, fonte, frequência, dono; antecedentes e resultantes; taxas × totais|KPI, meta, lei de Goodhart|Unidade II|Cinco KPIs da Rede Aroeira|Ficha de indicador|lab30_kpis (cartões e metas)|Lista U4, 24–25; Projeto, etapa 1|Fichas de KPI do projeto|Freund; complementar",
    "Design de Dashboards|Planejar layout por perguntas; Aplicar hierarquia e grade|Visão geral→filtro→detalhe; grade; densidade; protótipo em papel|layout, hierarquia, fluxo de leitura|Aulas 22 e 30|Painel da diretoria|Protótipo em papel testado por colega|lab31_layout (grade e conferente)|Lista U4, 26–27; Projeto, etapa 2|Protótipo validado|Complementar",
    "Dashboards no Data Studio (Looker Studio)|Conectar fontes; Criar campos calculados; Montar a primeira página|Modelo de dados; granularidade; campos calculados; atualização|granularidade, campo calculado|Aulas 6 e 31|Painel de entregas que não batia com a planilha|Montagem guiada (guias/guia_data_studio.md)|lab32_data_studio (preparar e conferir)|Projeto, etapa 3|Primeira página funcional|Complementar",
    "Filtros, Segmentação e Interatividade|Projetar filtros úteis; Evitar conclusões por recorte; Implementar em Streamlit|Filtro global e local; segmentação; detalhamento; estado; amostra pequena|segmento, detalhamento|Aulas 31 e 32|Recorte com 14 pedidos leva a decisão errada|Quando o filtro engana|lab33_filtros (e aba Analítico do app)|Lista U4, 28|Filtro com aviso de amostra pequena|Complementar",
    "Painéis por Público e Google AI Studio|Adaptar o painel ao público; Escrever comando verificável; Auditar resposta de IA|Executivo, analítico, operacional; alertas; Playground e Build; termos de uso e privacidade|público, alerta, auditoria de IA|Aulas 29 a 33|O mesmo dado para diretora e analista|Converter analítico em executivo e auditar texto de IA|lab34_paineis_ia (e guias/guia_google_ai_studio.md)|Lista U4, 29–30|Duas versões coerentes|Complementar",
    "Oficina do Projeto: Validar e Comunicar|Testar o painel com usuário; Corrigir por prioridade; Redigir conclusões responsáveis|Teste de uso; revisão por pares; incerteza e limitações|validação, revisão|Aulas 30 a 34|Projeto do grupo|Teste de 5 minutos entre grupos|lab35_validacao (gera o registro de validação)|Projeto, etapa 4|Registro de testes e correções|Todas da unidade",
    "Apresentação dos Projetos e Síntese|Defender decisões analíticas; Avaliar trabalho alheio com critérios; Sintetizar o percurso|Apresentações; arguição; síntese do ciclo analítico|integração|Todas|Projeto do grupo para a diretoria fictícia|Banca com rubrica|Dashboard final do grupo|AV3|AV3: projeto aplicado de dashboard|Todas da disciplina",
]
C = [
    "Objetivos de aprendizagem",
    "Conteúdo programático",
    "Conceitos fundamentais",
    "Conhecimentos prévios",
    "Exemplo empresarial",
    "Atividade prática",
    "Laboratório",
    "Exercícios",
    "Evidência de aprendizagem",
    "Referências",
]
# Módulos web previstos por aula (Fase 3). O link aparece quando web/modulos/NOME/index.html existir.
WEB = {3: "condicional", 4: "bayes", 5: "limpeza", 6: "atipicos", 7: "amostragem", 8: "histograma", 9: "centro", 10: "boxplot", 11: "dispersao", 12: "forma"}
WEB |= {13: "correlacao", 14: "minimos-quadrados", 15: "cobertura", 17: "residuos", 19: "logistica", 20: "corte", 21: "percepcao", 24: "eixo"}
WEB |= {28: "cor", 31: "layout", 33: "filtros"}
ROMANO = ["I", "II", "III", "IV"]


def unidade(i):
    return 1 if i <= 6 else 2 if i <= 12 else 3 if i <= 20 else 4


def campos(s):  # P(A|B) contém a barra separadora: protege antes de dividir
    return [x.replace("§", "|") for x in s.replace("(A|B)", "(A§B)").replace("(B|A)", "(B§A)").split("|")]


def barra(s):
    return s.replace("|", "\\|")


AULAS = [campos(a) for a in A]
assert len(AULAS) == 36 and all(len(a) == 11 for a in AULAS)


def cronograma():
    o = [
        "# Cronograma detalhado dos 36 encontros\n",
        "Encontros de 120 min. “Complementar” = obra a indicar na própria aula. Os capítulos devem ser conferidos na edição da Minha Biblioteca.\n",
    ]
    for i, a in enumerate(AULAS, 1):
        if i in (1, 7, 13, 21):
            o.append(f"\n# Unidade {U[unidade(i)]}\n")
        o.append(f"\n## Aula {i:02d} – {a[0]}\n")
        o += [f"- **{c}:** {v}" + ("" if v.endswith((".", "?")) else ".") for c, v in zip(C, a[1:])]
    return "\n".join(o) + "\n"


def matriz():
    m = [
        "# Matriz aula × conteúdo × slides × laboratório\n",
        "| Aula | Unid. | Conteúdo | Slides | Laboratório | Avaliação |",
        "|---:|:-:|---|---|---|---|",
    ]
    for i, a in enumerate(AULAS, 1):
        av, u = {12: "AV1", 20: "AV2", 36: "AV3"}.get(i, "formativa"), unidade(i)
        m.append(f"| {i} | {ROMANO[u - 1]} | {barra(a[0])} | `unidade_0{u}/aula_{i:02d}.tex` | {a[7]} | {av} |")
    return "\n".join(m) + "\n"


def objetivos():
    partes = [f"**Aula {i:02d} – {a[0]}**\n" + "\n".join("- " + x.strip() for x in a[1].split(";")) + "\n" for i, a in enumerate(AULAS, 1)]
    return "# Objetivos de aprendizagem por aula\n\n" + "\n".join(partes)


def arquivo(padrao):
    """Caminho relativo do primeiro arquivo que combina, ou None. Só se cria link para o que existe."""
    achado = next(iter(sorted(RAIZ.glob(padrao))), None)
    return achado and achado.relative_to(RAIZ).as_posix()


def materiais(i):
    return {
        "nota": arquivo(f"notas/aula_{i:02d}.md"),
        "notebook": arquivo(f"laboratorios/unidade_0{unidade(i)}/lab{i:02d}_*.ipynb"),
        "web": arquivo(f"web/modulos/{WEB[i]}/index.html") if i in WEB else None,
    }


def navegacao():
    """Tabela do README."""
    portal = json.loads((RAIZ / "site/config.json").read_text(encoding="utf-8"))["portal"]  # vazio: os links apontam para os arquivos
    linhas = ["| Aula | Unidade | Conteúdo | Slides | Nota de aula | Notebook | Laboratório web |", "|---|---|---|---|---|---|---|"]
    for i, a in enumerate(AULAS, 1):
        m = materiais(i)
        slide = f"slides/unidade_0{unidade(i)}/aula_{i:02d}.tex"
        pdf = f"[PDF]({portal}/slides/aula_{i:02d}.pdf) · " if portal else ""
        sl = f"{pdf}[fonte]({slide})" if (RAIZ / slide).is_file() else "em desenvolvimento"
        nota = f"[nota]({m['nota']})" if m["nota"] else "em desenvolvimento"
        nb = f"[{Path(m['notebook']).stem}]({m['notebook']})" if m["notebook"] else "— (banca)"
        web = f"[{WEB[i]}]({portal + '/' if portal else ''}{m['web']})" if m["web"] else "em desenvolvimento" if i in WEB else "—"
        linhas.append(f"| A{i:02d} | {ROMANO[unidade(i) - 1]} | {f"[{barra(a[0])}]({portal}/aulas/aula_{i:02d}.html)" if portal else barra(a[0])} | {sl} | {nota} | {nb} | {web} |")
    return "\n".join(linhas)


def entre_marcas(caminho, marca, conteudo):
    t = caminho.read_text(encoding="utf-8")
    inicio, fim = f"<!-- {marca}:inicio -->", f"<!-- {marca}:fim -->"
    return t[: t.index(inicio) + len(inicio)] + "\n" + conteudo + "\n" + t[t.index(fim) :]


def paginas_web():
    """Links de cada laboratório web e a lista de web/index.html."""
    saidas, itens = {}, []
    for i, nome in sorted(WEB.items()):
        m = materiais(i)
        if not m["web"]:
            continue
        links = [f'<a href="../../../{m["notebook"]}" download>Notebook da aula {i}</a>'] + (
            [f'<a href="../../../{m["nota"]}">Nota da aula {i}</a>'] if m["nota"] else []
        )
        pagina = RAIZ / m["web"]
        saidas[pagina] = entre_marcas(pagina, "links", f"<p>{' · '.join(links)}</p>")
        titulo = re.search(r"<h1>(.*?)</h1>", saidas[pagina]).group(1)
        itens.append(f'<li><span>Aula {i}</span><div><a href="modulos/{nome}/index.html">{titulo}</a><br>{AULAS[i - 1][0]}</div></li>')
    falta = len(WEB) - len(itens)
    resto = f"\n<p>Mais {falta} laboratórios estão em desenvolvimento.</p>" if falta else ""
    saidas[RAIZ / "web/index.html"] = entre_marcas(RAIZ / "web/index.html", "lista", '<ul class="lista">\n' + "\n".join(itens) + "\n</ul>" + resto)
    return saidas


def main():
    saidas = {
        P / "cronograma_36_aulas.md": cronograma(),
        P / "matriz_aulas_slides_laboratorios.md": matriz(),
        P / "objetivos_aprendizagem.md": objetivos(),
        RAIZ / "README.md": entre_marcas(RAIZ / "README.md", "navegacao", navegacao()),
        **paginas_web(),
    }
    velhos = [f.relative_to(RAIZ).as_posix() for f, t in saidas.items() if not f.exists() or f.read_text(encoding="utf-8") != t]
    if "--conferir" in sys.argv:
        print("desatualizados:", velhos or "nenhum")
        return int(bool(velhos))
    for f, t in saidas.items():
        f.write_text(t, encoding="utf-8")
    print("gravados:", velhos or "nada mudou")
    return 0


if __name__ == "__main__":
    sys.exit(main())
