"""Auditoria e padronização de bases (aulas 5 e 6)."""

import pandas as pd


def _chave(serie):
    return serie.astype("string").str.strip().str.lower()


def repetidas(tabela, chave=None):
    """Conta linhas repetidas: idênticas ou, se houver chave, com a mesma chave."""
    return int(tabela.duplicated(subset=chave).sum())


def vazios(tabela):
    """Quantidade e porcentagem de vazios, só das colunas que os têm."""
    n = tabela.isna().sum()
    r = pd.DataFrame({"vazios": n, "%": 100 * n / max(len(tabela), 1)})
    return r[r["vazios"] > 0].sort_values("vazios", ascending=False)


def grafias(coluna):
    """Agrupa textos que só diferem em maiúsculas ou espaços e devolve os grupos com mais de uma forma."""
    s = coluna.dropna().astype("string")
    g = s.groupby(_chave(s)).unique()
    return {k: sorted(v) for k, v in g.items() if len(v) > 1}


def padronizar(coluna, sinonimos=None):
    """Tira espaços, uniformiza maiúsculas e aplica sinônimos, como {"app": "aplicativo"}. Preserva vazios."""
    s = _chave(coluna)
    return s.replace(sinonimos or {}).str.capitalize()


def auditar(tabela, chave=None, regras=None):
    """Resumo dos problemas. `regras` é {descrição: função que recebe a tabela e devolve True onde há defeito}."""
    linhas = [("unicidade", "linhas idênticas", repetidas(tabela))]
    if chave:
        linhas.append(("unicidade", f"chave repetida: {chave}", repetidas(tabela, chave)))
    linhas += [("completude", f"vazios em {c}", int(n)) for c, n in vazios(tabela)["vazios"].items()]
    for c in tabela.columns:
        if not pd.api.types.is_numeric_dtype(tabela[c]) and (g := grafias(tabela[c])):
            linhas.append(("consistência", f"grafias diferentes em {c}", len(g)))
    linhas += [("validade", nome, int(regra(tabela).sum())) for nome, regra in (regras or {}).items()]
    return pd.DataFrame(linhas, columns=["dimensão", "problema", "quantidade"])
