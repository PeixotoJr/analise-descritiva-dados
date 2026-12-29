"""Recalcula, a partir das bases, os números citados em slides, listas e guias."""

from decimal import ROUND_HALF_UP, Decimal
from functools import cache
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from analise import indicadores

D = Path(__file__).resolve().parents[2] / "datasets"


def br(v, casas=1):
    """1234.5 -> "1.234,5"."""
    v = Decimal(repr(round(float(v), 10))).quantize(Decimal(1).scaleb(-casas), ROUND_HALF_UP)  # 21,25 vira 21,3, como na conta à mão
    return f"{v:,.{casas}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def pct(v, casas=1):
    return br(100 * v, casas) + "%"


@cache
def valores():
    """{nome: texto como aparece no material}."""
    ped, cli, loj = (
        pd.read_csv(D / "pedidos.csv", parse_dates=["data"]),
        pd.read_csv(D / "clientes.csv"),
        pd.read_csv(D / "lojas_mensal.csv", parse_dates=["mes"]),
    )
    bruto, meta = pd.read_csv(D / "pedidos_bruto.csv"), pd.read_csv(D / "painel" / "painel_lojas.csv")
    loj["fim"] = (loj.mes.dt.month >= 11).astype(int)
    tx, n = ped.groupby("canal").atrasou.mean(), ped.groupby("canal").size()
    rede = loj.groupby("mes").receita_mil.sum() / 1000
    ano = rede.groupby(rede.index.year).sum()
    junto = ped.merge(cli, on="id_cliente", validate="many_to_one")
    teve = cli.set_index("id_cliente").cancelou.groupby(ped.groupby("id_cliente").atrasou.max()).mean()
    porte = loj.groupby("loja").agg(kwh=("consumo_kwh", "mean"), area=("area_m2", "first"), receita=("receita_mil", "mean"))
    simples = smf.ols("receita_mil ~ marketing_mil", loj).fit()
    multipla = smf.ols("receita_mil ~ marketing_mil + area_m2 + fim", loj).fit()
    aux = smf.ols("area_m2 ~ marketing_mil + funcionarios + fim", loj).fit()
    ic = simples.conf_int().loc["marketing_mil"]
    alvo = meta.groupby("loja")[["receita_mil", "meta_mil"]].sum()
    dias = pd.crosstab(ped.data.dt.dayofweek, ped.data.dt.month)
    recorte = ped[(ped.canal == "Aplicativo") & (ped.categoria == "Eletro") & ped.id_cliente.isin(cli[cli.cidade == "Maracanaú"].id_cliente)]
    w = indicadores.wilson(int(recorte.atrasou.sum()), len(recorte))
    aplic, loja, site = (ped[ped.canal == c].prazo_entrega_dias for c in ("Aplicativo", "Loja", "Site"))
    cli["app"] = (cli.canal_preferido == "Aplicativo").astype(int)
    treino = cli.sample(840, random_state=42)
    teste = cli.drop(treino.index)
    avisar = smf.logit("cancelou ~ satisfacao + reclamacoes + meses_relacionamento + app", treino).fit(disp=0).predict(teste) >= 0.20
    return {
        "logistica_apontados": str(avisar.sum()),
        "logistica_acertos": str((avisar & (teste.cancelou == 1)).sum()),
        "pedidos": br(len(ped), 0),
        "linhas_bruto": br(len(bruto), 0),
        "atrasos_rede": str(ped.atrasou.sum()),
        "taxa_rede": pct(ped.atrasou.mean()),
        "taxa_aplicativo": pct(tx["Aplicativo"]),
        "taxa_site": pct(tx["Site"]),
        "taxa_loja": pct(tx["Loja"]),
        "pedidos_loja": br(n["Loja"], 0),
        "parte_aplicativo_nos_atrasos": pct(ped[ped.atrasou == 1].canal.eq("Aplicativo").mean()),
        "media_das_taxas": pct(tx.mean()),
        "valor_total": br(ped.valor_total.sum(), 2),
        "ticket_medio": br(ped.valor_total.mean(), 0),
        "ate_7_dias": pct((ped.prazo_entrega_dias <= 7).mean()),
        "aplicativo_ate_10_dias": pct((aplic <= 10).mean(), 0),
        "loja_ate_3_dias": pct((loja <= 3).mean(), 0),
        "site_ate_3_dias": pct((site <= 3).mean(), 0),
        "pedidos_fevereiro": str((ped.data.dt.month == 2).sum()),
        "maior_celula_dia_mes": str(dias.max().max()),
        "recorte_pequeno": pct(recorte.atrasou.mean()),
        "recorte_wilson_min": pct(w[0], 0),
        "recorte_wilson_max": pct(w[1], 0),
        "clientes": br(len(cli), 0),
        "cancelamentos": str(cli.cancelou.sum()),
        "cancelamento": pct(cli.cancelou.mean()),
        "cancelamento_apos_juncao": pct(junto.cancelou.mean()),
        "cancelamento_com_atraso": pct(teve[1]),
        "cancelamento_sem_atraso": pct(teve[0]),
        "satisfacao_4_ou_5": pct((cli.satisfacao >= 4).mean()),
        "renda_media": br(cli.renda_mensal.mean(), 0),
        "abaixo_da_renda_media": pct((cli.renda_mensal < cli.renda_mensal.mean()).mean()),
        "receita_2024": br(ano[2024], 2),
        "receita_2025": br(ano[2025], 2),
        "crescimento": pct(ano[2025] / ano[2024] - 1),
        "crescimento_nov_dez": pct(rede["2025-11":].sum() / rede["2024-11":"2024-12"].sum() - 1),
        "receita_sobre_meta": pct(meta.receita_mil.sum() / meta.meta_mil.sum()),
        "meta_l06": pct(alvo.loc["L06", "receita_mil"] / alvo.loc["L06", "meta_mil"]),
        "media_movel_final": br(rede.rolling(12).mean().iloc[-1], 2),
        "energia_l02": br(porte.kwh["L02"] / porte.area["L02"], 1),
        "receita_media_l02": br(porte.receita["L02"], 0),
        "r_marketing_receita_quadrado": br(simples.rsquared, 3),
        "inclinacao_simples": br(simples.params["marketing_mil"], 2),
        "erro_padrao_simples": br(simples.bse["marketing_mil"], 3),
        "ic_simples_min": br(ic[0], 2),
        "ic_simples_max": br(ic[1], 2),
        "r2_multipla": br(multipla.rsquared, 3),
        "erro_multipla": br(np.sqrt(multipla.mse_resid), 1),
        "vif_area": br(1 / (1 - aux.rsquared), 1),
    }
