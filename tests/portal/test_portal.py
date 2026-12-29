"""Gera o portal inteiro e confere links, conteúdo, segurança, celular e acessibilidade."""

import json
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

import gerar_portal as g
import pytest

RAIZ = Path(__file__).resolve().parents[2]
EXTERNOS = {"colab.research.google.com", "docs.cloud.google.com", "ai.google.dev"}


class Leitor(HTMLParser):
    def __init__(self, texto):
        super().__init__()
        self.links, self.ids, self.titulos, self.recursos = [], [], [], []
        self.feed(texto)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a":
            self.links.append(a["href"])
        if tag in ("script", "link", "img") and (a.get("src") or a.get("href")):
            self.recursos.append(a.get("src") or a["href"])
        if re.fullmatch(r"h[1-6]", tag):
            self.titulos.append(int(tag[1]))


@pytest.fixture(scope="session")
def portal(tmp_path_factory):
    return g.gerar(tmp_path_factory.mktemp("portal") / "p")


@pytest.fixture(scope="session")
def lidas(portal):
    return {f: Leitor(f.read_text(encoding="utf-8")) for f in portal.rglob("*.html")}


def test_paginas_previstas(portal):
    assert [f.name for f in sorted((portal / "aulas").iterdir())] == [f"aula_{i:02d}.html" for i in range(1, 37)]
    assert all((portal / d).is_file() for d, _ in g.MENU)
    assert not list(portal.rglob("*.md"))


def test_links_e_ancoras(portal, lidas):
    quebrados = []
    for f, p in lidas.items():
        for alvo in p.links + p.recursos:
            if alvo.startswith("data:"):
                continue
            if re.match(r"https?://", alvo):
                if alvo.split("/")[2] not in EXTERNOS:
                    quebrados.append(f"{f.name}: endereço externo não previsto: {alvo}")
                continue
            caminho, _, parte = unquote(alvo).partition("#")
            destino = (f.parent / caminho).resolve() if caminho else f
            if not destino.is_file() or portal.resolve() not in [*destino.resolve().parents]:
                quebrados.append(f"{f.relative_to(portal)} -> {alvo}")
            elif parte and parte not in lidas[portal / destino.relative_to(portal.resolve())].ids:
                quebrados.append(f"{f.relative_to(portal)} -> {alvo} (âncora)")
    assert quebrados == []


def test_nada_vem_de_fora(lidas):
    """Sem rastreadores, fontes ou scripts de terceiros carregados pela rede."""
    assert [r for p in lidas.values() for r in p.recursos if re.match(r"(https?:)?//", r)] == []


def test_estrutura_do_html(portal, lidas):
    for f, p in lidas.items():
        assert p.titulos.count(1) == 1, f
        assert all(b - a <= 1 for a, b in zip(p.titulos, p.titulos[1:])), (f, p.titulos)
        assert len(p.ids) == len(set(p.ids)), f
        assert not re.search(r"<th[^>]*>\s*</th>", f.read_text(encoding="utf-8")), f


def test_sobra_de_markdown(portal):
    """Marcas que sobraram na conversão: negrito, links ou cifrões de fórmula."""
    for f in [*portal.glob("*.html"), *(portal / "aulas").iterdir()]:
        t = re.sub(
            r'<(script|pre|code|span class="tex"|div class="tex bloco")[^>]*>.*?</(script|pre|code|span|div)>', "", f.read_text(encoding="utf-8"), flags=re.S
        )
        t = re.sub(r"<[^>]+>", "", t)
        assert not re.search(r"\*\*|\]\(|(?<!R)\$|\\\$|^#+ ", t, re.M), (f.name, re.search(r".{30}(\*\*|\]\(|(?<!R)\$).{20}", t))


@pytest.mark.parametrize("i", range(1, 37))
def test_pagina_da_aula(portal, i):
    t = (portal / f"aulas/aula_{i:02d}.html").read_text(encoding="utf-8")
    m = g.materiais(i)
    assert f"<h1>{g.titulo_aula(i)}</h1>" in t and g.titulo_aula(i).lower() == g.AULAS[i - 1][0].lower()
    for parte in (
        "Objetivos",
        "Conceitos",
        "Exemplo resolvido",
        "Interpretação para gestão",
        "Erros comuns",
        "Limites da análise",
        "Exercícios",
        "Leituras e apoio",
    ):
        assert re.search(rf"<h2[^>]*>{parte}", t), parte
    assert (Path(m["notebook"]).name in t) if m["notebook"] else ("banca do projeto" in t)
    assert not m["web"] or f"../{m['web']}" in t
    assert ("aguardam a autorização" in t) != (RAIZ / f"slides/pdf/aula_{i:02d}.pdf").is_file()
    # As questões da aula são as da lista, com a mesma numeração.
    lista = (RAIZ / f"atividades/lista_unidade_0{g.unidade(i)}.md").read_text(encoding="utf-8")
    trecho = re.search(rf"^## Aula {i}\b.*?\n(.*?)(?=^#|\Z)", lista, re.M | re.S)
    if trecho:
        n = re.findall(r"^(\d+)\. ●", trecho[1], re.M)
        ex = t[t.index('id="exercicios"') : t.index('id="leituras"')]
        assert ex.count('class="nivel"') == len(n) > 0 and (f'<ol start="{n[0]}">' in ex or n[0] == "1")


def test_todas_as_questoes_aparecem(portal):
    for u in g.UNIDADES:
        lista = (RAIZ / f"atividades/lista_unidade_0{u}.md").read_text(encoding="utf-8")
        total = len(re.findall(r"^\d+\. ●", lista, re.M))
        nas_aulas = sum(
            re.sub(r'.*id="exercicios"', "", (portal / f"aulas/aula_{i:02d}.html").read_text(encoding="utf-8"), flags=re.S).count('class="nivel"')
            for i in range(1, 37)
            if g.unidade(i) == u
        )
        assert nas_aulas == total


def test_numeros_do_inicio(portal):
    from calculos import valores

    v, t = valores(), (portal / "index.html").read_text(encoding="utf-8")
    for nome in ("linhas_bruto", "pedidos", "taxa_aplicativo", "taxa_site", "taxa_loja"):
        assert v[nome] in t, nome
    taxas = [float(x.replace(",", ".")) for x in re.findall(r"<strong>([\d,]+)%</strong>", t)]
    larguras = [float(x) for x in re.findall(r'class="barra" style="width:([\d.]+)%', t)]
    assert larguras == pytest.approx([100 * x / taxas[0] for x in taxas], abs=0.4)  # comprimento proporcional ao valor, a partir do zero


def test_link_sem_pagina_para_a_geracao():
    assert g.resolver("../datasets/pedidos.csv", "notas/aula_01.md", "aulas/aula_01.html") == "../datasets/pedidos.csv"
    for alvo in ("../avaliacoes/nao_existe.md", "../datasets/nao_existe.csv", "../README.md"):
        with pytest.raises(SystemExit):
            g.resolver(alvo, "notas/aula_01.md", "aulas/aula_01.html")


def test_nao_apaga_pasta_alheia(tmp_path):
    (tmp_path / "trabalho.docx").write_text("importante")
    with pytest.raises(SystemExit):
        g.gerar(tmp_path)
    assert (tmp_path / "trabalho.docx").exists()


def test_so_entra_o_que_esta_no_repositorio_publico(portal):
    """Todo arquivo copiado precisa ser igual a um arquivo versionado."""
    r = subprocess.run(["git", "-C", str(RAIZ), "ls-files"], capture_output=True, text=True)
    if r.returncode:
        pytest.skip("Fora de um repositório Git.")
    nomes = set(r.stdout.splitlines())
    copiados = [f.relative_to(portal).as_posix() for d in ("web", "datasets", "laboratorios") for f in (portal / d).rglob("*") if f.is_file()]
    assert [n for n in copiados if n not in nomes] == []


def test_colab_so_com_endereco(monkeypatch, portal):
    assert json.loads((RAIZ / "site/config.json").read_text(encoding="utf-8")).keys() == {"repositorio", "ramo"}
    monkeypatch.setattr(g, "config", lambda: {"repositorio": "", "ramo": "main"})
    assert "colab" not in g.cartao_notebook(1, "aulas/aula_01.html")
    monkeypatch.setattr(g, "config", lambda: {"repositorio": "fulano/curso", "ramo": "main"})
    assert "github/fulano/curso/blob/main/laboratorios/unidade_01/lab01_primeiro_contato.ipynb" in g.cartao_notebook(1, "aulas/aula_01.html")


# No navegador
AMOSTRA = [d for d, _ in g.MENU] + [
    "cronograma.html",
    "convencoes.html",
    "notacao.html",
    "guia_google_ai_studio.html",
    "guia_data_studio.html",
    "lista_unidade_4.html",
    "desafio.html",
]
AMOSTRA += [f"aulas/aula_{i:02d}.html" for i in range(1, 37)]


@pytest.fixture
def abrir(navegador, portal):
    paginas = []

    def f(nome, largura=1100):
        pg = navegador.new_page(viewport={"width": largura, "height": 900})
        erros = []
        pg.on("pageerror", lambda e: erros.append(str(e)))
        pg.on("requestfailed", lambda r: erros.append(r.url) if r.resource_type != "xhr" else None)  # o axe relê o CSS por xhr, que file:// não permite
        pg.goto((portal / nome).as_uri())
        paginas.append((pg, erros))
        return pg

    yield f
    for pg, erros in paginas:
        pg.close()
        assert erros == []


@pytest.mark.parametrize("nome", AMOSTRA)
def test_no_navegador(abrir, nome):
    """Celular sem corte lateral, fórmulas sem erro e nenhuma falha automática de acessibilidade."""
    from axe_playwright_python.sync_playwright import Axe

    for largura in (360, 1100):
        pg = abrir(nome, largura)
        pg.evaluate("document.fonts.ready")
        assert pg.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        assert pg.locator(".katex-error").count() == 0
        assert pg.locator(".tex").count() == pg.locator(".tex .katex").count()
        # O axe não lê MathML e acusa de vazio o cabeçalho que só tem fórmula. O vazio de verdade é visto em test_estrutura_do_html.
        regras = {"runOnly": ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "best-practice"], "rules": {"empty-table-header": {"enabled": False}}}
        v = Axe().run(pg, options=regras).response["violations"]
        assert [(x["id"], x["nodes"][0]["html"][:120]) for x in v] == []


def test_menu_no_celular(abrir):
    pg = abrir("aulas/aula_10.html", 375)
    link = pg.get_by_role("link", name="Exercícios", exact=True).first
    assert not link.is_visible()
    pg.click("#menu")
    assert pg.get_attribute("#menu", "aria-expanded") == "true" and link.is_visible()
    pg.keyboard.press("Escape")
    assert not link.is_visible() and pg.evaluate("document.activeElement.id") == "menu"


def test_busca(abrir):
    pg = abrir("aulas.html")
    for termo, aulas in (("mediana", {9, 26}), ("DALTONISMO", {28}), ("regressao multipla", {16})):
        pg.fill("#q", termo)
        achadas = {int(x) for x in pg.locator("[data-busca]:visible > span").all_text_contents()}
        assert aulas <= achadas and len(achadas) < 8, (termo, achadas)
        assert str(len(achadas)) in pg.text_content("#achados")
    pg.fill("#q", "xyz")
    assert "Nenhuma aula" in pg.text_content("#achados") and pg.locator(".grupo:visible").count() == 0
    pg.fill("#q", "")
    assert pg.locator("[data-busca]:visible").count() == 36


def test_do_inicio_ao_laboratorio_e_de_volta(abrir):
    pg = abrir("index.html")
    pg.click("text=Começar pela aula 1")
    for _ in range(2):
        pg.click("a[rel=next]")
    pg.click("aside .principal")
    assert pg.text_content("h1") == "Qual é o denominador?"
    pg.click("header >> text=Aula 3")
    assert pg.text_content("h1").startswith("Probabilidade I")


def test_sem_javascript(navegador, portal):
    c = navegador.new_context(java_script_enabled=False, viewport={"width": 375, "height": 800})
    pg = c.new_page()
    pg.goto((portal / "aulas.html").as_uri())
    assert pg.get_by_role("link", name="Exercícios", exact=True).is_visible() and pg.locator("#q").is_hidden()
    c.close()
