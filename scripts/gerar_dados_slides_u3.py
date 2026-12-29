"""Gera em slides/dados/ os pontos lidos pelos gráficos das aulas 13 a 20. Uso: python scripts/gerar_dados_slides_u3.py"""

from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

R = Path(__file__).resolve().parents[1]
S = R / "slides" / "dados"
S.mkdir(exist_ok=True)
l = pd.read_csv(R / "datasets/lojas_mensal.csv")
l["fim"] = (pd.to_datetime(l.mes).dt.month >= 11).astype(int)


def grava(d, n):
    return d.to_csv(S / n, sep=" ", index=False, float_format="%.3f")


cols = dict(marketing_mil="mkt", receita_mil="rec", area_m2="area", funcionarios="func", consumo_kwh="kwh")
grava(l.rename(columns=cols)[["mkt", "rec", "area", "func", "kwh"]], "lojas.dat")
for f in (0, 1):
    grava(l[l.fim == f].rename(columns=cols)[["mkt", "rec", "area"]], f"lojas_fim{f}.dat")
for nome, form in [
    ("resid_simples", "receita_mil ~ marketing_mil"),
    ("resid_multipla", "receita_mil ~ marketing_mil + area_m2 + fim"),
    ("resid_interacao", "receita_mil ~ marketing_mil*fim + area_m2*fim"),
]:
    m = smf.ols(form, l).fit()
    grava(pd.DataFrame({"aj": m.fittedvalues, "res": m.resid}), nome + ".dat")
r = np.sort(smf.ols("receita_mil ~ marketing_mil + area_m2 + fim", l).fit().resid)
from scipy import stats

grava(pd.DataFrame({"q": stats.norm.ppf((np.arange(1, 289) - 0.5) / 288), "z": (r - r.mean()) / r.std(ddof=1)}), "qq.dat")
print("ok")
# coeficientes de área e funcionários em 200 reamostragens (aula 18)
B = [
    smf.ols("receita_mil ~ marketing_mil + area_m2 + funcionarios + fim", l.sample(frac=1, replace=True, random_state=i))
    .fit()
    .params[["area_m2", "funcionarios"]]
    for i in range(200)
]
grava(pd.DataFrame(B).rename(columns={"area_m2": "ba", "funcionarios": "bf"}).assign(ba=lambda d: d.ba * 100), "boot_multicol.dat")
