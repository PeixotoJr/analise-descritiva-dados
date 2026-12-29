"""Cada laboratório abre, reage a todos os controles, reinicia, cabe no celular e passa na verificação de acessibilidade."""

import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from analise import descritiva
from calculos import br
from scipy import stats

RAIZ = Path(__file__).resolve().parents[2]
MODULOS = sorted(p.parent.name for p in (RAIZ / "web/modulos").glob("*/index.html"))


@pytest.fixture
def abrir(navegador):
    paginas = []

    def f(modulo, largura=1200):
        pg = navegador.new_page(viewport={"width": largura, "height": 850}, reduced_motion="reduce")
        pg.problemas = []
        pg.on("pageerror", lambda e: pg.problemas.append(str(e)))
        pg.on("console", lambda m: pg.problemas.append(m.text) if m.type == "error" else None)
        pg.on("request", lambda r: pg.problemas.append(f"acesso à rede: {r.url}") if r.url.startswith("http") else None)
        pg.goto((RAIZ / f"web/modulos/{modulo}/index.html").as_uri())
        pg.wait_for_function("document.getElementById('leitura').textContent.length > 0")
        paginas.append(pg)
        return pg

    yield f
    for pg in paginas:
        assert pg.problemas == []
        pg.close()


def texto(pg, id_):
    return pg.locator(f"#{id_}").inner_text()


def mudar(pg, id_, valor):
    pg.locator(f"#{id_}").evaluate(
        "(e, v) => { if (e.type === 'checkbox') e.checked = v; else e.value = v; e.dispatchEvent(new Event('input', {bubbles: true})); e.dispatchEvent(new Event('change', {bubbles: true})); }",
        valor,
    )


def marcar(pg, nome, valor):
    pg.locator(f'input[name="{nome}"][value="{valor}"]').check()


CONTROLES = """() => [...document.querySelectorAll('#controles input, #controles select, #controles button[type=button], .figura button')]
  .map((e) => ({id: e.id, nome: e.name, tipo: e.type, valor: e.value, min: e.min, max: e.max, ops: e.options ? [...e.options].map((o) => o.value) : []}))"""


@pytest.mark.parametrize("modulo", MODULOS)
def test_todos_os_controles(abrir, modulo):
    """Leva cada controle aos extremos. Nenhum erro de programa, nenhum NaN na tela; reiniciar volta ao começo."""
    pg = abrir(modulo)
    inicio = pg.locator(".figura").inner_text()
    for c in pg.evaluate(CONTROLES):
        if c["tipo"] == "range":
            for v in (c["min"], c["max"]):
                mudar(pg, c["id"], v)
        elif c["tipo"] == "radio":
            if pg.locator(f'input[name="{c["nome"]}"][value="{c["valor"]}"]').is_enabled():  # no jogo, só vale o primeiro palpite
                marcar(pg, c["nome"], c["valor"])
        elif c["tipo"] == "checkbox":
            caixa = pg.locator(f"#{c['id']}")
            caixa.click() if caixa.is_enabled() else mudar(pg, c["id"], True)
        elif c["ops"]:
            for v in c["ops"]:
                mudar(pg, c["id"], v)
        elif c["tipo"] == "button" and pg.locator(f"#{c['id']}").is_visible() and pg.locator(f"#{c['id']}").is_enabled():
            pg.locator(f"#{c['id']}").click()
        assert not re.search(r"NaN|undefined|Infinity|\[object", pg.locator("main").inner_text()), c
        assert not re.search(r"NaN|Infinity|undefined", pg.locator(".figura").evaluate("e => e.innerHTML")), c
    pg.locator("button[type=reset]").click()
    pg.wait_for_timeout(80)
    assert pg.locator(".figura").inner_text() == inicio


@pytest.mark.parametrize("modulo", MODULOS)
def test_celular(abrir, modulo):
    pg = abrir(modulo, 360)
    assert pg.evaluate("document.documentElement.scrollWidth") <= 360
    cortadas = pg.evaluate("[...document.querySelectorAll('.equacao, .rolar')].filter(e => e.scrollWidth > e.clientWidth + 1).map(e => e.id || e.className)")
    assert cortadas == []


@pytest.mark.parametrize("modulo", MODULOS)
def test_acessibilidade(abrir, modulo):
    """Regras WCAG 2.1 A e AA do axe. Não substitui o teste com leitor de tela."""
    axe = pytest.importorskip("axe_playwright_python.sync_playwright", reason="Instale requirements-dev.txt.")
    r = axe.Axe().run(abrir(modulo), options={"runOnly": ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "best-practice"], "preload": False})
    assert [(v["id"], [n["html"][:120] for n in v["nodes"]]) for v in r.response["violations"]] == []


@pytest.mark.parametrize("modulo", MODULOS)
def test_partes_obrigatorias(modulo):
    h = (RAIZ / f"web/modulos/{modulo}/index.html").read_text(encoding="utf-8")
    for parte in ('class="abre"', 'type="reset"', 'class="equacao"', 'id="leitura"', "Para pensar", ".ipynb", "dados sintéticos"):
        assert parte in h, parte


def test_condicional(abrir):
    pg = abrir("condicional")
    assert "110 atrasaram: 21,4%" in texto(pg, "leitura")
    marcar(pg, "den", "coluna")
    assert "Dos 320 pedidos atrasados, 110 são do aplicativo: 34,4%" in texto(pg, "leitura")
    marcar(pg, "den", "total")
    assert "3,7%" in texto(pg, "leitura")
    pg.locator("#c00 input").fill("0")
    assert "0,0%" in texto(pg, "leitura") and texto(pg, "t0") == "405"
    pg.locator("#c00 input").fill("-3")
    assert "inteiros" in texto(pg, "erro")


def test_boxplot(abrir):
    pg = abrir("boxplot")
    for _ in range(5):
        pg.locator("#depois").click()
    assert [texto(pg, i) for i in ("n_q1", "n_md", "n_q3", "n_iqr", "n_cerca")] == ["4", "6", "8", "4", "−2 e 14"]
    assert "Além das cercas: 15" in texto(pg, "leitura2")
    marcar(pg, "metodo", "interpolacao")
    q = descritiva.quartis([2, 3, 4, 4, 5, 6, 6, 7, 8, 9, 15], "interpolacao")
    assert [texto(pg, i).replace(",", ".") for i in ("n_q1", "n_md", "n_q3")] == [f"{v:g}" for v in q]
    pg.locator("#valores").fill("1, 2, x")
    assert "Separe os números" in texto(pg, "erro")
    pg.locator("#valores").fill("5, 5, 5, 5")
    assert not pg.locator("#erro").is_visible() and texto(pg, "n_iqr") == "0"


def test_correlacao(abrir):
    pg = abrir("correlacao")
    pg.locator("#conferir").click()
    assert texto(pg, "n_rodadas") == "1" and re.search(r"O r é −?0,\d\d", texto(pg, "leitura"))
    pg.locator("#novo").click()
    assert "Qual é o r" in texto(pg, "leitura")
    marcar(pg, "modo", "simpson")
    assert "Paradoxo criado" in texto(pg, "leitura")
    r = [float(texto(pg, i).replace(",", ".").replace("−", "-")) for i in ("n_total", "n_peq", "n_gra")]
    assert r[0] > 0 > max(r[1:])
    mudar(pg, "dentro", 1)
    assert "Sem paradoxo" in texto(pg, "leitura")


def test_minimos_quadrados(abrir):
    pg = abrir("minimos-quadrados")
    assert texto(pg, "n_sq") == "11,75" and texto(pg, "n_min") == "2,40"
    mudar(pg, "b0", 2.8)
    mudar(pg, "b1", 1.4)
    assert texto(pg, "n_sq") == "2,40" and "Você chegou lá" in texto(pg, "leitura")
    # arrastar com o mouse e com o teclado muda a reta
    c = pg.locator('[data-chave="ponta1"]').bounding_box()
    pg.mouse.move(c["x"] + 11, c["y"] + 11)
    pg.mouse.down()
    pg.mouse.move(c["x"] + 11, c["y"] + 80, steps=4)
    pg.mouse.up()
    depois = texto(pg, "n_sq")
    assert depois != "2,40"
    pg.keyboard.press("ArrowUp")
    pg.keyboard.press("ArrowUp")
    assert texto(pg, "n_sq") != depois
    mudar(pg, "base", "rede")
    lojas = pd.read_csv(RAIZ / "datasets/lojas_mensal.csv")
    m = stats.linregress(lojas["marketing_mil"], lojas["receita_mil"])
    sq = ((lojas["receita_mil"] - m.intercept - m.slope * lojas["marketing_mil"]) ** 2).sum()
    assert texto(pg, "n_min").replace(".", "") == f"{sq:.0f}" and "5,21" in texto(pg, "inclinacao")
    mudar(pg, "base", "seus")
    pg.locator("#sy").fill("10, 9, 14, 150")
    x, y = np.array([4, 6, 8, 10]), np.array([10, 9, 14, 150])
    b = np.polyfit(x, y, 1)
    assert texto(pg, "n_min") == br(((y - np.polyval(b, x)) ** 2).sum(), 0)
    pg.locator("#sy").fill("10, 9")
    assert "Precisam ser iguais" in texto(pg, "erro")


def test_corte(abrir):
    """Os cortes da tabela da aula 20."""
    pg = abrir("corte")
    for corte, vp, fp, fn, ac, ganho in [
        (0.1, 73, 230, 2, "35,6%", None),
        (0.2, 46, 103, 29, "63,3%", "−1.020"),
        (0.3, 25, 34, 50, "76,7%", "105"),
        (0.4, 14, 17, 61, "78,3%", "120"),
        (0.5, 7, 9, 68, "78,6%", "45"),
    ]:
        mudar(pg, "corte", corte)
        assert [texto(pg, i) for i in ("m_vp", "m_fp", "m_fn", "n_ac")] == [str(vp), str(fp), str(fn), ac]
        assert ganho is None or f"R$ {ganho}." in texto(pg, "leitura")
    mudar(pg, "valor", 300)
    mudar(pg, "corte", 0.2)
    assert "R$ 2.430" in texto(pg, "leitura")
    pg.locator("#ir").click()
    melhor = re.search(r"melhor resultado é (R\$ [\d.]+)", texto(pg, "leitura2")).group(1)
    assert melhor in texto(pg, "leitura")


def test_eixo(abrir):
    pg = abrir("eixo")
    assert texto(pg, "n_real") == "+3,9%" and texto(pg, "n_vis") == "4,9"
    mudar(pg, "inicio", 0)
    assert texto(pg, "n_f") == "1,0" and "o desenho diz o mesmo" in texto(pg, "leitura")
    mudar(pg, "inicio", 50)
    assert texto(pg, "n_f") == "2,0"
    pg.locator("#v2").fill("20")
    assert "abaixo do início do eixo" in texto(pg, "erro")
    pg.locator("#v1").fill("abc")
    assert "positivos" in texto(pg, "erro")


def test_bayes(abrir):
    pg = abrir("bayes")
    assert [texto(pg, i) for i in ("l_vp", "l_fp", "l_fn", "l_vn")] == ["18", "49", "2", "931"] and "26,9%" in texto(pg, "leitura")
    assert pg.locator("#fig rect").count() == 1000
    mudar(pg, "falso", 0)
    assert "100,0%" in texto(pg, "leitura")


def test_limpeza_igual_ao_pandas(abrir):
    """Os tratamentos da aula 5, refeitos em pandas, dão os mesmos indicadores do módulo."""
    b, v = pd.read_csv(RAIZ / "datasets/pedidos_bruto.csv"), pd.read_csv(RAIZ / "datasets/pedidos.csv")
    pg = abrir("limpeza")

    def linha(k):
        return pg.locator(f"#ind{k} td").first.inner_text()

    assert linha(0) == "3.060" and linha(1) == br((b["canal"] == "Loja").sum(), 0) == "1.480" and linha(3) == br(b["valor_total"].mean(), 2)
    for id_ in ("dup", "graf", "tot"):
        pg.locator(f"#{id_}").check()
    assert [linha(k) for k in range(4)] == ["3.000", "1.604", br(v["valor_total"].sum() / 1000, 0), br(v["valor_total"].mean(), 2)]
    d = b.drop_duplicates().copy()
    d["canal"] = d["canal"].str.strip().str.lower().replace({"app": "aplicativo"})
    p = d["prazo_entrega_dias"]
    for op, s in {
        "vazio": p,
        "zero": p.fillna(0),
        "geral": p.fillna(p.median()),
        "canal": p.fillna(d.groupby("canal")["prazo_entrega_dias"].transform("median")),
    }.items():
        mudar(pg, "prazo", op)
        assert linha(4) == br(s[d["canal"] == "aplicativo"].mean(), 2), op
    assert "255 prazos são estimativas" in texto(pg, "leitura2")


def test_atipicos(abrir):
    pg = abrir("atipicos")
    assert "As cercas marcam 90" in texto(pg, "leitura") and [texto(pg, i) for i in ("n_media", "n_md", "n_s", "n_z", "n_zmax")] == [
        "25,2",
        "19,0",
        "21,9",
        "2,97",
        "3,02",
    ]
    # sem o extremo, os critérios concordam; o arraste e as setas mudam o valor
    c = pg.locator('[data-chave="v10"]').bounding_box()
    pg.mouse.move(c["x"] + 8, c["y"] + 8)
    pg.mouse.down()
    pg.mouse.move(c["x"] - 160, c["y"], steps=5)
    pg.mouse.up()
    v = float(pg.locator('[data-chave="v10"]').get_attribute("aria-valuenow"))
    pg.keyboard.press("ArrowRight")
    assert v < 90 and float(pg.locator('[data-chave="v10"]').get_attribute("aria-valuenow")) == v + 1
    mudar(pg, "base", "dois")
    assert "88; 95" in texto(pg, "leitura")
    mudar(pg, "base", "seus")
    pg.locator("#valores").fill("5, 5, 5, 5, 5")
    assert "iguais" in texto(pg, "leitura")
    pg.locator("#valores").fill("5, 6")
    assert "5 a 40" in texto(pg, "erro")


def numero(pg, id_):
    return float(re.sub(r"[^\d,−]", "", texto(pg, id_)).replace(",", ".").replace("−", "-"))


def test_amostragem(abrir):
    """O sorteio não tem viés e oscila como s/raiz(n); o viés não some com mais convites."""
    pg = abrir("amostragem")
    c = pd.read_csv(RAIZ / "datasets/clientes.csv")["satisfacao"]
    pg.locator("#cem").click()
    assert texto(pg, "n_pesq") == "400" and abs(numero(pg, "n_vies")) <= 0.02
    assert numero(pg, "n_osc") == pytest.approx(c.std() / 10 * np.sqrt(1 - 100 / 1200), abs=0.012)
    pg.locator("#uma").click()
    assert texto(pg, "n_pesq") == "401"
    chance = c.map(dict(zip(range(1, 6), [0.6, 0.4, 0.08, 0.12, 0.45])))
    esperado, osc = (c * chance).sum() / chance.sum() - c.mean(), []
    marcar(pg, "quem", "alguns")
    for i in ("4", "7"):  # 200 e 1.200 convites
        mudar(pg, "n", i)
        assert numero(pg, "n_vies") == pytest.approx(esperado, abs=0.04)
        osc.append(numero(pg, "n_osc"))
    assert osc[1] < 0.6 * osc[0]
    mudar(pg, "forca", 0)
    assert abs(numero(pg, "n_vies")) <= 0.03


def test_histograma(abrir):
    pg = abrir("histograma")
    x = pd.read_csv(RAIZ / "datasets/pedidos.csv")["valor_total"]
    assert texto(pg, "n_k") == "7" and f"{br(100 * (x < 1000).mean())}%" in texto(pg, "leitura")
    mudar(pg, "largura", 2)
    assert texto(pg, "n_k") == str(int(x.max() // 100 - x.min() // 100) + 1)
    pg.locator("#separar").click()
    assert "Cada categoria" in texto(pg, "leitura2") and pg.locator("#fig .forte").count() == 4
    mudar(pg, "base", "seus")
    assert texto(pg, "n_md") == "14,5"
    pg.locator("#valores").fill("1, 2")
    assert "5 a 200" in texto(pg, "erro")


def test_centro(abrir):
    """Exemplo 1 da aula 9."""
    pg = abrir("centro")
    assert [texto(pg, i) for i in ("n_media", "n_md", "n_moda")] == ["3,4", "3,0", "3"]
    mudar(pg, "base", "seis")
    assert [texto(pg, i) for i in ("n_media", "n_md", "n_moda")] == ["19,5", "3,5", "3"]
    pg.locator("#menos").click()
    assert texto(pg, "n_media") == "3,4"
    pg.locator('[data-chave="v0"]').focus()
    pg.keyboard.press("ArrowRight")
    assert texto(pg, "n_total") == "17,5"


def test_dispersao(abrir):
    """Exemplo 1 da aula 11."""
    pg = abrir("dispersao")
    for _ in range(5):
        pg.locator("#depois").click()
    assert [texto(pg, i) for i in ("n_media", "n_sq", "n_var", "n_s", "n_cv")] == ["50,0", "1.000,0", "250,0", "15,8", "31,6%"]
    marcar(pg, "div", "n")
    assert texto(pg, "n_var") == "200,0"
    marcar(pg, "div", "n1")
    mudar(pg, "base", "a")
    pg.locator("#tudo").click() if pg.locator("#tudo").is_enabled() else None
    assert [texto(pg, i) for i in ("n_var", "n_s")] == ["1,5", "1,2"]
    mudar(pg, "base", "seus")
    pg.locator("#valores").fill("0, 0, 0")
    assert texto(pg, "n_cv") == "–" and "não há variação" in texto(pg, "leitura")


def test_forma(abrir):
    pg = abrir("forma")
    assert abs(numero(pg, "n_as")) < 0.15 and abs(numero(pg, "n_cu")) < 0.3
    for assim, cauda in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1)):
        mudar(pg, "assim", assim)
        mudar(pg, "cauda", cauda)
        assert (texto(pg, "n_media"), texto(pg, "n_s")) == ("50,0", "10,0")
        assert numero(pg, "n_as") * assim > 0.5 * abs(assim) - 0.01
        assert cauda == 0 or numero(pg, "n_cu") * cauda > 0.3
    x = pd.read_csv(RAIZ / "datasets/clientes.csv")["renda_mensal"]
    mudar(pg, "base", "renda")
    assert [texto(pg, i) for i in ("n_media", "n_md", "n_as", "n_cu")] == [br(x.mean(), 0), br(x.median(), 0), br(x.skew(), 2), br(x.kurt(), 2)]


def test_cobertura(abrir):
    """Em muitos estudos, a proporção de acertos se aproxima da confiança prometida, com qualquer n."""
    pg = abrir("cobertura")
    for conf, prometido in (("3", 95), ("1", 80)):
        for n in ("0", "4"):
            mudar(pg, "conf", conf)
            mudar(pg, "n", n)
            for _ in range(9):
                pg.locator("#cem").click()
            assert texto(pg, "n_est") == "1.000"
            assert numero(pg, "n_ac") == pytest.approx(prometido, abs=4 * 100 * np.sqrt(prometido / 100 * (1 - prometido / 100) / 1000)), (conf, n)
    pg.locator("#um").click()
    assert texto(pg, "n_est") == "1.001"
    larga = numero(pg, "n_larg")
    mudar(pg, "n", 6)
    assert numero(pg, "n_larg") < larga / 1.5


def test_residuos(abrir):
    """Cada defeito aparece na medida que deveria denunciá-lo. No jogo, a resposta fica escondida até o palpite."""
    pg = abrir("residuos")
    mudar(pg, "tipo", "nenhum")
    base = {k: numero(pg, k) for k in ("n_esq", "n_dir", "n_vz")}
    assert abs(base["n_vz"]) < 0.25 and 0.7 < base["n_dir"] / base["n_esq"] < 1.4
    mudar(pg, "tipo", "funil")
    assert numero(pg, "n_dir") > 2 * numero(pg, "n_esq")
    mudar(pg, "tipo", "ondas")
    assert numero(pg, "n_vz") > 0.4
    mudar(pg, "tipo", "curva")
    assert numero(pg, "n_vz") > 0.5 and numero(pg, "n_b1") == pytest.approx(2, abs=0.15)
    mudar(pg, "tipo", "ponto")
    a, r = (float(v.replace(",", ".")) for v in re.search(r"está a ([\d,]+) .* só ([\d,]+)\.", texto(pg, "leitura2")).groups())
    assert a > 3 * r and numero(pg, "n_b1") < 1.5
    marcar(pg, "modo", "jogo")
    assert texto(pg, "n_r2") == "?" and not pg.locator("#g_dados").is_visible()
    vistos = set()
    for _ in range(15):
        marcar(pg, "palpite", "nenhum")
        vistos.add(re.search(r"(nenhum defeito|curva|funil|dependência)", texto(pg, "leitura")).group(1))
        pg.locator("#outro").click()
    assert len(vistos) == 4 and re.fullmatch(r"\d+ de 15 certas\.", texto(pg, "placar"))


def test_logistica(abrir):
    """Tabela da razão de chances e os dois clientes da aula 19."""
    pg = abrir("logistica")
    mudar(pg, "rc", 1.5)
    for p, depois in ((10, "14,3%"), (50, "60,0%"), (90, "93,1%")):
        mudar(pg, "p", p)
        assert texto(pg, "p1") == depois
    marcar(pg, "modo", "perfil")
    assert texto(pg, "n_p") == "57,7%"
    for id_, v in (("satisfacao", 5), ("reclamacoes", 0), ("meses", 36), ("app", False)):
        mudar(pg, id_, v)
    assert texto(pg, "n_p") == "7,9%"


def test_percepcao(abrir):
    """Cada bloco de quatro rodadas passa pelos quatro desenhos; o erro é palpite menos valor."""
    pg = abrir("percepcao")
    vistos, erros = [], []
    for _ in range(8):
        vistos.append(re.search(r", (\w+):", texto(pg, "pergunta")).group(1))
        mudar(pg, "palpite", 60)
        pg.locator("#conferir").click()
        p = int(re.search(r"vale (\d+)%", texto(pg, "leitura")).group(1))
        assert 20 <= p <= 95 and numero(pg, "n_ult") == 60 - p
        erros.append(abs(60 - p))
        assert not pg.locator("#conferir").is_enabled()
        pg.locator("#proxima").click()
    assert len(set(vistos[:4])) == len(set(vistos[4:])) == 4
    assert numero(pg, "n_erro") == pytest.approx(sum(erros) / 8, abs=0.051)
    pg.locator("button[type=reset]").click()
    pg.wait_for_function("document.getElementById('n_rod').textContent === '0'")


def test_cor(abrir):
    from analise import graficos

    pg = abrir("cor")
    assert texto(pg, "n_c") == "2,05" and "não passa" in texto(pg, "n_gra")
    mudar(pg, "texto", "#132190")
    assert texto(pg, "n_c") == "12,74"
    pg.locator("#trocar").click()
    assert texto(pg, "n_c") == "12,74"
    mudar(pg, "fundo", "#D70000")
    assert numero(pg, "n_c") == pytest.approx(graficos.contraste("#FFFFFF", "#D70000"), abs=0.006)
    marcar(pg, "modo", "visao")
    assert numero(pg, "n_sim") < 0.5 * numero(pg, "n_tip")  # é o que a nota da aula 28 afirma
    mudar(pg, "visao", "tipica")
    assert numero(pg, "n_sim") == numero(pg, "n_tip")


def test_layout(abrir):
    pg = abrir("layout")
    assert int(texto(pg, "n_prob")) == pg.locator("#avisos li").count() > 3
    mudar(pg, "base", "bom")
    assert texto(pg, "n_prob") == "0"
    mudar(pg, "bloco", "6")  # o cartão da taxa: sem ele, falta uma resposta
    mudar(pg, "tem", False)
    assert "cumprimos o prazo" in texto(pg, "avisos")
    mudar(pg, "tem", True)
    g = pg.locator('[data-chave="b6"]')
    g.focus()
    pg.keyboard.press("ArrowDown")
    pg.keyboard.press("ArrowDown")
    assert "cobre" in texto(pg, "avisos")
    mudar(pg, "celular", True)
    assert "celular" in texto(pg, "leitura2")


def test_filtros(abrir):
    pg = abrir("filtros")
    assert texto(pg, "c_valor") == "10,7%" and texto(pg, "n_peq") == "26 de 60"
    for id_, v in (("canal", "Aplicativo"), ("categoria", "Eletro"), ("cidade", "Maracanaú")):
        mudar(pg, id_, v)
    assert texto(pg, "c_valor") == "35,7%" and "de 16% a 61%" in texto(pg, "leitura")
    mudar(pg, "aviso", True)
    assert texto(pg, "c_valor") == "5 de 14 pedidos" and texto(pg, "n_rec") == "3"
    marcar(pg, "dados", "acaso")
    piores = set()
    for _ in range(6):
        piores.add(texto(pg, "leitura2"))
        pg.locator("#sortear").click()
    assert len(piores) > 2


def test_dados_em_dia():
    """Se falhar: python scripts/gerar_dados_web.py."""
    import gerar_dados_web as g

    for nome, conteudo in (("dados.js", g.dados()), ("dados_valores.js", g.valores()), ("dados_pedidos_bruto.js", g.bruto())):
        t = (RAIZ / "web/nucleo" / nome).read_text(encoding="utf-8")
        assert json.loads(t[t.index(" = {", t.index("window.ADD.")) + 3 : t.rindex(";")]) == json.loads(json.dumps(conteudo, ensure_ascii=False)), nome
