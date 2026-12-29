"""Executa cada notebook e chama cada controle. Se a pasta de soluções estiver presente, ela também é testada.

Para um só: pytest tests/notebooks -k lab07
"""

import os
import shutil
from pathlib import Path

import nbformat
import pytest
from casos import CASOS
from nbclient import NotebookClient

RAIZ = Path(__file__).resolve().parents[2]
NOTEBOOKS = sorted((RAIZ / "laboratorios").rglob("lab*.ipynb"))


def test_todo_laboratorio_tem_casos():
    assert {f.name[:5] for f in NOTEBOOKS} == set(CASOS) and len(CASOS) == 35


@pytest.mark.parametrize("arquivo", NOTEBOOKS, ids=lambda f: f.stem)
def test_executa(arquivo, tmp_path):
    """Roda numa cópia, para que os arquivos criados pelos laboratórios não sujem o repositório."""
    pasta = tmp_path / arquivo.parent.relative_to(RAIZ)  # mesmos caminhos do repositório, para testar também a localização das bases
    pasta.mkdir(parents=True)
    shutil.copytree(RAIZ / "datasets", tmp_path / "datasets")
    nb = nbformat.read(arquivo, 4)
    nb.cells.append(nbformat.v4.new_code_cell(CASOS[arquivo.name[:5]]))
    os.environ.setdefault("PYDEVD_DISABLE_FILE_VALIDATION", "1")
    cliente = NotebookClient(nb, timeout=180, startup_timeout=60, kernel_name="python3", resources={"metadata": {"path": str(pasta)}})
    cliente.comm_open_handlers = {}  # sem isto, cada controle faz o nbclient esperar até o limite de tempo
    cliente.execute()
    saidas = [o for c in nb.cells if c.cell_type == "code" for o in c.outputs]
    assert not [o for o in saidas if o.output_type == "error"]  # erro dentro de um controle interativo
    assert not [o.text[:300] for o in saidas if o.output_type == "stream" and o.name == "stderr" and "Error" in o.text]


@pytest.mark.parametrize("arquivo", NOTEBOOKS, ids=lambda f: f.stem)
def test_molde(arquivo):
    """Todo laboratório tem as mesmas partes e não guarda saídas de execução."""
    nb = nbformat.read(arquivo, 4)
    texto = "\n".join(c.source for c in nb.cells)
    for parte in (
        "**Objetivo:**",
        "**Problema empresarial:**",
        "## Fundamentação",
        "# PREPARAÇÃO",
        "## Base e variáveis",
        "### ",
        "## Questões para interpretação",
        "## Desafios adicionais",
    ):
        assert parte in texto, f"falta {parte}"
    assert not any(c.get("outputs") for c in nb.cells)
