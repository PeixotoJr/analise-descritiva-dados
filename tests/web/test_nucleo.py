"""O núcleo em JavaScript dá os mesmos números que o Python, em dados do curso e em dados sorteados."""

import json
import math
import shutil
import subprocess
from pathlib import Path

import numpy as np
import pytest
from analise import classificacao, dados, descritiva, probabilidade, regressao
from scipy import stats

RAIZ = Path(__file__).resolve().parents[2]
NODE = shutil.which("node")
pytestmark = pytest.mark.skipif(NODE is None, reason="Instale o Node.js para testar os laboratórios web.")


def js(codigo, **variaveis):
    """Avalia uma expressão do núcleo e devolve o resultado."""
    prog = (
        f"const A = require({json.dumps(str(RAIZ / 'web/nucleo/estatistica.js'))}); const d = {json.dumps(variaveis)}; console.log(JSON.stringify({codigo}));"
    )
    return json.loads(subprocess.run([NODE, "-"], input=prog, capture_output=True, text=True, check=True).stdout)


def falha(codigo, **variaveis):
    return js(f"(() => {{ try {{ {codigo}; return null; }} catch (e) {{ return e.message; }} }})()", **variaveis)


rng = np.random.default_rng(7)
AMOSTRAS = [[2, 3, 4, 4, 5, 6, 6, 7, 8, 9, 15], [1, 2, 4, 7, 8, 9, 12, 30], [3.5, 3.5], *[rng.normal(50, 12, n).round(3).tolist() for n in (3, 4, 7, 40, 101)]]


@pytest.mark.parametrize("x", AMOSTRAS, ids=lambda x: f"n={len(x)}")
def test_medidas(x):
    r = js("({m: A.media(d.x), md: A.mediana(d.x), s: A.desvio(d.x), a: A.quartis(d.x), b: A.quartis(d.x, 'interpolacao'), c: A.cercas(d.x, 2)})", x=x)
    assert r["m"] == pytest.approx(np.mean(x)) and r["md"] == pytest.approx(np.median(x)) and r["s"] == pytest.approx(np.std(x, ddof=1))
    assert r["a"] == pytest.approx(descritiva.quartis(x)) and r["b"] == pytest.approx(descritiva.quartis(x, "interpolacao"))
    assert r["c"] == pytest.approx(descritiva.cercas(x, 2))


@pytest.mark.parametrize("gl", [1, 3, 10, 28, 286, 5000])
def test_distribuicao_t(gl):
    for c in (0.5, 0.8, 0.95, 0.99):
        assert js("A.tCritico(d.c, d.g)", c=c, g=gl) == pytest.approx(stats.t.ppf((1 + c) / 2, gl), rel=1e-7)
    for t in (0, 0.3, 2, 8.4, 40):
        assert js("A.caudasT(d.t, d.g)", t=t, g=gl) == pytest.approx(2 * stats.t.sf(t, gl), rel=1e-6, abs=1e-12)


def test_inferencia():
    lojas = dados.carregar("lojas_mensal.csv")
    for x, y in [(lojas["marketing_mil"].tolist(), lojas["receita_mil"].tolist()), ([1, 2, 3, 4, 5], [4, 5, 8, 9, 9])]:
        r, ref = js("A.inferencia(d.x, d.y, 0.95)", x=x, y=y), regressao.ajustar(x, y)
        assert (r["r2"], r["se"], r["ep"], r["p"]) == pytest.approx((ref.r2, ref.erro_regressao, ref.erros_padrao[1], ref.valores_p()[1]))
        assert (r["de"], r["ate"]) == pytest.approx(tuple(ref.intervalos()[1]))


def test_logistica():
    p = rng.random(20).tolist()
    assert js("d.p.map((p) => A.sigmoide(Math.log(A.chance(p))))", p=p) == pytest.approx(p)


def test_modas():
    assert js("[A.modas([2, 3, 3, 4]), A.modas([1, 1, 2, 2, 3]), A.modas([1, 2, 3])]") == [[3], [1, 2], []]


@pytest.mark.parametrize("coluna", ["idade", "renda_mensal", "sorteio"])
def test_forma(coluna):
    x = rng.gamma(2, 10, 200).tolist() if coluna == "sorteio" else dados.carregar("clientes.csv")[coluna].tolist()
    ref = descritiva.forma(x)
    r = js("A.forma(d.x)", x=x)
    assert (r["assimetria"], r["curtose"]) == pytest.approx((ref["assimetria"], ref["excesso_curtose"]))


@pytest.mark.parametrize("largura,inicio", [(100, 0), (250, 0), (1000, 250), (115.5, 0)])
def test_classes_iguais_ao_numpy(largura, inicio):
    x = dados.carregar("pedidos.csv")["valor_total"].tolist()
    r = js("A.classes(d.x, d.l, d.i)", x=x, l=largura, i=inicio)
    f, _ = np.histogram(x, [c["de"] for c in r] + [r[-1]["ate"]])
    assert [c["f"] for c in r] == f.tolist() and sum(f) == len(x)
    assert js("A.classes([0.1, 0.2, 0.3], 0.1, 0).map((c) => c.f)") == [1, 1, 1]  # limites decimais não trocam de classe


def test_regras_de_classes():
    x = dados.carregar("pedidos.csv")["valor_total"]
    iqr = x.quantile(0.75) - x.quantile(0.25)
    assert js("A.sturges(3000)") == 13 and js("A.freedmanDiaconis(d.x)", x=x.tolist()) == pytest.approx(2 * iqr / 3000 ** (1 / 3))


def test_escore_z():
    x = AMOSTRAS[0]
    assert js("A.escoresZ(d.x)", x=x) == pytest.approx(stats.zscore(x, ddof=1).tolist())


def test_reta_e_correlacao():
    lojas = dados.carregar("lojas_mensal.csv")
    casos = [
        (lojas["marketing_mil"].tolist(), lojas["receita_mil"].tolist()),
        ([1, 2, 3, 4, 5], [4, 5, 8, 9, 9]),
        (rng.normal(size=30).tolist(), rng.normal(size=30).tolist()),
    ]
    for x, y in casos:
        r = js("({r: A.correlacao(d.x, d.y), ...A.minimosQuadrados(d.x, d.y)})", x=x, y=y)
        ref = stats.linregress(x, y)
        assert (r["r"], r["b1"], r["b0"]) == pytest.approx((ref.rvalue, ref.slope, ref.intercept))
        assert r["sq"] == pytest.approx(((np.array(y) - ref.intercept - ref.slope * np.array(x)) ** 2).sum())


@pytest.mark.parametrize("p", [(0.02, 0.9, 0.05), (0.5, 1, 0), (0.21, 0.7, 0.2)])
def test_bayes(p):
    assert js("A.bayes(...d.p)", p=p) == pytest.approx(probabilidade.bayes(*p))


def test_classificacao_em_todos_os_cortes():
    p, y = rng.random(300).round(2).tolist(), rng.integers(0, 2, 300).tolist()
    for c in (0, 0.2, 0.5, 0.99, 1.01):
        m = js("(() => { const m = A.confusao(d.p, d.y, d.c); return [m, A.medidas(m)]; })()", p=p, y=y, c=c)
        previsto = (np.array(p) >= c).astype(int)
        assert {k.upper(): v for k, v in m[0].items()} == classificacao.matriz(y, previsto)
        ref = classificacao.metricas(y, previsto)
        for k in ("acuracia", "precisao", "sensibilidade", "especificidade"):
            assert m[1][k] == (None if ref[k] is None else pytest.approx(ref[k])), (c, k)


def test_ganho_e_distorcao():
    assert js("A.ganho({vp: 14, fp: 17}, 30, 150, 0.5)") == pytest.approx(120)  # aula 20, corte 0,40
    v1, v2, inicio = 62.66, 65.08, 62
    assert js("A.distorcao(62.66, 62)") == pytest.approx(((v2 - v1) / (v1 - inicio)) / ((v2 - v1) / v1))


def test_cor_e_wilson():
    from analise import graficos, indicadores

    cores = ["#132190", "#D70000", "#00923E", "#87B7FE", "#B8860B", "#FFFFFF", "#000000", "#0A0A0A"]
    for c in cores:
        assert js("A.luminancia(d.c)", c=c) == pytest.approx(graficos.luminancia(c))
        assert js("A.contraste(d.c, '#FFFFFF')", c=c) == pytest.approx(graficos.contraste(c, "#FFFFFF"))
        for v in graficos.DALTONISMO:
            assert js("A.simularVisao(d.c, d.v)", c=c, v=v) == graficos.simular_daltonismo(c, v)
    for k, n in ((5, 14), (0, 9), (110, 515), (7, 7)):
        assert js("A.wilson(d.k, d.n)", k=k, n=n) == pytest.approx(indicadores.wilson(k, n))


def test_distancia_entre_cores():
    """Valores conhecidos do CIELAB em sRGB, D65: branco tem L = 100; o vermelho puro, (53,24; 80,09; 67,20)."""
    assert js("A.distanciaCor('#FFFFFF', '#000000')") == pytest.approx(100, abs=0.05)
    assert js("A.distanciaCor('#FF0000', '#000000')") == pytest.approx(math.sqrt(53.24**2 + 80.09**2 + 67.20**2), abs=0.1)
    assert js("A.distanciaCor('#123456', '#123456')") == 0


def test_conferir_tela():
    b = lambda nome, tipo, *p: dict(zip("nome tipo c l w h".split(), (nome, tipo, *p), strict=True))  # noqa: E731
    boa = [b("t", "título", 0, 0, 12, 1), b("k", "cartão", 0, 1, 4, 1), b("g", "linha", 0, 2, 8, 2)]
    assert js("A.conferirTela(d.b)", b=boa) == []
    ruim = [b("k", "cartão", 0, 3, 4, 1), b("g", "linha", 0, 0, 8, 2), b("h", "barras", 6, 1, 8, 2)]
    a = " | ".join(js("A.conferirTela(d.b)", b=ruim))
    assert all(x in a for x in ("sai da grade", "cobre", "falta o título", "abaixo dos gráficos"))


def test_sorteador_repete_e_tem_a_distribuicao_certa():
    s = js("(() => { const f = (k) => { const g = A.sorteador(k); return Array.from({length: 4000}, g.normal); }; return [f(1), f(1), f(2)]; })()")
    assert s[0] == s[1] != s[2]
    assert stats.kstest(s[0], "norm").pvalue > 0.01 and abs(np.corrcoef(s[0], s[2])[0, 1]) < 0.05
    u = js("(() => { const g = A.sorteador(3); return Array.from({length: 4000}, g.uniforme); })()")
    assert stats.kstest(u, "uniform").pvalue > 0.01


def test_formato_brasileiro():
    esperado = {
        (21.25, 1): "21,3",
        (1234567.891, 2): "1.234.567,89",
        (0, 1): "0,0",
        (-0.04, 1): "0,0",
        (-3.25, 1): "−3,3",
        (1.005, 2): "1,01",
        (999.96, 1): "1.000,0",
    }
    assert {k: js("A.br(...d.k)", k=k) for k in esperado} == esperado
    assert js("[A.br(null), A.pct(null), A.pct(110/515)]") == ["–", "–", "21,4%"]


@pytest.mark.parametrize("texto", ["2, 3.5, 8", "2; 3,5; 8", "2 3,5 8", " 2, 3,5, 8, "])
def test_le_numeros_digitados(texto):
    assert js("A.lerNumeros(d.t)", t=texto) == [2, 3.5, 8]


@pytest.mark.parametrize(
    "codigo",
    [
        "A.media([])",
        "A.media([1, NaN])",
        "A.media(['a'])",
        "A.desvio([1])",
        "A.escoresZ([2, 2, 2])",
        "A.correlacao([1, 1], [2, 3])",
        "A.minimosQuadrados([1, 1], [2, 3])",
        "A.minimosQuadrados([1, 2], [3])",
        "A.condicional(0, 0)",
        "A.condicional(5, 3)",
        "A.condicional(-1, 3)",
        "A.bayes(0, 0.9, 0)",
        "A.bayes(1.2, 0.9, 0)",
        "A.distorcao(5, 5)",
        "A.quartis([1, 2], 'outro')",
        "A.lerNumeros('2, x')",
        "A.forma([1, 1, 1, 1])",
        "A.chance(1)",
        "A.chance(0)",
        "A.tCritico(1, 5)",
        "A.tCritico(0.95, 0)",
        "A.inferencia([1, 2], [1, 2])",
        "A.forma([1, 2, 3])",
        "A.wilson(3, 0)",
        "A.wilson(5, 3)",
        "A.luminancia('azul')",
        "A.classes([1, 2], 0, 0)",
        "A.classes([0, 1e6], 1, 0)",
    ],
)
def test_casos_extremos_avisam(codigo):
    assert falha(codigo)


def test_sem_infinito_nem_nan():
    assert js("A.medidas({vp: 0, fp: 0, fn: 0, vn: 5})") == {"acuracia": 1, "precisao": None, "sensibilidade": None, "especificidade": 1}
    assert not math.isnan(js("A.cercas([1, 1, 1, 1])")[0])
