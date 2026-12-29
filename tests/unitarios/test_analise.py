"""Pacote didático contra pandas, statsmodels e scikit-learn, em dados do curso e sorteados, e nos casos extremos."""

import numpy as np
import pandas as pd
import pytest
import statsmodels.api as sm
from analise import classificacao, dados, descritiva, graficos, indicadores, probabilidade, qualidade, regressao
from sklearn import metrics
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.stats.proportion import proportion_confint

SEMENTES = [1, 2, 3, 2026]


def sorteio(semente, n=80):
    g = np.random.default_rng(semente)
    X = g.normal(size=(n, 3)) * [1, 50, 0.01] + [0, 1000, 5]
    return g, X, 3 + X @ [2, -0.05, 40] + g.normal(size=n)


# ---------------------------------------------------------------- descritiva
@pytest.mark.parametrize("s", SEMENTES)
def test_medidas_iguais_as_do_pandas(s):
    x = pd.Series(np.random.default_rng(s).lognormal(3, 0.8, 57))
    d, f, c = descritiva.dispersao(x), descritiva.forma(x), descritiva.centro(x)
    assert np.allclose([c["media"], c["mediana"]], [x.mean(), x.median()])
    assert np.allclose([d["variancia"], d["desvio_padrao"], d["cv"]], [x.var(), x.std(), x.std() / x.mean()])
    assert np.allclose([f["assimetria"], f["excesso_curtose"]], [x.skew(), x.kurt()])
    assert np.allclose(descritiva.quartis(x, "interpolacao"), x.quantile([0.25, 0.5, 0.75]))


def test_quartis_pelos_dois_metodos():
    x = [1, 2, 4, 7, 8, 9, 12, 30]
    assert descritiva.quartis(x) == (3, 7.5, 10.5)
    assert descritiva.quartis(x, "interpolacao") == (3.5, 7.5, 9.75)
    assert descritiva.quartis([5, 1, 9, 3, 7]) == (2, 5, 8), "com n ímpar, o valor central fica fora das metades"
    assert descritiva.atipicos(x) == [30]


def test_modas():
    assert descritiva.centro([1, 1, 2, 2, 3])["modas"] == [1, 2]
    assert descritiva.centro([1, 2, 3])["modas"] == []


def test_vazios_sao_ignorados_mas_texto_nao():
    assert descritiva.centro([1, None, 3])["media"] == 2
    with pytest.raises(TypeError):
        descritiva.centro(["1", "2"])


@pytest.mark.parametrize("ruim", [[], [None, None], [5.0], [1, np.inf]])
def test_dispersao_recusa(ruim):
    with pytest.raises((ValueError, TypeError)):
        descritiva.dispersao(ruim)


def test_variancia_zero():
    d = descritiva.dispersao([4, 4, 4, 4])
    assert d["desvio_padrao"] == 0 and d["cv"] == 0
    assert descritiva.dispersao([-1, 0, 1])["cv"] is None
    with pytest.raises(ValueError, match="iguais"):
        descritiva.forma([4, 4, 4, 4])


# ---------------------------------------------------------------- regressão
@pytest.mark.parametrize("s", SEMENTES)
def test_regressao_igual_ao_statsmodels(s):
    _, X, y = sorteio(s)
    a, r = regressao.ajustar(X, y), sm.OLS(y, sm.add_constant(X)).fit()
    assert np.allclose(a.coeficientes, r.params, rtol=1e-6)
    assert np.allclose(a.erros_padrao, r.bse, rtol=1e-6)
    assert np.allclose(a.intervalos(), r.conf_int(), rtol=1e-6)
    assert np.allclose(a.valores_p(), r.pvalues, atol=1e-9)
    assert np.allclose([a.r2, a.r2_ajustado, a.erro_regressao**2], [r.rsquared, r.rsquared_adj, r.mse_resid])
    assert np.allclose(regressao.vif(X), [variance_inflation_factor(sm.add_constant(X), j) for j in (1, 2, 3)], rtol=1e-6)


def test_regressao_nos_dados_do_curso():
    d = dados.carregar("lojas_mensal.csv")
    X = d[["marketing_mil", "area_m2", "funcionarios"]]
    a, r = regressao.ajustar(X, d["receita_mil"]), sm.OLS(d["receita_mil"], sm.add_constant(X)).fit()
    assert np.allclose(a.coeficientes, r.params) and np.allclose(a.erros_padrao, r.bse)


def test_multicolinearidade_perfeita():
    x = np.arange(10.0)
    X = np.column_stack([x, 2 * x + 1])
    with pytest.raises(ValueError, match="Multicolinearidade"):
        regressao.ajustar(X, x**2)
    assert regressao.vif(X) == [float("inf")] * 2
    with pytest.raises(ValueError, match="Multicolinearidade"):
        regressao.ajustar(np.column_stack([x, np.ones(10)]), x**2)


def test_regressao_recusa():
    x = np.arange(5.0)
    for X, y in [(x, x[:4]), (x, np.ones(5)), ([1, np.nan, 3, 4, 5], x), (x[:2], x[:2])]:
        with pytest.raises(ValueError):
            regressao.ajustar(X, y)


def test_correlacao():
    _, X, y = sorteio(1)
    assert np.isclose(regressao.correlacao(X[:, 0], y), np.corrcoef(X[:, 0], y)[0, 1])
    with pytest.raises(ValueError, match="constante"):
        regressao.correlacao([1, 1, 1], [1, 2, 3])


# ---------------------------------------------------------------- classificação
@pytest.mark.parametrize("s", SEMENTES)
def test_classificacao_igual_as_bibliotecas(s):
    g, X, _ = sorteio(s, 400)
    p = 1 / (1 + np.exp(-(-0.5 + X[:, 0] + 0.02 * (X[:, 1] - 1000))))
    y = (g.random(400) < p).astype(int)
    assert np.allclose(classificacao.logistica(X, y), sm.Logit(y, sm.add_constant(X)).fit(disp=0).params, rtol=1e-4)
    prev = (p > 0.4).astype(int)
    m, q = classificacao.matriz(y, prev), classificacao.metricas(y, prev)
    assert [m["VN"], m["FP"], m["FN"], m["VP"]] == metrics.confusion_matrix(y, prev).ravel().tolist()
    assert np.allclose(
        [q["acuracia"], q["precisao"], q["sensibilidade"]], [f(y, prev) for f in (metrics.accuracy_score, metrics.precision_score, metrics.recall_score)]
    )


def test_logistica_nos_dados_do_curso():
    d = dados.carregar("clientes.csv")
    X = d[["satisfacao", "reclamacoes", "meses_relacionamento"]].astype(float)
    assert np.allclose(classificacao.logistica(X, d["cancelou"]), sm.Logit(d["cancelou"], sm.add_constant(X)).fit(disp=0).params, atol=1e-6)


def test_classificacao_extremos():
    assert classificacao.metricas([0, 0, 1], [0, 0, 0])["precisao"] is None
    assert classificacao.metricas([0, 0], [0, 0])["sensibilidade"] is None
    x = np.arange(20.0)
    with pytest.raises(ValueError, match="separadas"):
        classificacao.logistica(x, (x > 9).astype(int))
    with pytest.raises(ValueError, match="uma só classe"):
        classificacao.logistica(x, np.ones(20))
    with pytest.raises(ValueError):
        classificacao.matriz([0, 1], [0, 2])


def test_corte_por_custo():
    y, p = [0, 0, 1, 1], [0.1, 0.4, 0.35, 0.9]
    assert classificacao.melhor_corte(y, p, 1, 100, [0.2, 0.5]) == (0.2, 1)
    assert classificacao.melhor_corte(y, p, 100, 1, [0.2, 0.5]) == (0.5, 1)


# ---------------------------------------------------------------- probabilidade
def test_probabilidade():
    assert probabilidade.condicional([1, 1, 0, 0], [1, 0, 1, 0]) == (0.5, 1, 2)
    assert np.isclose(probabilidade.bayes(0.01, 0.9, 0.05), 0.009 / (0.009 + 0.0495))
    assert probabilidade.valor_esperado([100, -20], [0.25, 0.75]) == 10
    for f in (
        lambda: probabilidade.condicional([1], [0]),
        lambda: probabilidade.bayes(1.2, 0.9, 0.1),
        lambda: probabilidade.bayes(0, 0.9, 0),
        lambda: probabilidade.valor_esperado([1, 2], [0.5, 0.6]),
    ):
        with pytest.raises(ValueError):
            f()


# ---------------------------------------------------------------- qualidade
def test_auditoria_da_base_bruta():
    b = dados.carregar("pedidos_bruto.csv")
    assert qualidade.repetidas(b) == 60
    assert set(qualidade.padronizar(b["canal"], {"app": "aplicativo"}).unique()) == {"Loja", "Site", "Aplicativo"}
    assert set(qualidade.grafias(b["canal"])) == {"loja", "site"}
    r = qualidade.auditar(b, "id_pedido", {"quantidade negativa": lambda t: t["quantidade"] < 0}).set_index("problema")["quantidade"]
    assert r["linhas idênticas"] == 60 and r["quantidade negativa"] >= 8 and r["vazios em valor_total"] >= 90


def test_qualidade_extremos():
    vazia = pd.DataFrame({"a": [None, None], "b": ["x", "x"]})
    assert qualidade.vazios(vazia).loc["a", "%"] == 100
    assert qualidade.auditar(vazia.iloc[:0])["quantidade"].sum() == 0
    assert qualidade.padronizar(pd.Series([" X ", None])).isna().tolist() == [False, True]


# ---------------------------------------------------------------- indicadores
def test_wilson_igual_ao_statsmodels():
    for k, n in [(0, 5), (5, 14), (110, 515), (7, 7)]:
        assert np.allclose(indicadores.wilson(k, n), proportion_confint(k, n, method="wilson"), atol=1e-6)
    with pytest.raises(ValueError):
        indicadores.wilson(0, 0)


def test_taxa_e_soma_sobre_soma():
    d = pd.DataFrame({"g": ["a"] * 50 + ["b"] * 950, "e": [1] * 5 + [0] * 45 + [1] * 20 + [0] * 930})
    assert indicadores.taxa(d, "e").loc["total", "taxa"] == 0.025
    assert indicadores.taxa(d, "e", "g")["taxa"].mean() > 0.06, "a média das taxas é outra coisa"
    assert indicadores.taxa(d.iloc[:29], "e").loc["total", "aviso"] == "grupo pequeno"
    assert np.isnan(indicadores.taxa(d.iloc[:0], "e").loc["total", "taxa"])
    assert len(indicadores.taxa(d.iloc[:10], "e", "g")) == 1


def test_situacao():
    assert [indicadores.situacao(*a) for a in [(10.7, 8, True), (98, 100), (100, 100), (7, 8, True)]] == ["longe", "perto", "na meta", "na meta"]


def test_auditoria_de_texto():
    r = indicadores.auditar_texto("A taxa é 13,6% devido ao sistema, em 3.000 pedidos.", {"pedidos": 3000, "taxa": 10.67})
    assert r["sem_origem"] == [13.6] and r["causais"] == ["devido"]
    assert indicadores.numeros_do_texto("R$ 2.630.385,50.") == [2630385.5]
    assert indicadores.auditar_texto("", {}) == {"sem_origem": [], "origem": {}, "causais": []}


# ---------------------------------------------------------------- gráficos e dados
def test_graficos():
    assert np.isclose(graficos.contraste("#000000", "#FFFFFF"), 21)
    assert round(graficos.contraste("#87B7FE", "#FFFFFF"), 2) == 2.05 and round(graficos.contraste("#132190", "#FFFFFF"), 1) == 12.7
    assert graficos.simular_daltonismo("#FFFFFF") == "#FFFFFF"
    assert np.isclose(graficos.distorcao_eixo(50, 60, 0), 1) and np.isclose(graficos.distorcao_eixo(100, 110, 90), 10)
    for f in (lambda: graficos.contraste("azul", "#FFFFFF"), lambda: graficos.distorcao_eixo(5, 6, 5), lambda: graficos.estilo(None, "", "a", "b")):
        with pytest.raises(ValueError):
            f()


def test_estilo_no_plotly():
    import plotly.graph_objects as go

    f = graficos.estilo(go.Figure(), "Título", "R$ mil, 2025", "Rede Aroeira")
    assert "Título" in f.layout.title.text and "Rede Aroeira" in f.layout.annotations[0].text


def test_base_desconhecida():
    with pytest.raises(ValueError, match="desconhecida"):
        dados.carregar("outra.csv")
