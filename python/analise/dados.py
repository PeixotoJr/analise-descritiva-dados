"""Leitura e verificação das bases da Rede Aroeira (sintéticas)."""

from pathlib import Path

import numpy as np
import pandas as pd

PASTA = Path(__file__).resolve().parents[2] / "datasets"
ESPERADO = {
    "clientes.csv": (1200, "id_cliente idade cidade canal_preferido renda_mensal meses_relacionamento satisfacao reclamacoes cancelou".split()),
    "pedidos.csv": (3000, "id_pedido data id_cliente categoria canal quantidade preco_unitario valor_total prazo_entrega_dias atrasou".split()),
    "pedidos_bruto.csv": (3060, "id_pedido data id_cliente categoria canal quantidade preco_unitario valor_total prazo_entrega_dias atrasou".split()),
    "lojas_mensal.csv": (288, "loja mes area_m2 funcionarios marketing_mil temperatura_c receita_mil consumo_kwh".split()),
    "painel/painel_pedidos.csv": (3000, "id_pedido data canal categoria cidade valor_total prazo_entrega_dias atrasou".split()),
    "painel/painel_lojas.csv": (144, "loja mes area_m2 receita_mil receita_2024_mil meta_mil".split()),
}


def carregar(nome, **opcoes):
    """Lê uma base do curso e confere linhas e colunas. As opções vão para pandas.read_csv."""
    if nome not in ESPERADO:
        raise ValueError(f"Base desconhecida: {nome!r}. Use uma destas: {', '.join(ESPERADO)}.")
    tabela = pd.read_csv(PASTA / nome, **opcoes)
    linhas, colunas = ESPERADO[nome]
    if not {"usecols", "nrows", "index_col", "names"} & set(opcoes) and (len(tabela) != linhas or list(tabela.columns) != colunas):
        raise ValueError(f"{nome} foi alterada: esperava {linhas} linhas e as colunas {colunas}.")
    return tabela


def numeros(valores, minimo=1):
    """Converte para vetor numérico sem vazios. Recusa texto e amostra menor que o mínimo."""
    serie = pd.Series(valores)
    if not pd.api.types.is_numeric_dtype(serie) and len(serie):
        raise TypeError("A coluna não é numérica. Converta com pandas.to_numeric e trate o que falhar.")
    x = serie.dropna().to_numpy(dtype=float)
    if np.isinf(x).any():
        raise ValueError("Há valores infinitos.")
    if len(x) < minimo:
        raise ValueError(f"São necessários ao menos {minimo} valores; há {len(x)}.")
    return x
