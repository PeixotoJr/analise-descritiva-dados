"""Nenhum material do professor, dado pessoal ou chave pode estar no repositório ou no seu histórico."""

import subprocess
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))
from verificar_publicacao import examinar, verificar  # noqa: E402


def test_repositorio_limpo():
    assert verificar(RAIZ) == []


@pytest.mark.parametrize(
    "nome",
    [
        "atividades/lista_unidade_01_" + "gabarito_professor.md",
        "laboratorios/unidade_01/solucoes_professor/x.ipynb",
        "lab07_amostragem_" + "solucao.ipynb",
        "avaliacoes/av3_prova_escrita.md",
        "avaliacoes/av1_estudo.md",
        "scripts/gerar_laboratorios_u4.py",
        "scripts/lab_base.py",
        "scripts/__pycache__/x.cpython-313.pyc",
        "entrega.zip",
    ],
)
def test_nome_proibido(nome):
    assert examinar(nome, b"x")


@pytest.mark.parametrize(
    "texto",
    [
        "# Solução de " + "referência",
        "Lista (uso do " + "professor)",
        "AIza" + "A" * 35,
        "ghp_" + "a" * 36,
        "111.222.333" + "-44",
        "aluno" + "@" + "exemplo.com",
        "(85) 99999" + "-1234",
    ],
)
def test_conteudo_proibido(texto):
    assert examinar("notas/a01.md", texto.encode())


@pytest.mark.parametrize("texto", ["Contato: julio.peixoto@unifor.br", "Taxa de atraso: 110 de 515 (21,4%)", "O gabarito comentado fica com o professor."])
def test_conteudo_aceito(texto):
    assert examinar("notas/a01.md", texto.encode()) == []


def test_pdf_ilegivel_nao_passa():
    assert examinar("aula.pdf", b"%PDF-1.7 quebrado")


def test_acha_no_historico(tmp_path):
    """Apagar o arquivo não resolve: a trava precisa achá-lo nos registros antigos."""

    def g(*a):
        subprocess.run(["git", "-C", str(tmp_path), "-c", "user.name=t", "-c", "user.email=t@t", *a], check=True, capture_output=True)

    alvo = tmp_path / "notas.md"
    g("init", "-q")
    alvo.write_text("# Solução de " + "referência", encoding="utf-8")
    g("add", "."), g("commit", "-qm", "erro")
    alvo.unlink()
    g("add", "-A"), g("commit", "-qm", "apaga")
    assert any(x.startswith("histórico") for x in verificar(tmp_path))
