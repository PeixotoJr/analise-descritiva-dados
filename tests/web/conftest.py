"""Abre os laboratórios direto do disco, como o aluno, num Chrome ou Chromium instalado."""

import os
import shutil

import pytest


@pytest.fixture(scope="session")
def navegador():
    pw = pytest.importorskip("playwright.sync_api", reason="Instale requirements-dev.txt.")
    chrome = os.environ.get("CHROME") or next(filter(None, map(shutil.which, ("google-chrome", "chromium", "chrome"))), None)
    with pw.sync_playwright() as p:
        try:
            b = p.chromium.launch(executable_path=chrome, args=["--no-sandbox"])
        except pw.Error:
            pytest.skip("Sem navegador: rode 'playwright install chromium' ou informe a variável CHROME.")
        yield b
        b.close()
