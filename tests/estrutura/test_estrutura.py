"""Links relativos que existem, 36 aulas no planejamento e README em dia."""

import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
MD = [p for p in RAIZ.rglob("*.md") if not {".git", ".venv", "node_modules", ".pytest_cache", "build"} & set(p.relative_to(RAIZ).parts)]


def test_links_relativos_existem():
    quebrados = []
    for f in MD:
        for alvo in re.findall(r"\]\(([^)\s]+)\)", f.read_text(encoding="utf-8")):
            if not re.match(r"https?:|mailto:|#", alvo) and not (f.parent / alvo.split("#")[0]).exists():
                quebrados.append(f"{f.relative_to(RAIZ)} -> {alvo}")
    assert quebrados == []


def test_planejamento_em_dia():
    """Se falhar: python scripts/gerar_planejamento.py."""
    r = subprocess.run([sys.executable, str(RAIZ / "scripts/gerar_planejamento.py"), "--conferir"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_navegacao_tem_36_aulas():
    t = (RAIZ / "README.md").read_text(encoding="utf-8")
    assert re.findall(r"^\| A(\d\d) \|", t, re.M) == [f"{i:02d}" for i in range(1, 37)]
