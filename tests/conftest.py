import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
for pasta in ("python", "scripts", "tests/notebooks", "tests/reprodutibilidade"):
    sys.path.insert(0, str(RAIZ / pasta))
