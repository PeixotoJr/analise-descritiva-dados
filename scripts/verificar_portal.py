"""Confere o portal gerado: links, âncoras, arquivos carregados e endereços externos.
Uso: python scripts/verificar_portal.py [PASTA]     padrão: build/portal. Termina com código 1 se encontrar algo."""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

# Endereço novo entra aqui depois de alguém abrir o link e conferir.
EXTERNOS = {"colab.research.google.com", "docs.cloud.google.com", "ai.google.dev", "creativecommons.org"}


class Leitor(HTMLParser):
    """Guarda links, recursos, identificadores e níveis de título de uma página."""

    def __init__(self, texto):
        super().__init__()
        self.links, self.ids, self.titulos, self.recursos = [], [], [], []
        self.feed(texto)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.links.append(a["href"])
        if tag in ("script", "link", "img", "iframe") and (a.get("src") or a.get("href")):
            self.recursos.append(a.get("src") or a["href"])
        if re.fullmatch(r"h[1-6]", tag):
            self.titulos.append(int(tag[1]))


def ler(portal):
    return {f.resolve(): Leitor(f.read_text(encoding="utf-8")) for f in Path(portal).rglob("*.html")}


def verificar(portal):
    """Lista de problemas; vazia se estiver tudo certo."""
    portal = Path(portal).resolve()
    lidas, problemas = ler(portal), []
    if portal / "index.html" not in lidas:
        return [f"{portal}: não há index.html"]
    for f, p in lidas.items():
        onde = f.relative_to(portal).as_posix()
        problemas += [f"{onde}: carrega algo de fora: {r}" for r in p.recursos if re.match(r"(https?:)?//", r)]
        for alvo in p.links + [r for r in p.recursos if not re.match(r"data:|(https?:)?//", r)]:
            if re.match(r"(https?:)?//", alvo):
                if urlsplit(alvo).hostname not in EXTERNOS:
                    problemas.append(f"{onde}: endereço externo não previsto: {alvo}")
                continue
            caminho, _, parte = unquote(alvo).partition("#")
            destino = (f.parent / caminho).resolve() if caminho else f
            if not destino.is_file() or portal not in destino.parents:
                problemas.append(f"{onde}: link quebrado: {alvo}")
            elif parte and parte not in lidas[destino].ids:
                problemas.append(f"{onde}: âncora inexistente: {alvo}")
    return problemas


if __name__ == "__main__":
    pasta = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "build/portal"
    achados = verificar(pasta)
    print("\n".join(achados) if achados else f"portal conferido: {len(ler(pasta))} páginas, nenhum link quebrado")
    sys.exit(bool(achados))
