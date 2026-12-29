"""Regressão logística, matriz de confusão e corte por custo (aulas 19 e 20)."""

import numpy as np


def _binario(v, nome):
    v = np.asarray(v)
    if not np.isin(v, [0, 1]).all():
        raise ValueError(f"{nome} deve conter só 0 e 1, sem vazios.")
    return v.astype(int)


def logistica(X, y, passos=50):
    """Coeficientes da logística, com intercepto na posição 0, por Newton-Raphson."""
    X, y = np.asarray(X, dtype=float), _binario(y, "y")
    X = X[:, None] if X.ndim == 1 else X
    if len(X) != len(y) or not np.isfinite(X).all():
        raise ValueError("X e y precisam ter o mesmo tamanho e não podem ter vazios.")
    if y.min() == y.max():
        raise ValueError("A resposta tem uma só classe: não há o que separar.")
    media, desvio = X.mean(axis=0), X.std(axis=0)
    if (desvio == 0).any():
        raise ValueError("Uma explicativa é constante.")
    A = np.column_stack([np.ones(len(y)), (X - media) / desvio])
    if np.linalg.matrix_rank(A) < A.shape[1]:
        raise ValueError("Multicolinearidade perfeita entre as explicativas.")
    b = np.zeros(A.shape[1])
    for _ in range(passos):
        p = 1 / (1 + np.exp(-np.clip(A @ b, -35, 35)))
        peso = p * (1 - p)
        if peso.max() < 1e-6 or np.abs(b).max() > 25:
            break
        passo = np.linalg.solve(A.T @ (A * peso[:, None]), A.T @ (y - p))
        b += passo
        if np.abs(passo).max() < 1e-10:
            c = b[1:] / desvio
            return np.concatenate([[b[0] - c @ media], c])
    raise ValueError("Não convergiu. Causa provável: as classes estão perfeitamente separadas.")


def matriz(real, previsto):
    """Contagens VP, FP, FN e VN. A classe 1 é o evento de interesse."""
    r, p = _binario(real, "real"), _binario(previsto, "previsto")
    if len(r) != len(p) or not len(r):
        raise ValueError("Informe duas listas do mesmo tamanho, não vazias.")
    return {
        "VP": int(((r == 1) & (p == 1)).sum()),
        "FP": int(((r == 0) & (p == 1)).sum()),
        "FN": int(((r == 1) & (p == 0)).sum()),
        "VN": int(((r == 0) & (p == 0)).sum()),
    }


def metricas(real, previsto):
    """Acurácia, precisão, sensibilidade e especificidade. Fica None quando o denominador é zero."""
    m = matriz(real, previsto)

    def divide(a, b):
        return a / b if b else None

    return {
        "acuracia": (m["VP"] + m["VN"]) / sum(m.values()),
        "precisao": divide(m["VP"], m["VP"] + m["FP"]),
        "sensibilidade": divide(m["VP"], m["VP"] + m["FN"]),
        "especificidade": divide(m["VN"], m["VN"] + m["FP"]),
    }


def melhor_corte(real, probabilidade, custo_fp, custo_fn, cortes=None):
    """(corte, custo) de menor custo total dos erros. Em empate, fica o menor corte."""
    p = np.asarray(probabilidade, dtype=float)
    if not ((p >= 0) & (p <= 1)).all():
        raise ValueError("As probabilidades devem estar entre 0 e 1.")
    opcoes = []
    for c in np.round(np.arange(0.01, 1, 0.01), 2) if cortes is None else cortes:
        m = matriz(real, (p >= c).astype(int))
        opcoes.append((m["FP"] * custo_fp + m["FN"] * custo_fn, float(c)))
    custo, corte = min(opcoes)
    return corte, custo
