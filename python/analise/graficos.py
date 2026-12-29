"""Estilo, contraste e integridade de gráficos (aulas 21 a 28)."""

import re

import numpy as np

CORES = {"marinho": "#132190", "azul_claro": "#87B7FE", "vermelho": "#D70000", "verde": "#00923E", "cinza": "#BBBBBB"}
# Simulação de daltonismo em RGB linear: Machado, Oliveira e Fernandes (2009). É aproximação.
DALTONISMO = {
    "deuteranopia": np.array([[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]]),
    "protanopia": np.array([[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]]),
}


def _linear(cor):
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(cor)):
        raise ValueError(f"Use o formato #RRGGBB; veio {cor!r}.")
    c = np.array([int(cor[i : i + 2], 16) for i in (1, 3, 5)]) / 255
    return np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def luminancia(cor):
    """Luminância relativa da WCAG, de 0 (preto) a 1 (branco)."""
    return float(_linear(cor) @ [0.2126, 0.7152, 0.0722])


def contraste(a, b):
    """Razão de contraste, de 1 a 21. Mínimos AA: 4,5 para texto normal; 3 para texto grande e elementos gráficos."""
    claro, escuro = sorted([luminancia(a), luminancia(b)], reverse=True)
    return (claro + 0.05) / (escuro + 0.05)


def simular_daltonismo(cor, tipo="deuteranopia"):
    """Cor aproximada vista por quem tem a condição."""
    v = np.clip(DALTONISMO[tipo] @ _linear(cor), 0, 1)
    s = np.where(v <= 0.0031308, 12.92 * v, 1.055 * v ** (1 / 2.4) - 0.055)
    return "#" + "".join(f"{round(float(x) * 255):02X}" for x in s)


def distorcao_eixo(v1, v2, inicio):
    """Quantas vezes a variação desenhada em barras é maior que a real. Com o eixo no zero, vale 1."""
    if v1 == v2 or v1 == 0:
        raise ValueError("É preciso haver variação e um primeiro valor diferente de zero.")
    if inicio >= min(v1, v2):
        raise ValueError("O eixo precisa começar abaixo dos dois valores.")
    return ((v2 - v1) / (v1 - inicio)) / ((v2 - v1) / v1)


def estilo(figura, titulo, subtitulo, fonte):
    """Aplica o padrão do curso a uma figura do Plotly: título que afirma, unidade e período, fonte."""
    for nome, texto in {"titulo": titulo, "subtitulo": subtitulo, "fonte": fonte}.items():
        if not str(texto).strip():
            raise ValueError(f"Falta {nome}.")
    figura.update_layout(template="plotly_white", title=f"<b>{titulo}</b><br><sup>{subtitulo}</sup>", margin={"t": 80, "b": 70})
    figura.add_annotation(text=f"Fonte: {fonte}", xref="paper", yref="paper", x=0, y=-0.22, showarrow=False, font={"size": 11, "color": "#666666"})
    return figura
