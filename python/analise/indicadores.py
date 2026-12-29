"""Taxas, metas, incerteza e auditoria de textos (aulas 30 a 35)."""

import re

import numpy as np
import pandas as pd

MINIMO = 30  # convenção do curso: abaixo disso, mostra-se a contagem, e não a taxa
CAUSAIS = ("devido", "causa", "causou", "por culpa", "se deve", "elevou", "provocou", "graças", "gerou", "levou a")


def wilson(casos, base, z=1.959964):
    """Intervalo de 95% para uma proporção (Wilson), entre 0 e 1. Funciona com poucos casos."""
    if base <= 0 or not 0 <= casos <= base:
        raise ValueError("É preciso ter base positiva e casos entre 0 e a base.")
    p, d = casos / base, 1 + z * z / base
    c = (p + z * z / (2 * base)) / d
    h = z * np.sqrt(p * (1 - p) / base + z * z / (4 * base**2)) / d
    return max(0.0, float(c - h)), min(1.0, float(c + h))


def taxa(tabela, evento, grupo=None):
    """Casos, base e taxa, por grupo ou no total. A taxa é soma sobre soma, com aviso de grupo pequeno."""
    e = tabela[evento]
    if not e.dropna().isin([0, 1]).all():
        raise ValueError(f"{evento} deve conter só 0 e 1.")
    d = tabela.dropna(subset=[evento])
    g = d.groupby(grupo)[evento].agg(["sum", "size"]) if grupo else pd.DataFrame({"sum": [d[evento].sum()], "size": [len(d)]}, index=["total"])
    r = pd.DataFrame({"casos": g["sum"].astype(int), "base": g["size"].astype(int)})
    r["taxa"] = r["casos"] / r["base"].where(r["base"] > 0)
    r["aviso"] = np.where(r["base"] < MINIMO, "grupo pequeno", "")
    return r


def situacao(valor, meta, menor_melhor=False, tolerancia=0.05):
    """Devolve "na meta", "perto" (até a tolerância) ou "longe", pela distância relativa."""
    if meta == 0:
        raise ValueError("Com meta zero não há distância relativa.")
    d = (valor - meta) / abs(meta)
    d = d if menor_melhor else -d
    return "na meta" if d <= 0 else "perto" if d <= tolerancia else "longe"


def numeros_do_texto(texto):
    """Números escritos no padrão brasileiro: "2.630.385,50" vira 2630385.5."""
    return [float(a.rstrip(".").replace(".", "").replace(",", ".")) for a in re.findall(r"\d[\d.]*(?:,\d+)?", texto)]


def auditar_texto(texto, verdade, tolerancia=0.06):
    """Compara os números do texto com `verdade` ({descrição: valor}) e aponta palavras de causa.

    Número com origem não é frase certa: a leitura continua sendo sua.
    """
    origem = {v: [k for k, r in verdade.items() if abs(r - v) <= tolerancia] for v in numeros_do_texto(texto)}
    return {"sem_origem": [v for v, k in origem.items() if not k], "origem": origem, "causais": [c for c in CAUSAIS if re.search(rf"\b{c}\b", texto.lower())]}
