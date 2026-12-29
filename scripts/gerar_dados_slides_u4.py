"""Gera em slides/dados/ os desenhos e pontos das aulas 21 a 28. Uso: python scripts/gerar_dados_slides_u4.py"""

from pathlib import Path

import numpy as np
import pandas as pd

R = Path(__file__).resolve().parents[1]
S = R / "slides" / "dados"
S.mkdir(exist_ok=True)
l = pd.read_csv(R / "datasets/lojas_mensal.csv", parse_dates=["mes"])
p = pd.read_csv(R / "datasets/pedidos.csv", parse_dates=["data"])
c = pd.read_csv(R / "datasets/clientes.csv")


def grava(d, n):
    return d.to_csv(S / n, sep=" ", index=False, float_format="%.3f")


def calor(t, arq, cor, texto, w=0.9, h=0.5, claro=55, fmt="{:.0f}"):
    """Mapa de calor em TikZ: uma célula por valor; cor(v) devolve a cor, texto claro acima do limiar."""
    s = [f"\\node[font=\\scriptsize] at ({(j + 0.5) * w:.2f},{h * 0.5 + 0.02:.2f}) {{{k}}};" for j, k in enumerate(t.columns)]
    for i, (nome, linha) in enumerate(t.iterrows()):
        s.append(f"\\node[font=\\scriptsize, anchor=east] at (-0.08,{-(i + 0.5) * h:.2f}) {{{nome}}};")
        for j, v in enumerate(linha):
            c_, esc = cor(v)
            s.append(f"\\fill[{c_}] ({j * w:.2f},{-i * h:.2f}) rectangle ({(j + 1) * w:.2f},{-(i + 1) * h:.2f});")
            if texto:
                s.append(f"\\node[font=\\tiny{', text=white' if esc else ''}] at ({(j + 0.5) * w:.2f},{-(i + 0.5) * h:.2f}) {{{fmt.format(v)}}};")
    (S / arq).write_text("\n".join(s) + "\n", encoding="utf-8")


def seq(a, b):
    return lambda v: ((f"blue_theme!{max(0, min(100, int(100 * (v - a) / (b - a))))}!white"), (v - a) / (b - a) > 0.5)


def div(lim):
    def f(v):
        k = min(100, int(abs(v) / lim * 100))
        return (f"{'blue_theme' if v > 0 else 'red'}!{k}!white!90!white", k > 60)

    return f


t = p.assign(m=p.data.dt.month, d=p.data.dt.dayofweek).pivot_table(index="d", columns="m", values="id_pedido", aggfunc="size")
t.index = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]
t.columns = "jan fev mar abr mai jun jul ago set out nov dez".split()
calor(t, "calor_dia_mes.tex", seq(18, 58), True, w=0.78, h=0.42)
q = l.assign(t=l.mes.dt.quarter.astype(str) + "T" + l.mes.dt.strftime("%y")).pivot_table(index="loja", columns="t", values="receita_mil")
q = q[["1T24", "2T24", "3T24", "4T24", "1T25", "2T25", "3T25", "4T25"]]
o = q.mean(axis=1).sort_values(ascending=False).index
calor(q.loc[o], "calor_loja_bruto.tex", seq(250, 780), True, w=0.72, h=0.34)
z = q.div(q.mean(axis=1), axis=0).sub(1).mul(100)
calor(z.loc[o], "calor_loja_desvio.tex", div(35), True, w=0.72, h=0.34, fmt="{:+.0f}")
v = ["satisfacao", "reclamacoes", "meses_relacionamento", "idade", "renda_mensal", "cancelou"]
k = c[v].corr()
k.index = k.columns = ["satisf.", "reclam.", "meses", "idade", "renda", "cancelou"]
calor(k * 100, "calor_corr.tex", div(60), True, w=0.95, h=0.46)
b = l.groupby("loja").receita_mil.describe()[["min", "25%", "50%", "75%", "max"]]
iq = b["75%"] - b["25%"]
b["hi"] = [l[(l.loja == n) & (l.receita_mil <= b.loc[n, "75%"] + 1.5 * iq[n])].receita_mil.max() for n in b.index]
b["lo"] = [l[(l.loja == n) & (l.receita_mil >= b.loc[n, "25%"] - 1.5 * iq[n])].receita_mil.min() for n in b.index]
b = b.sort_values("50%")
cod = "\n".join(
    f"\\addplot[blue_theme, thick, fill=yellow!50, boxplot prepared={{draw position={i}, lower whisker={r.lo:.0f}, lower quartile={r['25%']:.0f}, median={r['50%']:.0f}, upper quartile={r['75%']:.0f}, upper whisker={r.hi:.0f}}}] coordinates {{}};"
    for i, (n, r) in enumerate(b.iterrows(), 1)
)
(S / "box_lojas.tex").write_text(cod + "\n")
g = np.random.default_rng(1)
s = c.sample(500, random_state=1)
grava(
    pd.DataFrame({"x": s.satisfacao, "y": s.reclamacoes, "xj": s.satisfacao + g.uniform(-0.3, 0.3, 500), "yj": s.reclamacoes + g.uniform(-0.3, 0.3, 500)}),
    "jitter.dat",
)
for n in ("Loja", "Site", "Aplicativo"):
    a = p[p.canal == n].sample(120, random_state=2)
    grava(pd.DataFrame({"y": a.prazo_entrega_dias + g.uniform(-0.25, 0.25, 120), "x": g.uniform(-0.28, 0.28, 120)}), f"tira_{n}.dat")
if __name__ == "__main__":
    print("ordem:", list(b.index))
    print(k.round(2).to_string())
    print(z.loc[o].round(0).to_string())
    f = l.assign(f=l.mes.dt.month >= 11).pivot_table(index="loja", columns="f", values="receita_mil")
    f["dif"] = f[True] - f[False]
    f["pct"] = f["dif"] / f[False] * 100
    print(f.round(0).to_string())
    print(c.groupby(["satisfacao", "reclamacoes"]).size().unstack(fill_value=0))
    e = p.groupby("canal").prazo_entrega_dias.agg(["mean", "std", "size"])
    e["ic"] = 1.96 * e["std"] / e["size"] ** 0.5
    print(e.round(3))
    d = pd.date_range("2025-01-01", "2025-12-31")
    u = pd.crosstab(d.dayofweek, d.month)
    print("média por dia-calendário: min/max", (t.values / u.values).min().round(1), (t.values / u.values).max().round(1))
    h = np.random.default_rng(0).poisson(3000 / 365 * u.values, (5000, 7, 12))
    print("só acaso: min", np.percentile(h.min(axis=(1, 2)), [5, 50, 95]), "max", np.percentile(h.max(axis=(1, 2)), [5, 50, 95]))
    print("maio sab:", u.loc[5, 5])
