"""Mínimos quadrados, inferência e diagnóstico (aulas 13 a 18)."""

from dataclasses import dataclass

import numpy as np
from scipy import stats

from .dados import numeros


@dataclass(frozen=True)
class Ajuste:
    """Resultado de um ajuste. A posição 0 de cada vetor é o intercepto."""

    coeficientes: np.ndarray
    erros_padrao: np.ndarray
    residuos: np.ndarray
    previstos: np.ndarray
    r2: float
    r2_ajustado: float
    erro_regressao: float
    graus: int

    def intervalos(self, confianca=0.95):
        """Intervalo de confiança de cada coeficiente, uma linha por coeficiente."""
        t = stats.t.ppf((1 + confianca) / 2, self.graus)
        return np.column_stack([self.coeficientes - t * self.erros_padrao, self.coeficientes + t * self.erros_padrao])

    def valores_p(self):
        """Valor-p bilateral de cada coeficiente, sob a hipótese de que ele é zero."""
        return 2 * stats.t.sf(np.abs(self.coeficientes / self.erros_padrao), self.graus)


def correlacao(x, y):
    """r de Pearson. Mede só relação linear e não indica causa."""
    x, y = numeros(x, 2), numeros(y, 2)
    if len(x) != len(y):
        raise ValueError("x e y têm tamanhos diferentes. Trate os vazios antes, linha a linha.")
    dx, dy = x - x.mean(), y - y.mean()
    if not dx.any() or not dy.any():
        raise ValueError("Uma das variáveis é constante: r não está definido.")
    return float(dx @ dy / np.sqrt((dx @ dx) * (dy @ dy)))


def ajustar(X, y):
    """Mínimos quadrados com intercepto. X pode ser uma coluna ou uma tabela; não aceita vazios."""
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    X = X[:, None] if X.ndim == 1 else X
    if len(X) != len(y):
        raise ValueError("X e y têm tamanhos diferentes.")
    if not (np.isfinite(X).all() and np.isfinite(y).all()):
        raise ValueError("Há vazios ou infinitos. Decida o tratamento antes de ajustar.")
    n, k = len(y), X.shape[1] + 1
    if n <= k:
        raise ValueError(f"São necessárias mais de {k} observações; há {n}.")
    A = np.column_stack([np.ones(n), X])
    escala = np.sqrt((A**2).sum(axis=0))
    if (escala == 0).any() or np.linalg.matrix_rank(A / escala) < k:
        raise ValueError("Multicolinearidade perfeita: uma explicativa é constante ou combinação exata das outras.")
    b = np.linalg.lstsq(A / escala, y, rcond=None)[0] / escala
    previstos = A @ b
    e = y - previstos
    sqres, sqt = e @ e, ((y - y.mean()) ** 2).sum()
    if sqt == 0:
        raise ValueError("A resposta é constante: não há o que explicar.")
    s2 = sqres / (n - k)
    inversa = np.linalg.inv((A / escala).T @ (A / escala)) / np.outer(escala, escala)
    r2 = 1 - sqres / sqt
    return Ajuste(b, np.sqrt(s2 * np.diag(inversa)), e, previstos, float(r2), float(1 - (1 - r2) * (n - 1) / (n - k)), float(np.sqrt(s2)), n - k)


def vif(X):
    """Fator de inflação da variância de cada explicativa: 1/(1 − R²) contra as demais. Infinito se for combinação exata."""
    X = np.asarray(X, dtype=float)
    if X.ndim != 2 or X.shape[1] < 2:
        raise ValueError("O VIF exige ao menos duas explicativas.")
    saida = []
    for j in range(X.shape[1]):
        A = np.column_stack([np.ones(len(X)), np.delete(X, j, axis=1)])
        d = X[:, j] - X[:, j].mean()
        if not d.any():
            raise ValueError(f"A explicativa {j} é constante.")
        e = X[:, j] - A @ np.linalg.lstsq(A, X[:, j], rcond=None)[0]
        parte = (e @ e) / (d @ d)
        saida.append(float("inf") if parte < 1e-12 else float(1 / parte))
    return saida
