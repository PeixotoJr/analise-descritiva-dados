"""Regras de segurança dos fluxos do GitHub Actions."""

import re
from pathlib import Path

import pytest
import yaml

RAIZ = Path(__file__).resolve().parents[2]
FLUXOS = sorted((RAIZ / ".github/workflows").glob("*.yml"))


def ler(f):
    d = yaml.safe_load(f.read_text(encoding="utf-8"))
    return d | {"on": d.pop(True)}  # o YAML 1.1 lê a chave "on" como verdadeiro


def passos(d):
    return [p for j in d["jobs"].values() for p in j.get("steps", [])]


def test_fluxos_previstos():
    assert {f.name for f in FLUXOS} == {"python.yml", "web.yml", "seguranca.yml", "slides.yml", "portal.yml"}


@pytest.mark.parametrize("f", FLUXOS, ids=lambda f: f.stem)
def test_seguro(f):
    d, texto = ler(f), f.read_text(encoding="utf-8")
    assert d["permissions"] == {"contents": "read"}
    assert "pull_request_target" not in d["on"] and "secrets." not in texto and "continue-on-error" not in texto
    for p in passos(d):
        if "uses" in p:  # versão presa ao código do commit: uma etiqueta pode ser trocada por outra pessoa
            assert re.fullmatch(r"actions/[a-z-]+@[0-9a-f]{40}", p["uses"]), p["uses"]
        assert "${{" not in p.get("run", ""), "passe valores por env, e não dentro do comando"
        if p.get("uses", "").startswith("actions/checkout"):
            assert p["with"]["persist-credentials"] is False
    for nome, j in d["jobs"].items():
        assert "uses" in j or j["timeout-minutes"] <= 60, nome


def test_so_o_portal_publica_e_so_depois_da_seguranca():
    for f in FLUXOS:
        for nome, j in ler(f)["jobs"].items():
            if "permissions" in j or "deploy-pages" in str(j):
                assert (f.name, nome) == ("portal.yml", "publicar")
    d = ler(RAIZ / ".github/workflows/portal.yml")
    j = d["jobs"]
    assert set(j["gerar"]["needs"]) == {"seguranca", "python", "web", "slides"} and j["publicar"]["needs"] == "gerar"
    assert j["seguranca"]["uses"].endswith("seguranca.yml") and "if" not in j["seguranca"] and "if" not in j["gerar"]
    assert j["publicar"]["if"] == "vars.PUBLICAR_PORTAL == 'sim' && github.ref == 'refs/heads/main'"
    assert d["on"]["push"] == {"branches": ["main"]} and "pull_request" not in d["on"]


def test_seguranca_le_o_historico_inteiro():
    d = ler(RAIZ / ".github/workflows/seguranca.yml")
    checkout = next(p for p in passos(d) if "checkout" in p.get("uses", ""))
    assert checkout["with"]["fetch-depth"] == 0
    assert any("verificar_publicacao.py" in p.get("run", "") for p in passos(d))


def test_todo_teste_roda_em_algum_fluxo():
    comandos = " ".join(p.get("run", "") for f in FLUXOS for p in passos(ler(f)))
    pastas = {p.parent.relative_to(RAIZ).as_posix() for p in (RAIZ / "tests").rglob("test_*.py")}
    assert [p for p in sorted(pastas) if p not in comandos] == []
    assert all(
        ler(f)["jobs"][j]["env"]["SEM_PULAR"] == "1"
        for f in FLUXOS
        for j, c in ler(f)["jobs"].items()
        if any("pytest" in p.get("run", "") for p in c.get("steps", []))
    )


def test_comandos_citam_arquivos_que_existem():
    comandos = " ".join(p.get("run", "") for f in FLUXOS for p in passos(ler(f)))
    assert [a for a in re.findall(r"\b(?:scripts|tests)/[\w/.]+", comandos) if not (RAIZ / a).exists()] == []
