"""Os números das notas de aula saem do código."""

import re
from pathlib import Path

import gerar_dados_web
import numpy as np
import pandas as pd
import pytest
import statsmodels.formula.api as smf
from analise import classificacao, dados, descritiva, graficos, indicadores, regressao
from analise.probabilidade import bayes
from calculos import br, pct
from scipy import stats

RAIZ = Path(__file__).resolve().parents[2]
NOTAS = sorted((RAIZ / "notas").glob("aula_*.md"))
PARTES = [
    "## Objetivos",
    "**Pré-requisitos:**",
    "## Conceitos",
    "## Exemplo resolvido",
    "## Interpretação para gestão",
    "## Erros comuns",
    "## Limites da análise",
    "## Continue",
    "(empresa fictícia, dados sintéticos",
]


def aula_01():
    r = dados.carregar("lojas_mensal.csv")
    r = r.groupby(r["mes"].astype(str).str[:7])["receita_mil"].sum() / 1000
    p = dados.carregar("pedidos.csv")
    b = r["2025-01":"2025-10"]
    return [
        br(r["2024-12"], 2),
        br(r["2025-01"], 2),
        br(r["2024-01"], 2),
        pct(1 - r["2025-01"] / r["2024-12"], 0),
        pct(r["2025-01"] / r["2024-01"] - 1),
        br(b.mean(), 2),
        br(b.std(), 2),
        br(abs(r["2025-01"] - b.mean()) / b.std()) + " distância",
        pct(p["atrasou"].mean()),
        *[f"| {c} | {br(len(g), 0)} | {g['atrasou'].sum()} | {br(100 * g['atrasou'].mean())} |" for c, g in p.groupby("canal")],
    ]


def aula_02():
    c, loj = dados.carregar("clientes.csv"), dados.carregar("lojas_mensal.csv")
    assert loj.groupby("loja")["area_m2"].nunique().max() == 1
    s = c["satisfacao"]
    return [
        pct((s >= 4).mean()),
        pct((s <= 2).mean()),
        f"mediana é {s.median():.0f}",
        br(s.mean(), 2),
        pct(c["cancelou"].mean()),
        f"{c['cancelou'].sum()} de {br(len(c), 0)}",
        f"{len(loj)} linhas",
        f"{loj['loja'].nunique()} lojas",
    ]


def aula_03():
    p = dados.carregar("pedidos.csv")
    linhas = [f"| {c} | {g['atrasou'].sum()} | {(g['atrasou'] == 0).sum()} | {len(g)} |" for c, g in p.groupby("categoria")]
    m, t = p[p["categoria"] == "Móveis"], p["atrasou"].sum()
    taxa, canal = p.groupby("categoria")["atrasou"].mean(), p.groupby("canal")["atrasou"].mean()
    assert 15.5 < 100 * (canal.max() - canal.min()) < 16
    return [
        *linhas,
        pct(m["atrasou"].mean()),
        pct(m["atrasou"].sum() / t),
        pct(m["atrasou"].sum() / len(p)).replace(",", "{,}").replace("%", "\\%"),
        br(len(m) * t / len(p)).replace(",", "{,}"),
        pct(taxa.min()),
        br(100 * (taxa.max() - taxa.min())) + " pontos",
        pct(canal.min()),
        pct(canal.max()),
    ]


def aula_04():
    a, b = bayes(0.02, 0.9, 0.05), bayes(0.1, 0.9, 0.05)
    return [
        pct(a).replace(",", "{,}").replace("%", "\\%"),
        pct(b).replace(",", "{,}").replace("%", "\\%"),
        f"−R$ {br(b * 800 - (1 - b) * 200, 2)}",
        f"R$ {br((1 - b) * 200 - 15, 2)}",
    ]


def aula_05():
    b, v = dados.carregar("pedidos_bruto.csv"), dados.carregar("pedidos.csv")
    d = b.drop_duplicates().copy()
    d["canal"] = d["canal"].str.strip().str.lower().replace({"app": "aplicativo"})
    p, g = d["prazo_entrega_dias"], d.groupby("canal")["prazo_entrega_dias"]
    falta = [f"{q.isna().sum()} de {br(len(q), 0)}, ou {pct(q.isna().mean())}" for _, q in g]
    app = d["canal"] == "aplicativo"
    trat = {
        "Excluir os vazios": p,
        "Preencher com zero": p.fillna(0),
        "Mediana geral": p.fillna(p.median()),
        "Mediana do canal": p.fillna(g.transform("median")),
    }
    pv, av = v["prazo_entrega_dias"], v["canal"] == "Aplicativo"
    return [
        *falta,
        f"faltam {p.isna().sum()} prazos",
        pct(p.isna().mean()),
        f"{b['prazo_entrega_dias'].isna().sum()} prazos e {b['valor_total'].isna().sum()} totais",
        f"{b.duplicated().sum()} linhas idênticas",
        f"{(d['quantidade'] < 0).sum()} quantidades",
        f"{b['canal'].nunique()} grafias",
        f"| Verdade | {br(pv.mean(), 2)} | {br(pv[av].mean(), 2)} |",
        *[f"| {k} | {br(s.mean(), 2)} | {br(s[app].mean(), 2)} |" for k, s in trat.items()],
    ]


def aula_06():
    x = np.array([12, 15, 15, 17, 18, 19, 20, 22, 24, 25, 90.0])
    a, b = descritiva.cercas(x)
    a2, b2 = descritiva.cercas(x, metodo="interpolacao")
    d, v = dados.carregar("pedidos_bruto.csv").drop_duplicates(), dados.carregar("pedidos.csv")
    d = d.dropna(subset=["valor_total"])
    t, erro = d["valor_total"], (d["valor_total"] / (d["quantidade"].abs() * d["preco_unitario"]) - 1).abs() > 0.01
    renda = dados.carregar("clientes.csv")["renda_mensal"]
    criterios = {
        "Cerca superior": t > descritiva.cercas(t, metodo="interpolacao")[1],
        "Escore $z>3$": (t - t.mean()) / t.std() > 3,
        "Regra: total ≠ quantidade × preço": erro,
    }
    return [
        f"{br(a)}$ e".replace(",", "{,}"),
        f"{br(b)}$".replace(",", "{,}"),
        br(x.mean(), 2),
        br(x.std(ddof=1), 2),
        br((90 - x.mean()) / x.std(ddof=1), 2).replace(",", "{,}"),
        f"teto de $|z|$ é {br(10 / np.sqrt(11), 2)}",
        f"{br(a2)} e {br(b2)}",
        br(t.mean(), 2),
        br(v["valor_total"].mean(), 2),
        br(t.median(), 2),
        br(v["valor_total"].median(), 2),
        f"assimetria é {br(renda.skew(), 2)}",
        f"logaritmo, {br(np.log10(renda).skew(), 2)}",
        *[f"| {k} | {m.sum()} | {(m & erro).sum()} | {(m & ~erro).sum()} |" for k, m in criterios.items()],
    ]


def tx(v, casas=1):
    """Número dentro de fórmula."""
    return br(v, casas).replace(",", "{,}")


def aula_07():
    c = dados.carregar("clientes.csv")
    f = c["satisfacao"].value_counts().sort_index()
    r = f * pd.Series([0.6, 0.4, 0.08, 0.12, 0.45], index=f.index)
    media, s = (r * r.index).sum() / r.sum(), c["renda_mensal"].std()
    return [
        *[f"| {k} | {f[k]} | {100 * r[k] / f[k]:.0f}% | {br(r[k])} |" for k in f.index],
        f"| | {br(r.sum())} |",
        tx(100 * r.sum() / 1200),
        tx(100 * r[5] / r.sum()),
        pct(f[5] / 1200),
        pct(r[:2].sum() / r.sum()),
        pct(f[:2].sum() / 1200),
        f"{br(media, 2)}. Média verdadeira: {br(c['satisfacao'].mean(), 2)}",
        f"viés é de cerca de {br(media - c['satisfacao'].mean())}",
        f"R$ {br(s, 0)}.",
        f"R$ {br(s / 10, 0)};",
        f"R$ {br(s / 20, 0)}.",
    ]


def aula_08():
    x, p = dados.carregar("clientes.csv")["renda_mensal"], dados.carregar("pedidos.csv")["valor_total"]
    lim = [0, 2000, 4000, 6000, 8000, 12000, 24000]
    f = np.histogram(x, lim)[0]
    linhas = [
        f"| {br(a, 0)} a {br(b, 0)} | {n} | {br(b - a, 0)} | {br(1000 * n / (b - a))} | {pct(q / len(x))} |"
        for a, b, n, q in zip(lim, lim[1:], f, f.cumsum(), strict=False)
    ]
    est = 2000 + (600 - f[0]) / f[1] * 2000
    assert 0.01 <= est / x.median() - 1 < 0.015 and round(1 / (x >= 8000).mean()) == 12
    iqr = p.quantile(0.75) - p.quantile(0.25)
    return [
        *linhas,
        f"={br(est, 0)}$",
        f"R$ {br(x.median(), 0)}",
        f"R$ {br(2 * iqr / len(p) ** (1 / 3), 0)}",
        f"{round(np.sqrt(len(p)))} classes",
        f"{int(np.ceil(1 + np.log2(len(p))))} classes",
    ]


def aula_09():
    p, r = dados.carregar("pedidos.csv"), dados.carregar("clientes.csv")["renda_mensal"]
    g = p.groupby("canal").agg(n=("atrasou", "size"), v=("valor_total", "mean"), a=("atrasou", "mean"))
    v, a = p["valor_total"].mean(), p["atrasou"].mean()
    return [
        *[f"| {k} | {br(q.n, 0)} | {br(q.v, 2)} | {pct(q.a)} |" for k, q in g.iterrows()],
        tx(g["v"].mean(), 2),
        tx(v, 2),
        f"sem peso:** {pct(g['a'].mean())}",
        f"ou {pct(a)}",
        f"R$ {br(v - g['v'].mean(), 2)}",
        f"{br(100 * (g['a'].mean() - a))} pontos",
        f"R$ {br(r.mean(), 0)}",
        f"R$ {br(r.median(), 0)}",
        pct((r < r.mean()).mean()),
    ]


def aula_10():
    p = dados.carregar("pedidos.csv")
    x = p.loc[p["canal"] == "Loja", "prazo_entrega_dias"]
    n = {k: int((x > k).sum()) for k in range(1, 6)}
    assert descritiva.quartis(x)[::2] == (1, 3) and np.sort(x)[int(np.ceil(0.9 * len(x))) - 1] == 4
    return [
        *[f"| {k} | {pct((x <= k).mean())} | {n[k]} |" for k in n],
        f"{br(len(x), 0)} pedidos",
        f"média é de {br(x.mean())} dias",
        br(0.9 * len(x)),
        f"{br((x <= 3).sum(), 0)} em 3 dias e a {br((x <= 4).sum(), 0)} em 4",
        f"{n[2] - n[4]} decepções a menos",
        f"só mais {n[4] - n[5]}",
    ]


def aula_11():
    x = np.array([22, 25, 19, 28, 26])
    d, loj = descritiva.dispersao(x), dados.carregar("lojas_mensal.csv")
    c = loj.groupby("loja").agg(area=("area_m2", "first"), m=("consumo_kwh", "mean"), s=("consumo_kwh", "std"))
    assert c["area"].idxmax() == "L01" and c["area"].idxmin() == "L02" and (c["s"] / c["m"]).idxmax() == "L09"
    r = dados.carregar("clientes.csv")["renda_mensal"]
    assert r.mean() - 2 * r.std() < 0
    return [
        f"={tx(d['variancia'])}$",
        f"$s={tx(d['desvio_padrao'])}$",
        f"CV={tx(100 * d['cv'])}",
        *[f"{br(c.area[k], 0)} | {br(c.m[k], 0)} | {br(c.s[k], 0)} | {pct(c.s[k] / c.m[k])} |" for k in ("L01", "L09", "L02")],
    ]


def aula_12():
    p, c = dados.carregar("pedidos.csv"), dados.carregar("clientes.csv")
    d = p.loc[p["canal"] != "Loja", "prazo_entrega_dias"]
    series = {"Idade dos clientes": c["idade"], "Prazo à distância": d, "Renda dos clientes": c["renda_mensal"], "Valor do pedido": p["valor_total"]}
    x = np.array([4, 6, 6, 7, 17.0])
    m2, m3 = (((x - x.mean()) ** k).mean() for k in (2, 3))
    assert [d.quantile(q) for q in (0.25, 0.5, 0.75, 0.9)] == [4, 6, 7, 9] and (d >= 9).mean() >= 0.1
    return [
        *[f"| {k} | {br(s.skew(), 2)} | {br(s.kurt(), 2).replace('-', '−')} |" for k, s in series.items()],
        tx(m2),
        tx(m3),
        f"={tx(m3 / m2**1.5, 2)}$",
        f"daria {br(pd.Series(x).skew(), 2)}",
        f"{br(len(d), 0)} pedidos",
        f"{(d > 9).sum()} pedidos passaram de 9",
        f"{br(d.mean())} dias",
        pct((d > 6).mean()),
    ]


def menos(texto):
    return texto.replace("-", "−")


def junho():
    """As 12 lojas em junho de 2025: exemplo das aulas 14 a 16."""
    loj = dados.carregar("lojas_mensal.csv")
    d = loj[loj["mes"].astype(str).str[:7] == "2025-06"].set_index("loja")
    return d, regressao.ajustar(d["area_m2"], d["receita_mil"])


def rede():
    loj = dados.carregar("lojas_mensal.csv")
    loj["fim"] = (loj["mes"].astype(str).str[5:7].astype(int) >= 11).astype(int)
    return loj, regressao.ajustar(loj[["marketing_mil", "area_m2", "fim"]], loj["receita_mil"])


def aula_13():
    loj = dados.carregar("lojas_mensal.csv")
    r = lambda a, b: loj[a].corr(loj[b])
    g = loj.groupby("loja")
    dentro = (loj["consumo_kwh"] - g["consumo_kwh"].transform("mean")).corr(loj["receita_mil"] - g["receita_mil"].transform("mean"))
    t = [d["consumo_kwh"].corr(d["temperatura_c"]) for _, d in g]
    return [
        f"$r={tx(r('consumo_kwh', 'receita_mil'), 2)}$",
        f"com {br(r('marketing_mil', 'receita_mil'), 2)}",
        f"$r={tx(r('area_m2', 'consumo_kwh'), 2)}$ com a energia e {br(r('area_m2', 'receita_mil'), 2)}",
        f"cai para {menos(br(dentro, 2))}",
        f"de {br(min(t), 2)} a {br(max(t), 2)}",
    ]


def aula_14():
    d, m = junho()
    x, y = d["area_m2"], d["receita_mil"]
    b0, b1 = m.coeficientes
    prev = lambda a: b0 + b1 * a
    linhas = [
        f"| {k} | {br(d.area_m2[k], 0)} | {br(d.receita_mil[k])} | {br(prev(d.area_m2[k]))} | {'+' if e > 0 else ''}{menos(br(e))} |"
        for k in ("L01", "L03", "L12")
        for e in [d.receita_mil[k] - prev(d.area_m2[k])]
    ]
    return [
        br(x.mean(), 2),
        br(y.mean(), 2),
        br(((x - x.mean()) * (y - y.mean())).sum(), 0),
        br(((x - x.mean()) ** 2).sum(), 0),
        f"={tx(b1, 4)}$",
        f"={tx(b0)}$",
        f"R$ {br(100 * b1)} mil a mais",
        f"R$ {br(prev(1100))} mil",
        f"R$ {br(prev(3000), 0)} mil",
        *linhas,
    ]


def aula_15():
    d, m = junho()
    sqt, sqr = ((d["receita_mil"] - d["receita_mil"].mean()) ** 2).sum(), (m.residuos**2).sum()
    ep, (de, ate) = m.erros_padrao[1], m.intervalos()[1]
    assert m.valores_p()[1] < 0.001 and m.graus == 10
    return [
        f"SQT={br(sqt, 0)}$",
        f"SQRes={br(sqr, 0)}$",
        f"={tx(m.r2, 3)}$",
        f"={tx(m.erro_regressao)}$",
        f"{tx(m.erro_regressao, 2)}/",
        f"={tx(ep, 4)}$",
        f"={tx(m.coeficientes[1] / ep)}$",
        f"={tx(stats.t.ppf(0.975, 10), 3)}$",
        f"de {br(de, 3)} a {br(ate, 3)}",
        f"R$ {br(100 * de, 0)} mil e R$ {br(100 * ate, 0)} mil",
        f"{br(100 * de)} a {br(100 * ate)}",
    ]


def aula_16():
    (d, a), (_, m) = junho(), rede()
    b, saida = m.coeficientes, []
    for k in ("L01", "L03"):
        v = d.loc[k]
        partes, p = [b[1] * v.marketing_mil, b[2] * v.area_m2], b[0] + b[1] * v.marketing_mil + b[2] * v.area_m2
        antes = v.receita_mil - a.coeficientes[0] - a.coeficientes[1] * v.area_m2
        saida += [
            *(f"={tx(q)}$" for q in partes),
            f"**{br(p)}**",
            ("+" if v.receita_mil > p else "") + menos(br(v.receita_mil - p)),
            ("+" if antes > 0 else "") + menos(br(antes)),
        ]
    ep = m.erros_padrao
    return [
        *saida,
        f"| {br(b[0])} | {br(ep[0])} |",
        f"| {br(b[1], 2)} | {br(ep[1], 2)} |",
        f"| {br(b[2], 3)} | {br(ep[2], 3)} |",
        f"| {br(b[3])} | {br(ep[3])} |",
        f"R$ {br(10 * b[1], 0)} mil",
        f"R$ {br(100 * b[2], 0)} mil",
    ]


def aula_17():
    loj, m = rede()
    X = loj[["marketing_mil", "area_m2", "fim"]].assign(mf=loj["marketing_mil"] * loj["fim"], af=loj["area_m2"] * loj["fim"])
    i = regressao.ajustar(X, loj["receita_mil"])
    loj["e"], loj["e2"], loj["porte"] = m.residuos, i.residuos, np.where(loj["area_m2"] < 900, "Pequenas", "Grandes")
    g = loj.groupby(["porte", "fim"]).agg(n=("e", "size"), m=("e", "mean"), s=("e", "std"), m2=("e2", "mean"), s2=("e2", "std"))
    nome = {0: "meses comuns", 1: "nov. e dez."}
    linhas = [f"| {p}, {nome[f]} | {q.n:.0f} | {'+' if q.m > 0 else ''}{menos(br(q.m))} | {br(q.s)} |" for (p, f), q in g.iterrows()]
    assert loj.loc[loj["area_m2"] < 900, "loja"].nunique() == 4 and g["s2"].idxmax() == ("Grandes", 1)
    return [
        *linhas,
        f"R$ {br(m.erro_regressao)} mil",
        f"R$ {br(i.erro_regressao)} mil",
        f"entre {menos(br(g['m2'].min()))} e +{br(g['m2'].max())}",
        f"de {br(g.s[('Grandes', 1)])} para {br(g.s2[('Grandes', 1)])}",
    ]


def aula_18():
    loj = dados.carregar("lojas_mensal.csv")
    y, ano = loj["consumo_kwh"], loj["mes"].astype(str).str[:4]
    M = {"A": ["area_m2", "temperatura_c"], "B": ["funcionarios", "temperatura_c"], "C": ["area_m2", "funcionarios", "temperatura_c"]}
    m = {k: regressao.ajustar(loj[c], y) for k, c in M.items()}
    erro = {}
    for k, c in M.items():
        t = regressao.ajustar(loj.loc[ano == "2024", c], y[ano == "2024"])
        novo = y[ano == "2025"] - t.coeficientes[0] - loj.loc[ano == "2025", c].to_numpy() @ t.coeficientes[1:]
        erro[k] = [br(np.sqrt((t.residuos**2).mean()), 0), br(np.sqrt((novo**2).mean()), 0)]
    vif = regressao.vif(loj[M["C"]])[0]
    ic = m["C"].intervalos()[2]
    c = lambda k, j, n: menos(br(m[k].coeficientes[j], n))
    e = lambda k, j, n: br(m[k].erros_padrao[j], n)
    return [
        f"| {c('A', 1, 2)} | – | {c('C', 1, 2)} |",
        f"| {e('A', 1, 2)} | – | {e('C', 1, 2)} |",
        f"| – | {c('B', 1, 1)} | {c('C', 2, 1)} |",
        f"| – | {e('B', 1, 1)} | {e('C', 2, 1)} |",
        " | ".join(br(m[k].r2, 3) for k in "ABC"),
        *[" | ".join(erro[k][j] for k in "ABC") for j in (0, 1)],
        f"={tx(vif)}$",
        f"raiz é {br(np.sqrt(vif))}",
        f"={tx(1 - 1 / vif, 3)}$",
        f"de {menos(br(ic[0], 0))} a +{br(ic[1], 0)}",
        br(loj["area_m2"].corr(loj["funcionarios"]), 2),
    ]


def aula_19():
    c = dados.carregar("clientes.csv")
    X = c[["satisfacao", "reclamacoes", "meses_relacionamento"]].assign(app=(c["canal_preferido"] == "Aplicativo").astype(int))
    b = classificacao.logistica(X, c["cancelou"])
    m = smf.logit("cancelou ~ satisfacao + reclamacoes + meses_relacionamento + app", X.assign(cancelou=c["cancelou"])).fit(disp=0)
    assert np.allclose(b, m.params, atol=1e-5)
    ic = np.exp(m.conf_int()).to_numpy()
    comum = b[0] + 3 * b[1] + 24 * b[3]
    z = [comum + k * b[2] for k in (0, 1, 3)]
    return [
        *[f"| {menos(br(b[j], 3))} | {br(np.exp(b[j]), 2)} | {br(ic[j][0], 2)} a {br(ic[j][1], 2)} |" for j in range(1, 5)],
        f"intercepto é {br(b[0], 3)}",
        f"={tx(comum, 3)}$",
        f"^3={tx(np.exp(3 * b[2]))}$",
        *[f"| {k} | {menos(br(q, 2))} | {br(np.exp(q), 2)} | {pct(1 / (1 + np.exp(-q)))} |" for k, q in zip((0, 1, 3), z, strict=True)],
    ]


def aula_20():
    m = gerar_dados_web.modelo_cancelamento(dados.carregar("clientes.csv"))
    p, y = np.array(m["p"]), np.array(m["y"])
    linhas, ganho = [], lambda c, f=0.4: f * 250 * ((p >= c) & (y == 1)).sum() - 20 * (p >= c).sum()
    for c in (0.1, 0.2, 0.3):
        k, t = classificacao.matriz(y, (p >= c).astype(int)), classificacao.metricas(y, (p >= c).astype(int))
        linhas.append(
            f"| {br(c, 2)} | {k['VP']} | {k['FP']} | {k['FN']} | {k['VN']} | {pct(t['precisao'])} | {pct(t['sensibilidade'])} | R$ {br(ganho(c), 0)} |"
        )
    auc = stats.mannwhitneyu(p[y == 1], p[y == 0]).statistic / ((y == 1).sum() * (y == 0).sum())
    return [
        *linhas,
        f"nos {len(y)} clientes de teste, {y.sum()} cancelaram",
        pct(1 - y.mean()),
        f"Aqui, {br(auc, 2)}",
        f"daria só R$ {br(ganho(0), 0)}",
        f"R$ {br(-ganho(0.2, 0.2), 0)}.",
    ]


def energia():
    loj = dados.carregar("lojas_mensal.csv")
    loj["ano"], loj["m"] = loj["mes"].astype(str).str[:4].astype(int), loj["mes"].astype(str).str[5:7].astype(int)
    return loj, loj.pivot_table(index="loja", columns="ano", values="consumo_kwh", aggfunc="sum")


def var(tabela, loja):
    return tabela.loc[loja, 2025] / tabela.loc[loja, 2024] - 1


def painel():
    return pd.read_csv(RAIZ / "datasets/painel/painel_pedidos.csv", parse_dates=["data"])


def aula_21():
    m = dados.carregar("lojas_mensal.csv").groupby("loja")["receita_mil"].mean()
    a, b = m["L01"], m["L02"]
    return [f"${tx(a)}/{tx(b)}={tx(round(a, 1) / round(b, 1), 2)}$", tx((a / b) ** 2, 2), f"={tx(np.sqrt(a / b), 2)}$"]


def aula_22():
    _, k = energia()
    v = k[2025] / k[2024] - 1
    assert (v > 0.05).sum() == 1
    linhas = [f"| {c} | {k.loc[c, 2024]} | {k.loc[c, 2025]} | {menos(br(v[c], 6))} |" for c in ("L01", "L02", "L04", "L06", "L12")]
    sinal = {c: ("+" if v[c] > 0 else "") + menos(pct(v[c])) for c in ("L04", "L06", "L01", "L02")}
    return [*linhas, f"142,2 | **+{pct(v['L12'])}**", *[f"| {c} | {br(k.loc[c, 2024] / 1000)} | {br(k.loc[c, 2025] / 1000)} | {s} |" for c, s in sinal.items()]]


def aula_23():
    loj, k = energia()
    d = loj[loj["ano"] == 2025]
    g = d.groupby("loja").agg(k=("consumo_kwh", "sum"), a=("area_m2", "first"))
    g["i"] = g["k"] / g["a"] / 12
    assert (g["i"].idxmax(), g["i"].idxmin(), g["k"].idxmax()) == ("L02", "L01", "L01")
    q = d["consumo_kwh"] / 1000
    return [
        f"L02, {br(g['i'].max())} kWh por m² ao mês; L01, {br(g['i'].min())}",
        f"{br(k[2024].sum() / 1e6, 2)} milhões de kWh em 2024 e {br(k[2025].sum() / 1e6, 2)} em 2025",
        f"mediana de {br(q.median())} mil kWh; de {br(q.min())} a {br(q.max())} mil",
        f"$r={tx(g['a'].corr(g['i']), 2)}$",
        f"{pct(g['k'].nlargest(3).sum() / g['k'].sum())} do total",
    ]


def aula_24():
    loj = dados.carregar("lojas_mensal.csv")
    d = loj[loj["loja"] == "L06"]
    d = d.set_index(d["mes"].astype(str).str[:7])["receita_mil"]
    a, b = round(d["2024-01":"2024-12"].sum()), round(d["2025-01":"2025-12"].sum())
    t4, t3, ant = (d[i:f].sum() for i, f in (("2025-10", "2025-12"), ("2025-07", "2025-09"), ("2024-10", "2024-12")))
    rede = loj.groupby(loj["mes"].astype(str).str[:4])["receita_mil"].sum()
    return [
        f"({br(b, 0)}-{br(a, 0)})/{br(a, 0)}={tx(100 * (b / a - 1))}",
        f"as alturas são {a - 5600} e {b - 5600}",
        f"${tx(100 * (b - a) / (a - 5600))}\\%$",
        f"{br(a, 0)}/{a - 5600}={tx(graficos.distorcao_eixo(a, b, 5600))}",
        f"crescemos {pct(t4 / t3 - 1)}",
        f"R$ {br(t4, 0)} mil contra R$ {br(t3, 0)} mil",
        f"com R$ {br(ant, 0)} mil",
        f"**{menos(pct(t4 / ant - 1))}**",
        f"rede cresceu {pct(rede['2025'] / rede['2024'] - 1)}",
    ]


def aula_25():
    p = dados.carregar("pedidos.csv")
    acima = (p["valor_total"] > 1350).groupby(p["categoria"]).mean()
    assert (p["prazo_entrega_dias"] <= 9).mean() >= 0.90 > (p["prazo_entrega_dias"] <= 7).mean()
    return [
        f"percentil 70 é R$ {br(p.loc[p['categoria'] == 'Móveis', 'valor_total'].quantile(0.7), 0)}",
        *[f"| {c} | {pct(v)} |" for c, v in acima.items()],
        f"| Rede | {pct((p['valor_total'] > 1350).mean())} |",
    ]


def aula_26():
    g = dados.carregar("pedidos.csv").groupby("canal")["valor_total"]
    q, m, s, n = g.quantile([0.25, 0.5, 0.75]).unstack(), g.mean(), g.std(), g.size()
    e = s / np.sqrt(n)
    f = lambda v: br(v, 0)  # noqa: E731
    return [
        *[f"| {c} | {f(n[c])} | {f(q.loc[c, 0.25])} | {f(q.loc[c, 0.5])} | {f(q.loc[c, 0.75])} | {f(m[c])} | {f(s[c])} | {f(e[c])} |" for c in n.index],
        f"loja e aplicativo: R$ {f(m['Loja'] - m['Aplicativo'])}.",
        f"\\approx{f(np.hypot(e['Loja'], e['Aplicativo']))}$",
    ]


def aula_27():
    n = dados.carregar("pedidos.csv")
    n = pd.to_datetime(n["data"]).dt.dayofweek.value_counts().sort_index().to_numpy()
    d = pd.Series(pd.date_range("2025-01-01", "2025-12-31")).dt.dayofweek.value_counts().sort_index().to_numpy()
    s = np.random.default_rng(1).poisson(n.sum() / 365 * d, (5000, 7)) / d
    nomes = ("Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo")
    return [
        *[f"| {c} | {a} | {b} | {br(a / b, 2)} |" for c, a, b in zip(nomes, n, d, strict=True)],
        f"**{br(np.median(np.ptp(s, axis=1)), 2)}**",
        f"**{br(np.ptp(n / d), 2)}**",
    ]


def aula_28():
    c = graficos.contraste
    v, m, w, z = "#D70000", "#132190", "#FFFFFF", "#87B7FE"
    a, b = (br(graficos.luminancia(x), 4) for x in (v, m))
    pares = (
        ("Vermelho sobre azul-marinho", v, m),
        ("Vermelho sobre branco", v, w),
        ("Branco sobre azul-marinho", w, m),
        ("Azul-claro sobre azul-marinho", z, m),
    )
    conta = (float(a.replace(",", ".")) + 0.05) / (float(b.replace(",", ".")) + 0.05)
    return [f"vermelho {a}; azul-marinho {b}", f"={tx(conta, 2)}$", *[f"| {nome} | {br(c(x, y), 2)} |" for nome, x, y in pares]]


def aula_29():
    loj, k = energia()
    r = loj.pivot_table(index="loja", columns="ano", values="receita_mil", aggfunc="sum")
    x = loj[loj["loja"] == "L12"].pivot_table(index="m", columns="ano", values="consumo_kwh")
    extra = k.loc["L12", 2025] - k.loc["L12", 2024]
    return [
        f"caiu {pct(1 - k[2025].sum() / k[2024].sum())} de 2024",
        f"subiu {pct(var(k, 'L12'))}, ou {br(extra / 1000)} mil kWh",
        f"Em {(x[2025] > x[2024]).sum()} dos 12 meses",
        f"vendeu {pct(var(r, 'L12'))} mais",
        f"vendeu {pct(var(r, 'L04'))} mais e gastou só {pct(var(k, 'L04'))}",
        f"R$ {br(0.8 * extra, 0)}",
    ]


def ate_sete():
    p = painel()
    return p.assign(ok=p["prazo_entrega_dias"] <= 7).groupby("canal")["ok"].agg(["size", "sum"])


def aula_30():
    g = ate_sete()
    t, m = g["sum"] / g["size"], g["sum"].sum() / g["size"].sum()
    return [
        *[f"| {c} | {br(g.loc[c, 'size'], 0)} | {br(g.loc[c, 'sum'], 0)} | {pct(t[c])} |" for c in g.index],
        f"/3={tx(100 * t.mean())}",
        f"{br(g['sum'].sum(), 0)}/3.000={tx(100 * m)}",
        f"={tx(100 * (round(100 * m, 1) - 90) / 90)}\\%$. Perto",
    ]


def aula_31():
    _, k = energia()
    assert k[2025].idxmax() == "L01" and (k[2025] / k[2024]).idxmax() != "L01"
    return ["$3+3+6=12$; $8+4=12$"]


def aula_32():
    p, c = dados.carregar("pedidos.csv"), dados.carregar("clientes.csv")
    j = p.merge(c, on="id_cliente", validate="many_to_one")
    n = j["id_cliente"].nunique()
    return [
        f"{br(len(c), 0)} | {br(len(j), 0)} linhas, {br(n, 0)} clientes distintos",
        f"Os {len(c) - n} clientes sem pedido",
        f"| Satisfação média | {br(c['satisfacao'].mean(), 2)} | {br(j['satisfacao'].mean(), 2)} |",
        f"| Renda média | R$ {br(c['renda_mensal'].mean(), 0)} | R$ {br(j['renda_mensal'].mean(), 0)} |",
        f"| Cancelamento | {pct(c['cancelou'].mean())} | {pct(j['cancelou'].mean())} |",
    ]


def aula_33():
    p = painel()
    g, t = p.groupby(["canal", "categoria"])["atrasou"].agg(["sum", "size"]), p.groupby("canal")["atrasou"].mean()
    assert len(g) == 12 and g["size"].min() > 80 and (g["sum"] / g["size"]).idxmax() == ("Aplicativo", "Utilidades")
    (k, n), (k2, n2) = g.loc[("Aplicativo", "Utilidades")], g.loc[("Site", "Móveis")]
    a, b = indicadores.wilson(k, n), indicadores.wilson(k2, n2)
    assert a[0] < t["Aplicativo"] < a[1] and b[0] < t["Site"] < b[1] and min(a[0], b[0]) > p["atrasou"].mean()
    return [
        f"{k}/{n}={tx(100 * k / n)}",
        f"de {pct(a[0])} a {pct(a[1])}",
        f"{pct(k2 / n2)} ({k2} de {n2}), de {pct(b[0])} a {pct(b[1])}",
        f"canal** ({pct(t['Aplicativo'])})",
        f"taxa do site, {pct(t['Site'])}",
        f"rede** ({pct(p['atrasou'].mean())})",
    ]


def aula_34():
    p, g = painel(), ate_sete()
    d = p[(p["canal"] == "Loja") & (p["prazo_entrega_dias"] <= 7)]
    w = {c: indicadores.wilson(g.loc[c, "sum"], g.loc[c, "size"]) for c in ("Aplicativo", "Site")}
    t = g["sum"] / g["size"]
    assert not indicadores.auditar_texto("76,3% contra 77,8%; 99,9% em até 7 dias", {**(100 * t).to_dict(), "limite": 7})["sem_origem"]
    return [
        f"{pct(t['Aplicativo'])} contra {pct(t['Site'])}",
        f"{br(g.loc['Loja', 'sum'], 0)} de {br(g.loc['Loja', 'size'], 0)}",
        f"{d['atrasou'].sum()} dos {br(len(d), 0)} atrasaram, {pct(d['atrasou'].mean())}",
        f"{pct(w['Aplicativo'][0])} a {pct(w['Aplicativo'][1])} no aplicativo e {pct(w['Site'][0])} a {pct(w['Site'][1])} no site",
        "1,5 ponto" if round(100 * (t["Site"] - t["Aplicativo"]), 1) in (1.4, 1.5) else "erro",
    ]


def aula_35():
    p = painel()
    m = p["data"].dt.month
    e = pd.concat([p, p[m == 12]])
    k = e["data"].dt.month
    linhas = [
        ("Número de pedidos", br(len(p), 0), br(len(e), 0)),
        ("Soma do valor", br(p["valor_total"].sum(), 2), br(e["valor_total"].sum(), 2)),
        ("Taxa de atraso", pct(p["atrasou"].mean()), pct(e["atrasou"].mean())),
        ("Pedidos em fevereiro", (m == 2).sum(), (k == 2).sum()),
        ("Pedidos em dezembro", (m == 12).sum(), (k == 12).sum()),
    ]
    return [*[f"| {a} | {b} | {c} |" for a, b, c in linhas], f"é de {pct(len(e) / len(p) - 1)}"]


def aula_36():
    p = painel().groupby("canal")["atrasou"].agg(["mean", "size"])
    a, s, n = p.loc["Aplicativo", "mean"], p.loc["Site", "mean"], p.loc["Aplicativo", "size"]
    ep = lambda k: 100 * np.sqrt((a * (1 - a) + s * (1 - s)) / k)  # noqa: E731
    k = int(n * 60 / 365 / 2)
    return [
        f"cerca de {n * 60 / 365:.0f}, ou **{k} por grupo**",
        f"de {pct(a)} para {pct(s)}, uma queda de {br(100 * (a - s))} pontos",
        f"é de {br(ep(k))} pontos",
        f"**{br(1.96 * ep(k))} pontos**",
        f"cai para {br(1.96 * ep(500))} pontos",
    ]


NUMEROS = {n: f for n, f in globals().items() if re.fullmatch(r"aula_\d\d", n)}


@pytest.mark.parametrize("nota", NOTAS, ids=lambda f: f.stem)
def test_numeros_da_nota(nota):
    t = nota.read_text(encoding="utf-8")
    assert [n for n in NUMEROS[nota.stem]() if n not in t] == []


@pytest.mark.parametrize("nota", NOTAS, ids=lambda f: f.stem)
def test_partes_da_nota(nota):
    t = nota.read_text(encoding="utf-8")
    falta = [p for p in PARTES if p not in t]
    assert falta == [] or (nota.stem == "aula_04" and falta == [PARTES[-1]])  # a aula 4 usa dados hipotéticos
    assert t.startswith(f"# ADD-A{nota.stem[-2:]} – ") and re.search(r"lab\d\d_\w+\.ipynb", t)


def test_nenhuma_nota_sem_conferencia():
    assert {n.stem for n in NOTAS} == set(NUMEROS)
