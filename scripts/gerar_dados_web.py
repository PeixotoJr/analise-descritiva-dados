"""Leva os dados do curso aos laboratórios web. Uso: python scripts/gerar_dados_web.py

Grava em web/nucleo/:
    dados.js               tabelas e resumos pequenos
    dados_valores.js       colunas inteiras, para desenhar distribuições
    dados_pedidos_bruto.js a base bruta, só para o módulo de limpeza

São arquivos .js, e não .json, porque assim os laboratórios abrem com dois cliques, sem servidor.
"""

import json
from pathlib import Path

import pandas as pd
import statsmodels.formula.api as smf

RAIZ = Path(__file__).resolve().parents[1]
D, SAIDA = RAIZ / "datasets", RAIZ / "web" / "nucleo"
AVISO = "/* Gerado por scripts/gerar_dados_web.py. Não edite. Rede Aroeira: empresa fictícia, dados sintéticos. */\n"


def tabela(base, linha, coluna):
    """[[nome, casos com 1, casos com 0], ...], do maior para o menor percentual de 1."""
    t = pd.crosstab(base[linha], base[coluna])
    t = t.loc[(t[1] / t.sum(axis=1)).sort_values(ascending=False).index]
    return [[str(i), int(t.loc[i, 1]), int(t.loc[i, 0])] for i in t.index]


def modelo_cancelamento(cli):
    """Probabilidades da aula 20 nos 360 clientes de teste."""
    cli = cli.assign(app=(cli["canal_preferido"] == "Aplicativo").astype(int))
    treino = cli.sample(840, random_state=42)
    teste = cli.drop(treino.index)
    m = smf.logit("cancelou ~ satisfacao + reclamacoes + meses_relacionamento + app", treino).fit(disp=0)
    return {"p": m.predict(teste).round(6).tolist(), "y": teste["cancelou"].tolist()}


def recortes():
    """Pedidos e atrasos em cada um dos 60 recortes de canal, categoria e cidade."""
    p = pd.read_csv(D / "painel" / "painel_pedidos.csv")
    g = p.groupby(["canal", "categoria", "cidade"])["atrasou"].agg(["size", "sum"]).reset_index()
    return g.to_numpy().tolist()


def tres_lojas(lojas):
    """Receita média mensal por trimestre de três lojas, em R$ mil."""
    d = lojas[lojas["loja"].isin(["L01", "L02", "L05"])]
    t = d.pivot_table(index=pd.PeriodIndex(d["mes"].str[:7], freq="Q").astype(str), columns="loja", values="receita_mil")
    return {"trimestre": [f"{q[5]}T{q[2:4]}" for q in t.index], **{c: t[c].round(1).tolist() for c in t.columns}}


def coeficientes(cli):
    """Modelo da aula 19, ajustado aos 1.200 clientes."""
    m = smf.logit("cancelou ~ satisfacao + reclamacoes + meses_relacionamento + app", cli.assign(app=(cli["canal_preferido"] == "Aplicativo").astype(int))).fit(
        disp=0
    )
    return {k: round(float(v), 8) for k, v in m.params.items()}


def dados():
    ped, cli = pd.read_csv(D / "pedidos.csv"), pd.read_csv(D / "clientes.csv")
    lojas = pd.read_csv(D / "lojas_mensal.csv")
    cli["nota"] = pd.cut(cli["satisfacao"], [0, 2, 3, 5], labels=["Nota 1 ou 2", "Nota 3", "Nota 4 ou 5"]).astype(str)
    anual = lojas.groupby(lojas["mes"].str[:4])["receita_mil"].sum() / 1000
    return {
        "atraso_por_canal": tabela(ped, "canal", "atrasou"),
        "cancelamento_por_nota": tabela(cli, "nota", "cancelou"),
        "prazos_a_distancia": ped.loc[ped["canal"] != "Loja", "prazo_entrega_dias"].value_counts().sort_index().reset_index().to_numpy().tolist(),
        "receita_anual": {a: round(float(v), 4) for a, v in anual.items()},
        "marketing": lojas["marketing_mil"].tolist(),
        "receita": lojas["receita_mil"].tolist(),
        "recortes": recortes(),
        "tres_lojas": tres_lojas(lojas),
        "cancelamento": modelo_cancelamento(cli),
        "logistica": coeficientes(cli),
    }


def bruto():
    """Colunas da base bruta. Vazio vira null; categorias repetidas viram índices, para o arquivo ficar menor."""
    b = pd.read_csv(D / "pedidos_bruto.csv")
    saida = {"linhas": len(b)}
    for c in b.columns:
        if pd.api.types.is_numeric_dtype(b[c]):
            saida[c] = [None if pd.isna(v) else int(v) if float(v).is_integer() else float(v) for v in b[c]]
        else:
            codigos, nomes = pd.factorize(b[c])
            saida[c] = {"nomes": list(nomes), "codigos": codigos.tolist()}
    v = pd.read_csv(D / "pedidos.csv")
    saida["correta"] = {
        "linhas": len(v),
        "loja": int((v["canal"] == "Loja").sum()),
        "receita": round(float(v["valor_total"].sum()), 2),
        "media": float(v["valor_total"].mean()),
        "prazo_aplicativo": float(v.loc[v["canal"] == "Aplicativo", "prazo_entrega_dias"].mean()),
    }
    return saida


def valores():
    """Colunas inteiras, para os módulos que desenham distribuições."""
    ped, cli, lojas = (pd.read_csv(D / f"{n}.csv") for n in ("pedidos", "clientes", "lojas_mensal"))
    categorias = sorted(ped["categoria"].unique())
    return {
        "pedido": ped["valor_total"].tolist(),
        "categoria": ped["categoria"].map(categorias.index).tolist(),
        "categorias": categorias,
        "idade": cli["idade"].tolist(),
        "renda": cli["renda_mensal"].tolist(),
        "satisfacao": cli["satisfacao"].tolist(),
        "receita": lojas["receita_mil"].tolist(),
    }


def gravar(nome, chave, conteudo):
    texto = json.dumps(conteudo, ensure_ascii=False, separators=(",", ":"))
    (SAIDA / nome).write_text(f"{AVISO}window.ADD = window.ADD || {{}};\nwindow.ADD.{chave} = {texto};\n", encoding="utf-8")
    print(nome, f"{(SAIDA / nome).stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    gravar("dados.js", "DADOS", dados())
    gravar("dados_valores.js", "VALORES", valores())
    gravar("dados_pedidos_bruto.js", "BRUTO", bruto())
