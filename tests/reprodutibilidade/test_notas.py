"""Os números das notas de aula saem do código."""

import re
from pathlib import Path

import numpy as np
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


NUMEROS = {f"aula_{i:02d}": f for i, f in enumerate([aula_01, aula_02, aula_03, aula_04, aula_05, aula_06], 1)}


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
