"""Medidas de centro, posição, dispersão e forma (aulas 9 a 12)."""

import numpy as np

from .dados import numeros


def centro(valores):
    """Média, mediana e modas. Sem repetição, a lista de modas fica vazia."""
    x = numeros(valores)
    unicos, vezes = np.unique(x, return_counts=True)
    modas = unicos[vezes == vezes.max()].tolist() if vezes.max() > 1 else []
    return {"media": float(x.mean()), "mediana": float(np.median(x)), "modas": modas}


def quartis(valores, metodo="metades"):
    """(Q1, mediana, Q3).

    "metades": Q1 e Q3 são as medianas das metades, sem o valor central quando n é ímpar. É o cálculo à mão.
    "interpolacao": o padrão do pandas e do NumPy. Os dois são válidos; diga qual usou.
    """
    x = np.sort(numeros(valores, 2))
    if metodo == "metades":
        m = len(x) // 2
        return float(np.median(x[:m])), float(np.median(x)), float(np.median(x[-m:]))
    if metodo == "interpolacao":
        return tuple(float(q) for q in np.quantile(x, [0.25, 0.5, 0.75]))
    raise ValueError('Método deve ser "metades" ou "interpolacao".')


def cercas(valores, k=1.5, metodo="metades"):
    """Limites de Tukey: Q1 − k·IQR e Q3 + k·IQR."""
    q1, _, q3 = quartis(valores, metodo)
    return q1 - k * (q3 - q1), q3 + k * (q3 - q1)


def atipicos(valores, k=1.5, metodo="metades"):
    """Valores fora das cercas. São candidatos a investigação, não erros."""
    x = numeros(valores, 2)
    a, b = cercas(x, k, metodo)
    return np.sort(x[(x < a) | (x > b)]).tolist()


def dispersao(valores):
    """Amplitude, variância e desvio-padrão amostrais (n − 1) e coeficiente de variação.

    O CV fica como None se a média for zero ou se houver negativos: nesses casos não tem leitura útil.
    """
    x = numeros(valores, 2)
    s = float(x.std(ddof=1))
    cv = s / float(x.mean()) if x.mean() != 0 and x.min() >= 0 else None
    return {"amplitude": float(np.ptp(x)), "variancia": s**2, "desvio_padrao": s, "cv": cv}


def forma(valores):
    """Assimetria e excesso de curtose, com a correção de amostra usada por pandas e Excel. A normal tem zero nas duas."""
    x = numeros(valores, 4)
    if np.ptp(x) == 0:
        raise ValueError("Todos os valores são iguais: a forma não está definida.")
    n, z = len(x), (x - x.mean()) / x.std(ddof=1)
    g1 = n / ((n - 1) * (n - 2)) * (z**3).sum()
    g2 = n * (n + 1) / ((n - 1) * (n - 2) * (n - 3)) * (z**4).sum() - 3 * (n - 1) ** 2 / ((n - 2) * (n - 3))
    return {"assimetria": float(g1), "excesso_curtose": float(g2)}
