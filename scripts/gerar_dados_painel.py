"""Gera as bases prontas para o Data Studio e o app da Unidade IV. Uso: python scripts/gerar_dados_painel.py
painel_pedidos.csv: uma linha por pedido, sem dados pessoais.  painel_lojas.csv: uma linha por loja e mês de 2025, com meta de +5% sobre 2024 (hipótese)."""

from pathlib import Path

import pandas as pd

D = Path(__file__).resolve().parents[1] / "datasets"
S = D / "painel"
S.mkdir(exist_ok=True)
p = pd.read_csv(D / "pedidos.csv").merge(pd.read_csv(D / "clientes.csv")[["id_cliente", "cidade"]], on="id_cliente", validate="many_to_one")
p[["id_pedido", "data", "canal", "categoria", "cidade", "valor_total", "prazo_entrega_dias", "atrasou"]].sort_values("id_pedido").to_csv(
    S / "painel_pedidos.csv", index=False, encoding="utf-8"
)
lojas = pd.read_csv(D / "lojas_mensal.csv", parse_dates=["mes"])
a = (
    lojas[lojas.mes.dt.year == 2024]
    .assign(mes=lambda x: x.mes + pd.DateOffset(years=1))[["loja", "mes", "receita_mil"]]
    .rename(columns={"receita_mil": "receita_2024_mil"})
)
q = lojas[lojas.mes.dt.year == 2025].merge(a, on=["loja", "mes"], validate="one_to_one")
q["meta_mil"] = (q.receita_2024_mil * 1.05).round(2)
q[["loja", "mes", "area_m2", "receita_mil", "receita_2024_mil", "meta_mil"]].to_csv(
    S / "painel_lojas.csv", index=False, date_format="%Y-%m-%d", encoding="utf-8"
)
print("painel_pedidos:", len(p), "| painel_lojas:", len(q), "| receita/meta: %.1f%%" % (q.receita_mil.sum() / q.meta_mil.sum() * 100))
