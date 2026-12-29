"""Trava de publicação: procura material do professor, dados pessoais e chaves nos arquivos e em todo o histórico do Git.
Uso: python scripts/verificar_publicacao.py [pasta]. Termina com código 1 se encontrar algo."""

import io
import re
import subprocess
import sys
from fnmatch import fnmatch
from pathlib import Path

NOMES_PROIBIDOS = [
    "*_professor.*",
    "*solucoes_professor/*",
    "*_solucao.*",
    "*gabarito*",
    "*av1_*",
    "*av2_*",
    "*av3_*",
    "*gerar_laboratorios_u*",
    "*lab_base*",
    "*diagnostico_fase1*",
    "*__pycache__*",
    "*.pyc",
    "*.zip",
    "*.7z",
    "*.tar*",
    "*.rar",
    "*.env",
    "*secrets.toml",
]
# Os textos são montados em partes para que este arquivo não acuse a si mesmo.
TEXTOS_PROIBIDOS = ["solução de " + "referência", "(uso do " + "professor)", "prova " + "escrita – gabarito", "duração sugerida:** " + "100 min"]
# Quadros dos slides 12 e 20 com o enunciado das avaliações: na fonte e no PDF, onde o título pode vir sem espaços.
TEXTOS_PROIBIDOS += ["av1, parte 2: " + "parecer descritivo", "av2: explicar, " + "prever e responder"]
PADROES = {
    "chave do Google": r"AIza[0-9A-Za-z_\-]{30,}",
    "chave do GitHub": r"(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})",
    "chave privada": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "chave de API": r"\bsk-[A-Za-z0-9_\-]{24,}",
    "CPF": r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b",
    "e-mail": r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,}",
    "telefone": r"\(\d{2}\)\s?9?\d{4}-\d{4}",
}
EMAILS_ACEITOS = {"julio.peixoto@unifor.br"}  # contato institucional, já impresso nos slides


def examinar(nome, dados):
    """Devolve os problemas de um arquivo, dado o nome e o conteúdo em bytes."""
    p = [f"{nome}: nome proibido ({r})" for r in NOMES_PROIBIDOS if fnmatch(nome.lower(), r)][:1]
    if dados[:5] == b"%PDF-":
        try:
            from pypdf import PdfReader

            texto = "\n".join(pg.extract_text() or "" for pg in PdfReader(io.BytesIO(dados)).pages)
        except Exception as e:  # um PDF que não se consegue ler não pode ser aprovado
            return [*p, f"{nome}: PDF não verificado ({type(e).__name__})"]
    elif b"\0" in dados[:4096]:
        return p
    else:
        texto = dados.decode("utf-8", errors="ignore")
    if nome.endswith(".ipynb"):
        texto = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m[1], 16)), texto)
    baixo = re.sub(r"\s+", " ", texto.lower())
    p += [f'{nome}: contém "{t}"' for t in TEXTOS_PROIBIDOS if t in baixo]
    for tipo, r in PADROES.items():
        if any(tipo != "e-mail" or a.lower() not in EMAILS_ACEITOS for a in re.findall(r, texto)):
            p.append(f"{nome}: possível {tipo}")
    return p


def git(raiz, *args):
    return subprocess.run(["git", "-C", str(raiz), *args], capture_output=True, check=True).stdout


def arquivos_atuais(raiz):
    """Arquivos versionados e novos, sem os ignorados."""
    nomes = git(raiz, "ls-files", "-z", "--cached", "--others", "--exclude-standard").decode().split("\0")
    return [(n, (raiz / n).read_bytes()) for n in sorted(set(nomes)) if n and (raiz / n).is_file()]


def historico(raiz):
    """Todo conteúdo já registrado, em qualquer ramo ou etiqueta, com todos os nomes que teve."""
    vistos = set()
    for commit in git(raiz, "rev-list", "--all").decode().split():
        for item in git(raiz, "ls-tree", "-r", "-z", commit).decode().split("\0"):
            if not item:
                continue
            meta, nome = item.split("\t", 1)
            _, tipo, codigo = meta.split()
            if tipo == "blob" and (codigo, nome) not in vistos:
                vistos.add((codigo, nome))
                yield f"{commit[:8]}:{nome}", nome, git(raiz, "cat-file", "blob", codigo)


def verificar(raiz):
    raiz = Path(raiz).resolve()
    problemas = [x for n, d in arquivos_atuais(raiz) for x in examinar(n, d)]
    for rotulo, nome, dados in historico(raiz):
        problemas += [f"histórico {rotulo.split(':')[0]}: {x}" for x in examinar(nome, dados)]
    return problemas


if __name__ == "__main__":
    achados = verificar(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[1])
    print("\n".join(achados) if achados else "publicação liberada pela trava: nada encontrado")
    sys.exit(bool(achados))
