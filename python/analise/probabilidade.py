"""Condicionais, Bayes e valor esperado (aulas 3 e 4)."""

import numpy as np


def _prob(**valores):
    for nome, v in valores.items():
        if not 0 <= v <= 1:
            raise ValueError(f"{nome} deve estar entre 0 e 1; veio {v}.")


def condicional(evento, dado):
    """P(evento | dado) a partir de duas colunas de verdadeiro ou falso. Devolve (probabilidade, casos, base)."""
    e, d = np.asarray(evento, dtype=bool), np.asarray(dado, dtype=bool)
    if e.shape != d.shape:
        raise ValueError("As colunas têm tamanhos diferentes.")
    base = int(d.sum())
    if base == 0:
        raise ValueError("Nenhum caso atende à condição: a probabilidade não está definida.")
    casos = int((e & d).sum())
    return casos / base, casos, base


def bayes(prevalencia, sensibilidade, falso_positivo):
    """P(condição | teste positivo)."""
    _prob(prevalencia=prevalencia, sensibilidade=sensibilidade, falso_positivo=falso_positivo)
    positivos = prevalencia * sensibilidade + (1 - prevalencia) * falso_positivo
    if positivos == 0:
        raise ValueError("O teste nunca dá positivo: a probabilidade não está definida.")
    return prevalencia * sensibilidade / positivos


def valor_esperado(valores, probabilidades):
    """Soma de valor × probabilidade. As probabilidades precisam somar 1."""
    v, p = np.asarray(valores, dtype=float), np.asarray(probabilidades, dtype=float)
    if v.shape != p.shape or (p < 0).any() or not np.isclose(p.sum(), 1):
        raise ValueError("Informe uma probabilidade por valor, sem negativos, com soma 1.")
    return float(v @ p)
