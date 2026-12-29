"""Os números das notas de aula saem do código."""

import re
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from analise import dados, descritiva
from analise.probabilidade import bayes
from calculos import br, pct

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
