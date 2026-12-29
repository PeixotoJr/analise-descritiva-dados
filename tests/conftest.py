import os
import shutil
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
for pasta in ("python", "scripts", "tests/notebooks", "tests/reprodutibilidade"):
    sys.path.insert(0, str(RAIZ / pasta))


@pytest.fixture(scope="session")
def navegador():
    """Chrome ou Chromium instalado, que abre as páginas direto do disco, como o aluno."""
    pw = pytest.importorskip("playwright.sync_api", reason="Instale requirements-dev.txt.")
    chrome = os.environ.get("CHROME") or next(filter(None, map(shutil.which, ("google-chrome", "chromium", "chrome"))), None)
    with pw.sync_playwright() as p:
        try:
            b = p.chromium.launch(executable_path=chrome, args=["--no-sandbox"])
        except pw.Error:
            pytest.skip("Sem navegador: rode 'playwright install chromium' ou informe a variável CHROME.")
        yield b
        b.close()


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    """No GitHub, teste pulado conta como falha: um navegador ausente não pode parecer aprovação."""
    r = yield
    if r.skipped and os.environ.get("SEM_PULAR"):
        r.outcome, r.longrepr = "failed", f"pulado com SEM_PULAR ligado: {r.longrepr}"
    return r
