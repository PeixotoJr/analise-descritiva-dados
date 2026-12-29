"""Painel interativo de síntese da Unidade I (Streamlit).
Uso, a partir da raiz:  streamlit run laboratorios/unidade_01/app_unidade_01.py"""

from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

DADOS = Path(__file__).resolve().parents[2] / "datasets"
AZUL, CLARO, VERM, VERDE = "#132190", "#87B7FE", "#D70000", "#00923E"
st.set_page_config(page_title="ADD – Unidade I", layout="wide")


@st.cache_data
def ler(nome):
    return pd.read_csv(DADOS / nome)


bruto, verdade = ler("pedidos_bruto.csv"), ler("pedidos.csv")

st.title("Unidade I: da base bruta à decisão")
st.caption("Rede Aroeira: empresa fictícia, dados sintéticos. Análise Descritiva de Dados – UNIFOR")
a1, a2, a3 = st.tabs(["1. Preparar", "2. Segmentar", "3. Decidir"])

with a1:  # cada correção muda os indicadores na hora
    c1, c2 = st.columns([1, 2])
    dup = c1.checkbox("Remover linhas repetidas")
    gra = c1.checkbox("Padronizar o canal")
    tot = c1.checkbox("Recalcular totais")
    d = (bruto.drop_duplicates() if dup else bruto).copy()
    if gra:
        d["canal"] = d["canal"].str.strip().str.lower().replace({"app": "aplicativo"}).str.capitalize()
    if tot:
        d["valor_total"] = d["quantidade"].abs() * d["preco_unitario"]
    k = c2.columns(3)
    br = lambda v: f"{v:,.0f}".replace(",", ".")
    for col, nome, v, w in [
        (k[0], "Pedidos", len(d), len(verdade)),
        (k[1], "Pedidos na loja", (d.canal == "Loja").sum(), (verdade.canal == "Loja").sum()),
        (k[2], "Valor médio (R$)", d.valor_total.mean(), verdade.valor_total.mean()),
    ]:
        col.metric(nome, br(v), f"{(v / w - 1) * 100:+.1f}% vs. verdade".replace(".", ","), delta_color="off")
    c2.plotly_chart(px.bar(d.canal.value_counts().reset_index(), x="canal", y="count", labels={"canal": "", "count": "Linhas"}, color_discrete_sequence=[AZUL]))

with a2:
    cat = st.multiselect("Categorias", sorted(verdade.categoria.unique()), default=sorted(verdade.categoria.unique()))
    modo = st.radio("Pergunta", ["Dos pedidos de cada canal, quantos % atrasaram?", "Dos atrasados, quantos % são de cada canal?"])
    f = verdade[verdade.categoria.isin(cat)]
    if f.empty or f.atrasou.sum() == 0:
        st.warning("Sem casos neste filtro. Escolha ao menos uma categoria.")
    else:
        g = f.groupby("canal").atrasou.agg(["size", "sum"]).reset_index()
        g["pct"] = 100 * (g["sum"] / g["size"] if modo.startswith("Dos pedidos") else g["sum"] / g["sum"].sum())
        fig = px.bar(g, x="canal", y="pct", text_auto=".1f", labels={"canal": "", "pct": "%"}, color_discrete_sequence=[AZUL])
        if modo.startswith("Dos pedidos"):
            fig.add_hline(y=100 * f.atrasou.mean(), line_dash="dash", line_color=VERM, annotation_text="taxa geral")
        st.plotly_chart(fig)
        if g["size"].min() < 100:
            st.info("Há canal com menos de 100 pedidos neste filtro: a taxa oscila muito.")

with a3:
    st.write("Contratar uma transportadora que reduz atrasos. Em quais canais compensa?")
    x1, x2, x3 = st.columns(3)
    red = x1.slider("Redução dos atrasos (%)", 0, 100, 50)
    custo = x2.slider("Custo por pedido (R$)", 0.0, 10.0, 4.0, 0.25)
    perda = x3.slider("Custo de um atraso (R$)", 0, 150, 45)
    t = verdade.groupby("canal").atrasou.mean().reset_index(name="taxa")
    t["ganho"] = t.taxa * red / 100 * perda - custo
    t["situacao"] = np.where(t.ganho > 0, "compensa", "não compensa")
    st.plotly_chart(
        px.bar(
            t,
            x="canal",
            y="ganho",
            color="situacao",
            text_auto=".2f",
            labels={"ganho": "Ganho esperado por pedido (R$)", "canal": "", "situacao": ""},
            color_discrete_map={"compensa": VERDE, "não compensa": CLARO},
        )
    )
    st.write("Compensa em: **" + (", ".join(t[t.ganho > 0].canal) or "nenhum canal") + "**. Até onde a redução pode cair sem mudar a resposta?")
