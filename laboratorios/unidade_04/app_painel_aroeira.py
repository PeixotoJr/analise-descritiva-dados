"""Painel de entregas da Rede Aroeira (Streamlit): versões executiva, analítica e operacional.
Uso, a partir da raiz:  streamlit run laboratorios/unidade_04/app_painel_aroeira.py
Todas as versões usam a mesma função resumo(): uma fonte, uma fórmula, um número."""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DADOS = Path(__file__).resolve().parents[2] / "datasets" / "painel" / "painel_pedidos.csv"
AZUL, VERM, CINZA = "#132190", "#D70000", "#9A9A9A"
META, META_7D, MINIMO = 0.08, 0.90, 30  # metas hipotéticas; MINIMO = menor grupo com taxa exibida
st.set_page_config(page_title="Entregas da Rede Aroeira", layout="wide")


@st.cache_data
def ler():
    return pd.read_csv(DADOS, parse_dates=["data"], dtype={"id_pedido": str})


def resumo(d):
    n = len(d)
    k = int(d.atrasou.sum())
    return dict(n=n, k=k, taxa=k / n if n else None, ate7=(d.prazo_entrega_dias <= 7).mean() if n else None)


def pct(v, casas=1):
    return f"{100 * v:.{casas}f}%".replace(".", ",")


def milhar(v):
    return f"{v:,.0f}".replace(",", ".")


def cartao_taxa(alvo, titulo, r):
    """Mostra a taxa com numerador e denominador; em grupo pequeno, só a contagem."""
    if r["n"] < MINIMO:
        alvo.metric(titulo, "—", f"{r['k']} de {r['n']}: grupo pequeno", delta_color="off")
    else:
        alvo.metric(titulo, pct(r["taxa"]), f"{r['k']} de {milhar(r['n'])} | meta até {pct(META, 0)}", delta_color="off")


def por_grupo(d, col):
    t = d.groupby(col).atrasou.agg(pedidos="size", atrasos="sum").reset_index()
    t["taxa"] = 100 * t.atrasos / t.pedidos
    return t


base = ler()
st.title("Entregas da Rede Aroeira, 2025")
st.caption(f"Empresa fictícia, dados sintéticos. Pedidos de {base.data.min():%d/%m/%Y} a {base.data.max():%d/%m/%Y}. Atraso: entregue após o prazo prometido.")
exe, ana, ope = st.tabs(["Executivo", "Analítico", "Operacional"])

with exe:  # 2 minutos: síntese, três cartões, um gráfico, um pedido
    r = resumo(base)
    c = por_grupo(base, "canal").sort_values("taxa")
    pior = c.iloc[-1]
    st.subheader(f"A rede está {'dentro' if r['taxa'] <= META else 'fora'} da meta de atraso; o canal mais crítico é {pior.canal}")
    a, b, e = st.columns(3)
    cartao_taxa(a, "Taxa de atraso", r)
    b.metric("Entregues em até 7 dias", pct(r["ate7"]), f"meta {pct(META_7D, 0)}", delta_color="off")
    cartao_taxa(e, pior.canal, resumo(base[base.canal == pior.canal]))
    fig = px.bar(c, x="taxa", y="canal", orientation="h", text=[pct(v / 100) for v in c.taxa], labels={"taxa": "% dos pedidos do canal", "canal": ""})
    fig.update_traces(marker_color=[VERM if k == pior.canal else CINZA for k in c.canal])
    fig.add_vline(x=100 * META, line_dash="dash", annotation_text="meta")
    fig.update_layout(height=260, template="plotly_white")
    st.plotly_chart(fig, key="exe")
    st.info("Decisão pedida: autorizar um teste de 60 dias com nova promessa de prazo no aplicativo. Limite: a base não traz o prazo prometido.")

with ana:  # investigar: poucos filtros, denominador sempre visível
    f1, f2, f3 = st.columns(3)
    canais, cats, cids = (sorted(base[k].unique()) for k in ("canal", "categoria", "cidade"))
    s1 = f1.multiselect("Canal", canais, canais)
    s2 = f2.multiselect("Categoria", cats, cats)
    s3 = f3.multiselect("Cidade", cids, cids)
    d = base[base.canal.isin(s1) & base.categoria.isin(s2) & base.cidade.isin(s3)]
    r = resumo(d)
    if r["n"] == 0:
        st.warning("Nenhum pedido neste filtro. Marque ao menos uma opção em cada lista.")
    else:
        a, b, e = st.columns(3)
        cartao_taxa(a, "Taxa no filtro", r)
        b.metric("Pedidos", milhar(r["n"]), f"{pct(r['n'] / len(base))} da base", delta_color="off")
        e.metric("Parte dos atrasos da rede", pct(r["k"] / base.atrasou.sum()), "base: todos os atrasos", delta_color="off")
        g1, g2 = st.columns([2, 1])
        m = por_grupo(d.assign(mes=d.data.dt.month), "mes")
        fig = px.line(
            m,
            x="mes",
            y="taxa",
            markers=True,
            hover_data=["pedidos", "atrasos"],
            labels={"mes": "mês de 2025", "taxa": "atraso (%)"},
            title="Está melhorando?",
            color_discrete_sequence=[AZUL],
        )
        fig.add_hline(y=100 * META, line_dash="dash", annotation_text="meta")
        fig.update_yaxes(rangemode="tozero")
        fig.update_layout(template="plotly_white")
        g1.plotly_chart(fig, key="linha")
        corte = g2.radio("Comparar por", ["canal", "categoria", "cidade"], horizontal=True)
        t = por_grupo(d, corte).sort_values("taxa", ascending=False)
        t["aviso"] = t.pedidos.lt(MINIMO).map({True: "grupo pequeno", False: ""})
        g2.dataframe(t.round(1), hide_index=True)
        st.caption(f"Grupos com menos de {MINIMO} pedidos são instáveis: compare a contagem, não a taxa.")

with ope:  # agir: lista ordenada, sem dado pessoal
    q = base[base.atrasou == 1]
    dias = st.slider("Mostrar pedidos atrasados dos últimos (dias)", 7, 90, 30)
    q = q[q.data > base.data.max() - pd.Timedelta(days=dias)].sort_values(["prazo_entrega_dias", "data"], ascending=[False, True])
    st.metric("Pedidos para tratar", milhar(len(q)))
    st.dataframe(q[["id_pedido", "data", "canal", "categoria", "cidade", "prazo_entrega_dias"]], hide_index=True)
    st.download_button("Baixar a lista (CSV)", q.to_csv(index=False).encode("utf-8"), "pedidos_atrasados.csv")
