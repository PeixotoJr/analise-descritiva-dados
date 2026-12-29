"""Gera as bases SINTÉTICAS da Rede Aroeira (empresa fictícia).
Uso, a partir da raiz: python scripts/gerar_datasets.py  -> grava em datasets/. Semente fixa: resultado reprodutível."""

from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(2026)
OUT = Path(__file__).resolve().parents[1] / "datasets"
OUT.mkdir(exist_ok=True)

# --- clientes: usados em classificação de dados, probabilidade e regressão logística
n = 1200
idade = np.clip(rng.normal(41, 13, n).round(), 18, 82).astype(int)
renda = np.exp(rng.normal(8.25, 0.55, n)).round(2)  # assimétrica à direita
meses = np.clip(rng.exponential(26, n).round(), 1, 120).astype(int)
canal = rng.choice(["Loja", "Site", "Aplicativo"], n, p=[0.5, 0.3, 0.2])
satisf = np.clip(np.round(rng.normal(3.7, 1.0, n)), 1, 5).astype(int)
reclam = rng.poisson(np.where(satisf <= 2, 1.6, 0.45))
z = -0.9 - 0.45 * (satisf - 3) + 0.55 * reclam - 0.022 * meses + 0.35 * (canal == "Aplicativo")
cancelou = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
clientes = pd.DataFrame(
    dict(
        id_cliente=np.arange(10001, 10001 + n),
        idade=idade,
        cidade=rng.choice(["Fortaleza", "Caucaia", "Maracanaú", "Sobral", "Juazeiro do Norte"], n, p=[0.5, 0.15, 0.12, 0.1, 0.13]),
        canal_preferido=canal,
        renda_mensal=renda,
        meses_relacionamento=meses,
        satisfacao=satisf,
        reclamacoes=reclam,
        cancelou=cancelou,
    )
)
clientes.to_csv(OUT / "clientes.csv", index=False)

# --- pedidos: versão correta e versão "bruta", com problemas inseridos de propósito
m = 3000
cat = rng.choice(["Eletro", "Móveis", "Informática", "Utilidades"], m, p=[0.3, 0.2, 0.2, 0.3])
base = pd.Series(cat).map({"Eletro": 6.6, "Móveis": 6.9, "Informática": 7.1, "Utilidades": 4.6}).to_numpy()
qtd = 1 + rng.poisson(np.where(cat == "Utilidades", 1.4, 0.15))
preco = np.exp(rng.normal(base, 0.35)).round(2)
canalp = rng.choice(["Loja", "Site", "Aplicativo"], m, p=[0.52, 0.3, 0.18])
prazo = np.where(canalp == "Loja", rng.poisson(2, m), 1 + rng.poisson(5, m))
ped = pd.DataFrame(
    dict(
        id_pedido=np.arange(500001, 500001 + m),
        data=pd.to_datetime("2025-01-01") + pd.to_timedelta(np.sort(rng.integers(0, 365, m)), unit="D"),
        id_cliente=rng.choice(clientes.id_cliente, m),
        categoria=cat,
        canal=canalp,
        quantidade=qtd,
        preco_unitario=preco,
        valor_total=(qtd * preco).round(2),
        prazo_entrega_dias=prazo,
        atrasou=(rng.random(m) < np.select([canalp == "Loja", canalp == "Site"], [0.05, 0.14], 0.20)).astype(int),
    )
)
ped.to_csv(OUT / "pedidos.csv", index=False)

b = ped.copy()
b["data"] = b["data"].dt.strftime("%Y-%m-%d")
b = b.astype({"valor_total": float, "prazo_entrega_dias": float, "quantidade": float})
i = rng.permutation(m)
b.loc[i[:300], "canal"] = b.loc[i[:300], "canal"].map({"Loja": "LOJA", "Site": " site", "Aplicativo": "app"})
b.loc[i[300:400], "categoria"] = b.loc[i[300:400], "categoria"].str.lower()
p_aus = np.where(b.canal.str.strip().str.lower().isin(["aplicativo", "app"]), 0.22, 0.05)  # ausência depende do canal (MAR)
b.loc[rng.random(m) < p_aus, "prazo_entrega_dias"] = np.nan
b.loc[i[400:490], "valor_total"] = np.nan
b.loc[i[490:502], "valor_total"] *= 100  # vírgula decimal perdida
b.loc[i[502:510], "quantidade"] *= -1  # sinal trocado
b.loc[i[510:630], "data"] = pd.to_datetime(b.loc[i[510:630], "data"]).dt.strftime("%d/%m/%Y")
b = pd.concat([b, b.loc[i[700:760]]]).sample(frac=1, random_state=7)  # 60 duplicatas exatas
b.to_csv(OUT / "pedidos_bruto.csv", index=False)

# --- lojas: painel mensal para regressão e dashboards
L = []
for j in range(12):
    area = rng.integers(400, 1800)
    equipe = int(area / 45 + rng.integers(-4, 5))
    for t, d in enumerate(pd.date_range("2024-01-01", periods=24, freq="MS")):
        mkt = rng.uniform(8, 45)
        temp = 28.2 + 1.1 * np.sin(2 * np.pi * (t + 1) / 12) + rng.normal(0, 0.4)
        saz = {11: 1.35, 12: 1.45}.get(d.month, 1)
        rec = (90 + 4.2 * mkt + 0.16 * area + 1.5 * equipe + 0.8 * t) * saz + rng.normal(0, 28)
        kwh = 4200 + 11 * area + 650 * (temp - 28) + rng.normal(0, 700)
        L.append([f"L{j + 1:02d}", d.date(), area, equipe, round(mkt, 1), round(temp, 1), round(rec, 1), round(kwh)])
pd.DataFrame(L, columns=["loja", "mes", "area_m2", "funcionarios", "marketing_mil", "temperatura_c", "receita_mil", "consumo_kwh"]).to_csv(
    OUT / "lojas_mensal.csv", index=False
)
print("ok:", [f.name for f in sorted(OUT.glob("*.csv"))])
