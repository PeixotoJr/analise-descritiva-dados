"""Gera o portal da disciplina a partir das notas, das listas, dos guias e do planejamento. Nada é escrito à mão duas vezes.

Uso: python scripts/gerar_portal.py [PASTA] [--exigir-slides]     padrão: build/portal

Os slides entram em PDF se scripts/compilar.sh já os tiver gerado em build/pdf. Com --exigir-slides, a falta de um deles é erro.

Abra PASTA/index.html com dois cliques ou publique a pasta inteira no GitHub Pages. Se o texto original citar um arquivo que não
entra no portal, a geração para. Ao final, cada arquivo passa pela trava de publicação.
O endereço do repositório fica em site/config.json. Enquanto estiver vazio, o portal não mostra links para o Colab nem para o GitHub.
"""

import html
import json
import os
import re
import shutil
import sys
import unicodedata
from functools import cache
from pathlib import Path

import pandas as pd
from gerar_planejamento import AULAS, RAIZ, ROMANO, WEB, materiais, unidade
from markdown_it import MarkdownIt
from mdit_py_plugins.dollarmath import dollarmath_plugin
from verificar_publicacao import examinar

TITULO = "Análise Descritiva de Dados"
SUBTITULO = "Do dado bruto à decisão: preparar, descrever, relacionar e comunicar."
UNIDADES = {1: "Natureza e pré-processamento", 2: "Modelagem estatística", 3: "Regressão", 4: "Visualização e dashboards"}
MENU = [
    ("index.html", "Início"),
    ("plano.html", "Plano de ensino"),
    ("aulas.html", "Aulas"),
    ("notebooks.html", "Notebooks"),
    ("web/index.html", "Laboratórios web"),
    ("dados.html", "Dados"),
    ("guias.html", "Guias"),
    ("exercicios.html", "Exercícios"),
    ("projeto.html", "Projeto final"),
    ("referencias.html", "Referências"),
]
# Arquivo do repositório -> página do portal. Os demais só podem ser citados se forem copiados inteiros.
PAGINAS = {
    "planejamento/plano_geral.md": "plano.html",
    "planejamento/cronograma_36_aulas.md": "cronograma.html",
    "planejamento/matriz_avaliacao.md": "plano.html",
    "docs/notacao.md": "notacao.html",
    "docs/convencoes-de-calculo.md": "convencoes.html",
    "docs/dicionario-de-dados.md": "dados.html",
    "guias/guia_data_studio.md": "guia_data_studio.html",
    "guias/guia_google_ai_studio.md": "guia_google_ai_studio.html",
    "avaliacoes/projeto_dashboard.md": "projeto.html",
    "avaliacoes/desafio_integridade_grafica.md": "desafio.html",
    **{f"notas/aula_{i:02d}.md": f"aulas/aula_{i:02d}.html" for i in range(1, 37)},
    **{f"atividades/lista_unidade_0{u}.md": f"lista_unidade_{u}.html" for u in UNIDADES},
    **{f"referencias/bibliografia_unidade_0{u}.md": f"referencias.html#unidade-{u}" for u in UNIDADES},
}
COPIADOS = ("web/", "datasets/", "laboratorios/")
NIVEIS = {1: "básico", 2: "aplicação", 3: "desafio"}


def config():
    return json.loads((RAIZ / "site/config.json").read_text(encoding="utf-8"))


def ler(caminho):
    return (RAIZ / caminho).read_text(encoding="utf-8")


def limpo(texto):
    """Texto sem marcas, para atributos e índices."""
    return re.sub(r"<[^>]+>", "", texto).strip()


def ancora(texto):
    t = unicodedata.normalize("NFKD", html.unescape(limpo(texto)).lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-") or "secao"


def ligar(destino, pagina):
    """Caminho relativo de uma página do portal até outra."""
    alvo, _, parte = destino.partition("#")
    return os.path.relpath(alvo, os.path.dirname(pagina) or ".").replace(os.sep, "/") + (f"#{parte}" if parte else "")


def resolver(href, origem, pagina):
    """Troca o link escrito no repositório pelo link do portal, ou para a geração."""
    if re.match(r"https?:|#", href):
        return href
    caminho, _, parte = href.partition("#")
    alvo = os.path.normpath(os.path.join(os.path.dirname(origem), caminho)).replace(os.sep, "/")
    if alvo in PAGINAS:
        return ligar(PAGINAS[alvo] + (f"#{parte}" if parte and "#" not in PAGINAS[alvo] else ""), pagina)
    if alvo.startswith(COPIADOS) and (RAIZ / alvo).is_file():
        return ligar(alvo, pagina)
    raise SystemExit(f"{origem}: o link {href} não tem página no portal.")


@cache
def conversor():
    md = MarkdownIt("commonmark", {"html": False, "breaks": True}).enable("table")
    dollarmath_plugin(md, allow_space=False, allow_digits=True, renderer=lambda c, o: html.escape(c))
    md.add_render_rule("math_inline", lambda s, t, i, o, e: f'<span class="tex">{html.escape(t[i].content)}</span>')
    md.add_render_rule("math_block", lambda s, t, i, o, e: f'<div class="tex bloco">{html.escape(t[i].content.strip())}</div>\n')
    return md


def converter(texto, origem, pagina, nivel=2):
    """Markdown -> HTML, com links do portal, âncoras e títulos a partir de h<nivel>. Devolve (html, [(id, título)])."""
    md, sumario, usados = conversor(), [], set()
    tokens = md.parse(texto)
    menor = min((int(t.tag[1]) for t in tokens if t.type == "heading_open"), default=nivel)
    for i, t in enumerate(tokens):
        if t.type in ("heading_open", "heading_close"):
            t.tag = f"h{min(6, int(t.tag[1]) - menor + nivel)}"
        if t.type == "heading_open":
            rotulo = limpo(md.renderer.render(tokens[i + 1].children, md.options, {}))
            base = ancora(rotulo)
            nome = next(n for n in (base, *(f"{base}-{k}" for k in range(2, 99))) if n not in usados)
            usados.add(nome)
            t.attrSet("id", nome)
            if t.tag == f"h{nivel}":
                sumario.append((nome, rotulo))
        for filho in t.children or []:
            if filho.type == "link_open":
                filho.attrSet("href", resolver(filho.attrGet("href"), origem, pagina))
    h = md.renderer.render(tokens, md.options, {})
    h = h.replace("<table>", '<div class="rolar" role="group" aria-label="Tabela" tabindex="0"><table>').replace("</table>", "</table></div>")
    h = re.sub(r"<th([^>]*)></th>", r"<td\1></td>", h)  # canto vazio de tabela não é cabeçalho
    h = h.replace("→", "→<wbr>")
    h = re.sub(r"(●{1,3}) ", lambda m: f'<span class="nivel"><span aria-hidden="true">{m[1]}</span><span class="so-leitor">({NIVEIS[len(m[1])]})</span></span> ', h)
    h = re.sub(r"R\$ (?=\d)", "R$\u00a0", h)  # o valor não se separa do cifrão na quebra de linha
    return h, sumario


def sem_titulo(texto):
    """Separa o primeiro título (# ...) do restante."""
    titulo, _, resto = texto.partition("\n")
    return titulo.removeprefix("# ").strip(), resto


def secoes(texto):
    """{título: conteúdo} das seções de nível 2. O que vem antes da primeira fica em ''."""
    p = re.split(r"^## (.+)$", texto, flags=re.M)
    return {"": p[0], **dict(zip(p[1::2], p[2::2], strict=True))}


def moldura(pagina, titulo, corpo, trilha=(), extra=""):
    """Página completa: cabeçalho, menu, conteúdo e rodapé."""
    r = lambda d: ligar(d, pagina)  # noqa: E731
    atual = "aulas.html" if pagina.startswith("aulas/") else {"cronograma.html": "plano.html", "notacao.html": "plano.html", "convencoes.html": "plano.html"}.get(pagina, pagina)
    atual = "guias.html" if pagina.startswith("guia_") else "exercicios.html" if pagina.startswith(("lista_", "desafio")) else atual
    menu = "".join(f'<li><a href="{r(d)}"{" aria-current=" + chr(34) + "page" + chr(34) if d == atual else ""}>{n}</a></li>' for d, n in MENU)
    caminho = " · ".join([f'<a href="{r(d)}">{n}</a>' if d else n for d, n in trilha])
    formulas = 'class="tex' in corpo
    marca = '<span class="marca">UNIFOR</span>' if pagina == "index.html" else f'<a class="marca" href="{r("index.html")}">{TITULO}</a>'
    kt = f'<link rel="stylesheet" href="{r("web/nucleo/katex/katex.min.css")}">\n' if formulas else ""
    js = f'<script src="{r("web/nucleo/katex/katex.min.js")}"></script>\n' if formulas else ""
    nome = TITULO if pagina == "index.html" else f"{limpo(titulo)} – {TITULO}"
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{nome}</title>
<link rel="icon" href="data:,">
{kt}<link rel="stylesheet" href="{r("web/nucleo/estilo.css")}">
<link rel="stylesheet" href="{r("portal.css")}">
</head>
<body>
<a class="pular" href="#conteudo">Ir para o conteúdo</a>
<header class="topo"><div>
<nav aria-label="Principal">{marca}<button type="button" id="menu" aria-expanded="false" aria-controls="lista-menu">Menu</button><ul id="lista-menu">{menu}</ul></nav>
{f'<p class="trilha">{caminho}</p>' if caminho else ""}
<h1>{titulo}</h1>
{extra}</div></header>
<main id="conteudo">
{corpo}
</main>
<footer><div><p>UNIFOR · Prof. Me. Júlio Peixoto da Silva Júnior</p>
<p>A Rede Aroeira é uma empresa fictícia, e seus dados são sintéticos. Este portal não coleta dados nem usa rastreadores.</p>
<p>Material sob <a rel="license" href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br">CC BY-NC-SA 4.0</a> e código sob licença MIT. A marca da UNIFOR, o template dos slides, de Maurício Moreira Neto, e o KaTeX são de terceiros e não entram nessas licenças.</p></div></footer>
{js}<script src="{r("portal.js")}"></script>
</body>
</html>
"""


def cartao_notebook(i, pagina):
    """Links do notebook da aula, ou None."""
    nb = materiais(i)["notebook"]
    if not nb:
        return None
    c = config()
    colab = f'<a href="https://colab.research.google.com/github/{c["repositorio"]}/blob/{c["ramo"]}/{nb}">Abrir no Colab</a> ou ' if c["repositorio"] else ""
    return f'{colab}<a href="{ligar(nb, pagina)}" download>{"baixar" if colab else "Baixar"} {Path(nb).stem}</a>'


def titulo_aula(i):
    """O título da nota: o mesmo do planejamento, em caixa de frase."""
    return sem_titulo(ler(f"notas/aula_{i:02d}.md"))[0].split(" – ", 1)[1]


def objetivo_notebook(i):
    nb = json.loads(ler(materiais(i)["notebook"]))
    return re.search(r"\*\*Objetivo:\*\* (.+)", "".join(nb["cells"][0]["source"]))[1]


def titulo_web(i):
    return re.search(r"<h1>(.*?)</h1>", ler(materiais(i)["web"]))[1]


def questoes(i):
    """Exercícios da aula, copiados da lista da unidade, e o texto comum do início da lista."""
    arq = f"atividades/lista_unidade_0{unidade(i)}.md"
    s = secoes(re.sub(r"^# Parte .+$", "", ler(arq), flags=re.M))
    achado = next((c for t, c in s.items() if re.match(rf"Aula {i}\b", t)), None)
    return arq, achado and achado.split("\n**Projeto final:**")[0].strip()


def pdf_dos_slides(i):
    """Os PDFs não ficam no Git: scripts/compilar.sh os grava aqui."""
    return RAIZ / f"build/pdf/aula_{i:02d}.pdf"


def pagina_aula(i):
    pagina, u, origem = f"aulas/aula_{i:02d}.html", unidade(i), f"notas/aula_{i:02d}.md"
    partes = secoes(sem_titulo(ler(origem))[1])
    fim = partes.pop("Continue")
    corpo, sumario = converter(partes.pop("") + "".join(f"## {t}\n{c}" for t, c in partes.items()), origem, pagina)

    arq, ex = questoes(i)
    lista = ligar(PAGINAS[arq], pagina)
    if ex:
        h, _ = converter(ex, arq, pagina, 3)
        corpo += f'<h2 id="exercicios">Exercícios</h2>\n<p>Da <a href="{lista}">lista da Unidade {ROMANO[u - 1]}</a>. Mostre as contas e interprete cada resultado em uma frase.</p>\n{h}'
    else:
        corpo += f'<h2 id="exercicios">Exercícios</h2>\n<p>Esta aula não tem questões na lista. O trabalho é no <a href="{ligar("projeto.html", pagina)}">projeto final</a>.</p>\n'
    apoio = "\n".join(x for x in fim.strip().splitlines() if not re.match(r"- (Laboratório web|Notebook|Exercícios|Próxima|Volta|Projeto: )", x))
    corpo += f'<h2 id="leituras">Leituras e apoio</h2>\n{converter(apoio, origem, pagina)[0]}'
    sumario += [("exercicios", "Exercícios"), ("leituras", "Leituras e apoio")]

    m, itens = materiais(i), []
    if m["web"]:
        itens.append(("Laboratório web", f'<a class="principal" href="{ligar(m["web"], pagina)}">{titulo_web(i)}</a>'))
    itens.append(("Notebook", cartao_notebook(i, pagina) or "Não há: a aula é a banca do projeto."))
    pdf = f"slides/aula_{i:02d}.pdf"
    itens.append(("Slides", f'<a href="{ligar(pdf, pagina)}">Slides em PDF</a>' if pdf_dos_slides(i).is_file() else "O PDF não foi gerado nesta cópia do portal."))
    mat = "".join(f"<dt>{t}</dt><dd>{v}</dd>" for t, v in itens)
    ind = "".join(f'<li><a href="#{a}">{html.escape(html.unescape(t))}</a></li>' for a, t in sumario)
    vizinhas = [(i - 1, "Aula anterior", "prev"), (i + 1, "Próxima aula", "next")]
    passos = "".join(f'<a rel="{rel}" href="aula_{k:02d}.html"><span>{r}</span>{k}. {titulo_aula(k)}</a>' for k, r, rel in vizinhas if 1 <= k <= 36)
    corpo = f"""<div class="aula">
<aside aria-label="Materiais e sumário"><h2>Materiais da aula</h2><dl>{mat}</dl><nav aria-label="Nesta página"><h2>Nesta página</h2><ol>{ind}</ol></nav></aside>
<article class="prosa">
{corpo}</article>
</div>
<nav class="passos" aria-label="Aulas vizinhas">{passos}</nav>"""
    trilha = [("aulas.html", "Aulas"), ("aulas.html#unidade-" + str(u), f"Unidade {ROMANO[u - 1]}"), ("", f"Aula {i}")]
    return pagina, moldura(pagina, titulo_aula(i), corpo, trilha)


def itens_aulas(u, pagina, detalhe):
    o = []
    for i in (k for k in range(1, 37) if unidade(k) == u):
        a = AULAS[i - 1]
        busca = f' data-busca="{html.escape(" ".join([a[0], a[1], a[2], a[3], a[5], titulo_web(i) if i in WEB else ""]))}"' if detalhe else ""
        d = f"<p>{html.escape(a[2]).replace('→', '→<wbr>')}.</p>" if detalhe else ""
        web = f'<p class="com-web"><a href="{ligar(materiais(i)["web"], pagina)}">Laboratório: {titulo_web(i)}</a></p>' if detalhe and i in WEB else ""
        o.append(f'<li{busca}><span aria-hidden="true">{i}</span><div><a href="{ligar(f"aulas/aula_{i:02d}.html", pagina)}">{titulo_aula(i)}</a>{d}{web}</div></li>')
    return f'<ol class="aulas{"" if detalhe else " curta"}">{"".join(o)}</ol>'


def caso():
    """Os números da pergunta que atravessa o curso, calculados das bases."""
    from_csv = lambda n: pd.read_csv(RAIZ / "datasets" / n)  # noqa: E731
    p, c, b = from_csv("pedidos.csv"), from_csv("clientes.csv"), from_csv("pedidos_bruto.csv")
    g = p.groupby("canal")["atrasou"].agg(["sum", "size"])
    med = p.groupby("canal")["prazo_entrega_dias"].median()
    teve = c.set_index("id_cliente")["cancelou"].groupby(p.groupby("id_cliente")["atrasou"].max()).mean()
    assert med["Site"] == med["Aplicativo"]
    n = lambda v, k=0: f"{v:,.{k}f}".replace(",", "_").replace(".", ",").replace("_", ".")  # noqa: E731
    return {
        "bruto": n(len(b)),
        "limpo": n(len(p)),
        "dias": n(med["Site"]),
        "dias_loja": n(med["Loja"]),
        "com": n(100 * teve[1], 1),
        "sem": n(100 * teve[0], 1),
        "canais": [(k, int(g.loc[k, "sum"]), int(g.loc[k, "size"]), n(100 * g.loc[k, "sum"] / g.loc[k, "size"], 1)) for k in ("Aplicativo", "Site", "Loja")],
    }


def inicio():
    k = caso()
    app, site = k["canais"][0], k["canais"][1]
    maior = max(a / b for _, a, b, _ in k["canais"])
    barras = "".join(
        f'<div><dt>{c}</dt><dd><span class="trilho"><span class="barra" style="width:{100 * a / b / maior:.2f}%"></span></span><span class="valor"><strong>{t}%</strong> <small>{a} de {f"{b:,}".replace(",", ".")}</small></span></dd></div>' for c, a, b, t in k["canais"]
    )
    hero = f"""<p class="sub-titulo">{SUBTITULO}</p>
<p class="acoes"><a class="botao" href="aulas/aula_01.html">Começar pela aula 1</a><a href="web/index.html">Experimentar um laboratório</a></p>
"""
    textos = {
        1: ("Preparar", f"O arquivo tem {k['bruto']} linhas, mas só {k['limpo']} pedidos. O resto é repetição. Antes de contar atrasos, é preciso confiar na base."),
        2: ("Descrever", f"Site e aplicativo entregam com a mesma mediana: {k['dias']} dias. Na loja, são {k['dias_loja']}. O prazo praticado não explica a diferença entre os dois."),
        3: ("Relacionar", f"Entre os clientes que sofreram atraso, {k['com']}% cancelaram; entre os demais, {k['sem']}%. A diferença cabe no acaso. Associação já seria pouco, e aqui nem ela aparece."),
        4: ("Comunicar", f"O aplicativo atrasa {app[3]}% dos pedidos, e o site, {site[3]}%. Falta contar isso a quem decide, com o limite à vista e um pedido claro."),
    }
    blocos = "".join(
        f'<section class="etapa" aria-labelledby="u{u}"><div><p class="unid">Unidade {ROMANO[u - 1]} · {UNIDADES[u]}</p><h2 id="u{u}">{v}</h2><p>{t}</p></div>{itens_aulas(u, "index.html", False)}</section>'
        for u, (v, t) in textos.items()
    )
    corpo = f"""<section class="pergunta" aria-labelledby="pergunta"><div><h2 id="pergunta">O que fazer com os atrasos?</h2>
<p>Esta pergunta da Rede Aroeira, uma empresa fictícia, atravessa o curso inteiro. Cada unidade descarta uma explicação e chega mais perto de uma decisão.</p></div>
<figure><figcaption>Pedidos atrasados, % do canal, 2025 (dados sintéticos)</figcaption><dl class="barras">{barras}</dl></figure></section>
{blocos}
<h2>Como usar este portal</h2>
<ul class="prosa">
<li>Cada <a href="aulas.html">aula</a> reúne slides, nota, laboratório, notebook e exercícios.</li>
<li>Os <a href="web/index.html">{len(WEB)} laboratórios web</a> abrem no celular, sem instalação e sem conta.</li>
<li>Os <a href="notebooks.html">notebooks</a> usam Python, no Google Colab ou no seu computador.</li>
<li>O <a href="projeto.html">projeto final</a> é um dashboard, feito em grupo a partir da aula 30.</li>
</ul>"""
    return moldura("index.html", TITULO, corpo, extra=hero)


def lista_aulas():
    partes = "".join(f'<section class="grupo"><h2 id="unidade-{u}">Unidade {ROMANO[u - 1]} – {n}</h2>{itens_aulas(u, "aulas.html", True)}</section>' for u, n in UNIDADES.items())
    busca = '<div class="busca" hidden><label for="q">Procurar um assunto</label><input type="search" id="q" autocomplete="off" placeholder="Ex.: mediana, VIF, daltonismo"><p id="achados" role="status"></p></div>'
    return moldura("aulas.html", "Aulas", f'<p class="abre">São 36 encontros de duas horas, em quatro unidades.</p>\n{busca}\n{partes}')


def notebooks():
    linhas = ""
    for u, n in UNIDADES.items():
        itens = "".join(
            f'<li><span>Aula {i}</span><div><a href="aulas/aula_{i:02d}.html">{titulo_aula(i)}</a><p>{html.escape(objetivo_notebook(i)[:1].upper() + objetivo_notebook(i)[1:])}</p><p>{cartao_notebook(i, "notebooks.html")}</p></div></li>'
            for i in range(1, 37)
            if unidade(i) == u and materiais(i)["notebook"]
        )
        linhas += f'<h2 id="unidade-{u}">Unidade {ROMANO[u - 1]} – {n}</h2><ul class="lista">{itens}</ul>'
    apps = "".join(f'<li><a href="{a}" download>{Path(a).name}</a>: {t}.</li>' for a, t in (("laboratorios/unidade_01/app_unidade_01.py", "do dado bruto à decisão"), ("laboratorios/unidade_04/app_painel_aroeira.py", "painel executivo, analítico e operacional")))
    if config()["repositorio"]:
        passos = "<p>Clique em <strong>Abrir no Colab</strong>, ao lado de cada notebook, e execute as células em ordem. É preciso ter uma conta Google. As bases são lidas direto do repositório.</p>"
    else:
        passos = '<ol><li>Baixe o notebook da aula.</li><li>Abra <a href="https://colab.research.google.com">colab.research.google.com</a>, com uma conta Google, e use <em>Arquivo &gt; Fazer upload de notebook</em>.</li><li>Execute as células em ordem. Quando pedir, envie o arquivo CSV, que está em <a href="dados.html">Dados</a>.</li></ol>'
    corpo = f"""<div class="prosa"><p class="abre">São 35 notebooks em Python, com controles para mexer nos dados. A aula 36 é a banca e não tem notebook.</p>
<h2>No Google Colab, sem instalar nada</h2>
{passos}
<h2>No seu computador</h2><p>Com Python 3.12 ou superior, instale as bibliotecas de <a href="requirements.txt" download>requirements.txt</a> e abra o notebook no Jupyter.</p>
<h2>Aplicativos em Streamlit</h2><ul>{apps}</ul><p>Eles leem as bases em uma pasta chamada <code>datasets</code>, no mesmo lugar em que estão no repositório.</p></div>
{linhas}"""
    return moldura("notebooks.html", "Notebooks", corpo)


def dados():
    _, texto = sem_titulo(ler("docs/dicionario-de-dados.md"))
    h, _ = converter(texto, "docs/dicionario-de-dados.md", "dados.html")
    linhas = ""
    for f in sorted((RAIZ / "datasets").rglob("*.csv")):
        rel, d = f.relative_to(RAIZ).as_posix(), pd.read_csv(f)
        linhas += f'<tr><td><a href="{rel}" download>{f.name}</a></td><td class="n">{len(d):,}</td><td class="n">{d.shape[1]}</td><td class="n">{f.stat().st_size / 1024:.0f} KB</td></tr>'.replace(",", ".")
    tab = f'<div class="rolar" role="group" aria-label="Arquivos" tabindex="0"><table><thead><tr><th scope="col">Arquivo</th><th scope="col" class="n">Linhas</th><th scope="col" class="n">Colunas</th><th scope="col" class="n">Tamanho</th></tr></thead><tbody>{linhas}</tbody></table></div>'
    return moldura("dados.html", "Dados", f'<div class="prosa"><h2 id="baixar">Baixar</h2>{tab}<h2 id="dicionario">Dicionário</h2>{h.replace("<h2", "<h3").replace("</h2>", "</h3>")}</div>')


def cartoes(itens):
    return '<ul class="lista larga">' + "".join(f'<li><span>{q}</span><div><a href="{d}">{t}</a><br>{r}</div></li>' for q, d, t, r in itens) + "</ul>"


def de_markdown(origem, titulo=None, trilha=(), antes=""):
    pagina = PAGINAS[origem]
    t, texto = sem_titulo(ler(origem))
    h, _ = converter(texto, origem, pagina)
    return pagina, moldura(pagina, titulo or t, f'<div class="prosa">{antes}{h}</div>', trilha)


def paginas():
    """{caminho no portal: html} de todas as páginas geradas."""
    s = {"index.html": inicio(), "aulas.html": lista_aulas(), "notebooks.html": notebooks(), "dados.html": dados()}
    s |= dict(pagina_aula(i) for i in range(1, 37))
    pl, av = (converter(sem_titulo(ler(f"planejamento/{n}.md"))[1], f"planejamento/{n}.md", "plano.html")[0] for n in ("plano_geral", "matriz_avaliacao"))
    links = '<h2>Para consultar</h2><ul><li><a href="cronograma.html">Cronograma dos 36 encontros</a></li><li><a href="notacao.html">Notação</a></li><li><a href="convencoes.html">Convenções de cálculo</a></li></ul>'
    s["plano.html"] = moldura("plano.html", "Plano de ensino", f'<div class="prosa">{pl}<h2 id="avaliacao">Avaliação</h2>{av}{links}</div>')
    plano = [("plano.html", "Plano de ensino")]
    s |= dict([de_markdown("planejamento/cronograma_36_aulas.md", None, plano), de_markdown("docs/notacao.md", None, plano), de_markdown("docs/convencoes-de-calculo.md", None, plano)])
    guias = [("guias.html", "Guias")]
    s |= dict([de_markdown("guias/guia_data_studio.md", None, guias), de_markdown("guias/guia_google_ai_studio.md", None, guias)])
    s["guias.html"] = moldura(
        "guias.html",
        "Guias",
        '<p class="abre">Dois roteiros escritos a partir da documentação oficial. As telas podem ter mudado.</p>'
        + cartoes(
            [
                ("Aula 32", "guia_data_studio.html", "Data Studio", "O antigo Looker Studio: conectar os dados, montar a primeira página e conferir os números."),
                ("Aula 34", "guia_google_ai_studio.html", "Google AI Studio", "Pedir, auditar e registrar o uso de IA. Só para maiores de 18 anos."),
            ]
        ),
    )
    ex, faixa = [("exercicios.html", "Exercícios")], {1: "1 a 6", 2: "7 a 12", 3: "13 a 20", 4: "21 a 34"}
    s |= dict([de_markdown(f"atividades/lista_unidade_0{u}.md", None, ex) for u in UNIDADES] + [de_markdown("avaliacoes/desafio_integridade_grafica.md", None, ex)])
    s["exercicios.html"] = moldura(
        "exercicios.html",
        "Exercícios",
        '<p class="abre">Uma lista por unidade, com questões de nível básico, de aplicação e de desafio. Os gabaritos ficam com o professor.</p>'
        + cartoes(
            [(f"Aulas {faixa[u]}", f"lista_unidade_{u}.html", f"Lista da Unidade {ROMANO[u - 1]}", n) for u, n in UNIDADES.items()]
            + [("Aula 28", "desafio.html", "Desafio: laudo de integridade gráfica", "Individual. Escolha um gráfico público, aponte os problemas e redesenhe.")]
        ),
    )
    s |= dict([de_markdown("avaliacoes/projeto_dashboard.md")])
    refs = "".join(
        f'<section><h2 id="unidade-{u}">Unidade {ROMANO[u - 1]} – {n}</h2>{converter(sem_titulo(ler(f"referencias/bibliografia_unidade_0{u}.md"))[1], f"referencias/bibliografia_unidade_0{u}.md", "referencias.html", 3)[0]}</section>'
        for u, n in UNIDADES.items()
    )
    s["referencias.html"] = moldura("referencias.html", "Referências", f'<div class="prosa">{refs}</div>')
    return s


def integrar_web(saida):
    """Liga os laboratórios às páginas do portal: no repositório, eles apontam para os arquivos .md."""
    f = saida / "web/index.html"
    corpo = re.search(r"<main>(.*)</main>", f.read_text(encoding="utf-8"), re.S)[1]
    for i in WEB:
        corpo = corpo.replace(f"<br>{AULAS[i - 1][0]}</div>", f"<br>{titulo_aula(i)}</div>")
    f.write_text(moldura("web/index.html", "Laboratórios web", corpo), encoding="utf-8")
    for i, nome in WEB.items():
        f = saida / f"web/modulos/{nome}/index.html"
        t = f.read_text(encoding="utf-8")
        for a, b in (
            (f"<p>{TITULO} · ", f'<p><a href="../../../index.html">{TITULO}</a> · '),
            (f"Laboratórios web</a> · Aula {i}</p>", f'Laboratórios web</a> · <a href="../../../aulas/aula_{i:02d}.html">Aula {i}</a></p>'),
            (f"../../../notas/aula_{i:02d}.md", f"../../../aulas/aula_{i:02d}.html"),
        ):
            assert t.count(a) == 1, (nome, a)
            t = t.replace(a, b)
        f.write_text(t, encoding="utf-8")


def gerar(saida, exigir_slides=False):
    """Grava o portal em `saida`, que precisa não existir ou ter sido criada por este script."""
    saida, marca = Path(saida), ".nojekyll"  # o arquivo também avisa ao GitHub Pages que não há nada a processar
    if saida.exists() and any(saida.iterdir()):
        if not ((saida / marca).exists() and (saida / "portal.css").exists()):
            raise SystemExit(f"{saida} não está vazia e não parece ser um portal gerado. Escolha outra pasta.")
        shutil.rmtree(saida)
    shutil.copytree(RAIZ / "web", saida / "web")
    for f in [*(RAIZ / "datasets").rglob("*.csv"), *(RAIZ / "laboratorios").glob("unidade_0?/lab??_*.ipynb"), *(RAIZ / "laboratorios").glob("unidade_0?/app_*.py")]:
        destino = saida / f.relative_to(RAIZ)
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(f, destino)
    for n in ("site/portal.css", "site/portal.js", "requirements.txt"):
        shutil.copyfile(RAIZ / n, saida / Path(n).name)
    pdfs = [pdf_dos_slides(i) for i in range(1, 37) if pdf_dos_slides(i).is_file()]
    if exigir_slides and len(pdfs) < 36:
        raise SystemExit(f"Há {len(pdfs)} de 36 PDFs em build/pdf. Rode scripts/compilar.sh.")
    for f in pdfs:
        (saida / "slides").mkdir(exist_ok=True)
        shutil.copyfile(f, saida / "slides" / f.name)
    (saida / marca).touch()
    for nome, t in paginas().items():
        (saida / nome).parent.mkdir(exist_ok=True)
        (saida / nome).write_text(t, encoding="utf-8")
    integrar_web(saida)
    problemas = [x for f in saida.rglob("*") if f.is_file() for x in examinar(f.relative_to(saida).as_posix(), f.read_bytes())]
    if problemas:
        raise SystemExit("A trava de publicação achou problemas no portal:\n" + "\n".join(problemas))
    return saida


if __name__ == "__main__":
    destino = next((a for a in sys.argv[1:] if not a.startswith("-")), RAIZ / "build/portal")
    pasta = gerar(destino, exigir_slides="--exigir-slides" in sys.argv)
    print(f"portal em {pasta}: {len(list(pasta.rglob('*.html')))} páginas")
