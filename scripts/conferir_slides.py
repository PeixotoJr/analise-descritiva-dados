"""Lê os registros da compilação e acusa erro, citação ou referência indefinida e conteúdo que passa do slide.
Uso: python scripts/conferir_slides.py build/logs. Termina com código 1 se encontrar algo.
Limite: só vê o que o LaTeX registra. Um desenho largo demais pode não aparecer aqui; olhe o PDF do slide que mudou."""

import re
import sys
from pathlib import Path

# A capa do template passa de 12 a 14 pt em altura, sem efeito visível. Acima disso, algo saiu do slide.
# Na largura, até 20 pt ocupam só a margem direita (conferido nos slides em 29/12/2026); entre 5 e 20, há aviso, sem reprovar.
LIMITE_ALTURA, LIMITE_LARGURA, AVISO_LARGURA = 14.5, 20.0, 5.0


def examinar(texto):
    """Problemas de um registro. O pdflatex quebra as linhas em 79 colunas; por isso elas são coladas antes."""
    t = re.sub(r"(?<=[^\n]{79})\n", "", texto)
    p = [f"erro: {e.strip()}" for e in re.findall(r"^! (.+)$", t, re.M)]
    p += [
        f"{'citação' if tipo == 'Citation' else 'referência'} indefinida: {nome}"
        for tipo, nome in sorted(set(re.findall(r"(Citation|Reference) [`'\"]([^'\"]+)['\"][^\n]*undefined", t)))
    ]
    if "There were undefined" in t and not p:
        p.append("há referências indefinidas")
    for eixo, limite in (("vbox", LIMITE_ALTURA), ("hbox", LIMITE_LARGURA)):
        for v in re.findall(rf"Overfull \\{eixo} \(([\d.]+)pt too", t):
            if float(v) > limite:
                p.append(f"conteúdo {v} pt {'mais alto' if eixo == 'vbox' else 'mais largo'} que o espaço")
    if "Output written on" not in t:
        p.append("nenhum PDF foi gerado")
    return p


def main(pasta):
    logs = sorted(Path(pasta).glob("aula_*.log"))
    falhas = [f.stem for f in sorted(Path(pasta).glob("aula_*.txt")) if not f.with_suffix(".log").exists()]
    problemas = [f"{n}: não compilou; veja {n}.txt" for n in falhas]
    problemas += [f"{f.stem}: {x}" for f in logs for x in examinar(f.read_text(encoding="utf-8", errors="ignore"))]
    if not logs and not falhas:
        problemas.append(f"nenhum registro em {pasta}")
    avisos = [
        f"{f.stem}: {v} pt sobre a margem direita"
        for f in logs
        for v in re.findall(r"Overfull \\hbox \(([\d.]+)pt", f.read_text(encoding="utf-8", errors="ignore"))
        if AVISO_LARGURA < float(v) <= LIMITE_LARGURA
    ]
    if avisos:
        print("avisos:\n  " + "\n  ".join(dict.fromkeys(avisos)))
    print("\n".join(problemas) if problemas else f"{len(logs)} aulas conferidas, sem problemas")
    return int(bool(problemas))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "build/logs"))
