"""Bases intactas, geradores que as reproduzem e números do material iguais aos do código."""

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from analise import dados, descritiva
from calculos import br, valores

RAIZ = Path(__file__).resolve().parents[2]
REFERENCIA = json.loads((Path(__file__).parent / "valores_referencia.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("nome", REFERENCIA)
def test_valor_de_referencia(nome):
    assert valores()[nome] == REFERENCIA[nome]


def test_nenhum_valor_sem_referencia():
    assert set(valores()) == set(REFERENCIA)


@pytest.mark.parametrize("nome", dados.ESPERADO)
def test_bases_intactas(nome):
    dados.carregar(nome)


def test_geradores_reproduzem_as_bases(tmp_path):
    (tmp_path / "scripts").mkdir()
    for s in ("gerar_datasets.py", "gerar_dados_painel.py"):
        shutil.copy(RAIZ / "scripts" / s, tmp_path / "scripts")
        subprocess.run([sys.executable, str(tmp_path / "scripts" / s)], check=True, capture_output=True)
    for nome in dados.ESPERADO:
        assert (tmp_path / "datasets" / nome).read_bytes() == (RAIZ / "datasets" / nome).read_bytes(), nome


def test_guia_do_data_studio():
    """Todos os números da seção de conferência do guia, inclusive a tabela dos 12 meses."""
    guia = (RAIZ / "guias/guia_data_studio.md").read_text(encoding="utf-8")
    for k in "pedidos valor_total taxa_rede ate_7_dias ticket_medio taxa_aplicativo taxa_site taxa_loja pedidos_fevereiro media_das_taxas".split():
        assert REFERENCIA[k] in guia, k
    m = pd.read_csv(RAIZ / "datasets/painel/painel_pedidos.csv", parse_dates=["data"])
    g = m.groupby(m["data"].dt.month)["atrasou"].agg(["size", "mean"])
    assert "| Pedidos | " + " | ".join(str(x) for x in g["size"]) + " |" in guia
    assert "| Atraso (%) | " + " | ".join(br(100 * x) for x in g["mean"]) + " |" in guia


def test_convencoes_de_calculo():
    """Os exemplos numéricos de docs/convencoes-de-calculo.md."""
    t = (RAIZ / "docs/convencoes-de-calculo.md").read_text(encoding="utf-8")
    x = [1, 2, 4, 7, 8, 9, 12, 30]
    s = pd.Series(x)
    b2 = ((s - s.mean()) ** 4).mean() / ((s - s.mean()) ** 2).mean() ** 2
    esperado = [
        br(np.std(x), 2),
        br(s.std(), 2),
        *(br(q, 2) for q in descritiva.quartis(x)[::2]),
        *(br(q, 2) for q in descritiva.quartis(x, "interpolacao")[::2]),
        br(b2, 2),
        br(b2 - 3, 2),
        br(s.kurt(), 2),
    ]
    assert [e for e in esperado if e not in t] == []
    for k in "taxa_rede media_das_taxas recorte_pequeno".split():
        assert REFERENCIA[k] in t


def test_dicionario_cobre_todas_as_colunas():
    t = (RAIZ / "docs/dicionario-de-dados.md").read_text(encoding="utf-8")
    for nome, (linhas, colunas) in dados.ESPERADO.items():
        parte = t[t.index(f"## `{nome}`") :].split("\n## ")[0]
        assert br(linhas, 0) in parte, nome
        assert [c for c in colunas if f"`{c}`" not in parte and "Mesmas colunas" not in parte] == [], nome


def test_sem_dado_pessoal_nas_bases():
    proibidas = re.compile(r"nome|cpf|e-?mail|telefone|celular|endereco|nascimento", re.I)
    assert [c for _, cols in dados.ESPERADO.values() for c in cols if proibidas.search(c)] == []
