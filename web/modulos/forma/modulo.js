(function () {
  "use strict";
  const A = window.ADD, { el, br, COR } = A, V = A.VALORES, LARGURA = { idade: 2, renda: 500, pedido: 250, receita: 50 };
  const g = A.sorteador(12), Z = Array.from({ length: 3000 }, g.normal); // os mesmos sorteios sempre: só a forma muda

  /* Transformação seno hiperbólico-arco seno: e inclina a distribuição; p engorda (p > 0) ou emagrece as caudas. */
  function montar(n, e, p) {
    const k = 2 ** (0.8 * p), y = Z.slice(0, n).map((z) => Math.sinh(k * (Math.asinh(z) + 0.9 * e))), m = A.media(y), s = A.desvio(y);
    return y.map((v) => 50 + (10 * (v - m)) / s);
  }

  function desenhar() {
    const k = el("base").value, monte = k === "monte";
    el("c_forma").hidden = !monte; el("casos").disabled = !monte;
    const x = monte ? montar(A.daLista("casos"), A.valor("assim"), A.valor("cauda")) : V[k], n = x.length;
    const m = A.media(x), s = A.desvio(x), md = A.mediana(x), { assimetria: a, curtose: c } = A.forma(x), fora = x.filter((v) => Math.abs(v - m) > 3 * s).length, casas = k === "renda" || k === "pedido" ? 0 : 1;
    // A tela para em 6 desvios; quem fica além é contado no aviso.
    const lo = Math.max(Math.min(...x), m - 6 * s), hi = Math.min(Math.max(...x), m + 6 * s), L = monte ? (n < 100 ? 5 : n < 1000 ? 2.5 : 2) : LARGURA[k], cl = A.classes(x, L, 0).filter((q) => q.ate > lo && q.de < hi);
    const x0 = monte ? Math.min(10, cl[0].de) : cl[0].de, x1 = monte ? Math.max(90, cl[cl.length - 1].ate) : cl[cl.length - 1].ate, max = Math.max(...cl.map((q) => q.f));
    const t = A.tela("fig", 310, `Histograma de ${n} casos. Assimetria ${br(a, 2)}, excesso de curtose ${br(c, 2)}.`), X = A.escala(x0, x1, 48, t.w - 14), Y = A.escala(0, max, 265, 44);
    A.eixoY(t, Y, 48, t.w - 14, 0, max, "Número de casos");
    A.histograma(t, cl, X, Y, (q) => (Math.abs((q.de + q.ate) / 2 - m) > 3 * s ? COR.claro : COR.marinho));
    A.eixoX(t, X, 265, x0, x1);
    t.p("line", { x1: X(m), x2: X(m), y1: 30, y2: 265, stroke: COR.vermelho, "stroke-width": 3, "stroke-dasharray": "7 4" });
    t.p("line", { x1: X(md), x2: X(md), y1: 30, y2: 265, stroke: COR.verde, "stroke-width": 3 });

    A.escrever("n_media", br(m, casas)); A.escrever("n_s", br(s, casas)); A.escrever("n_md", br(md, casas)); A.escrever("n_as", br(a, 2)); A.escrever("n_cu", br(c, 2)); A.escrever("n_fora", A.pct(fora / n));
    const lado = Math.abs(a) < 0.3 ? "Os dois lados são parecidos." : a > 0 ? "A cauda vai para a **direita**: poucos valores muito altos." : "A cauda vai para a **esquerda**: poucos valores muito baixos.";
    const peso = Math.abs(c) < 0.5 ? "O peso das caudas é parecido com o da normal." : c > 0 ? "Há **mais** extremos do que na normal." : "Há **menos** extremos do que na normal.";
    A.frase("leitura", `${lado} ${peso}`);
    const alem = x.filter((v) => Math.abs(v - m) > 6 * s).length;
    A.escrever("leitura2", `${n < 300 ? `Com ${n} casos, estas medidas oscilam muito: não conclua pela forma. ` : ""}Na normal, 0,3% dos casos ficam a mais de 3 desvios da média; aqui, ${A.pct(fora / n)}.${alem ? ` Fora do desenho, a mais de 6 desvios: ${br(alem, 0)}.` : ""}`);
    A.tex("eq", "\\text{assimetria}=\\frac{m_3}{m_2^{3/2}}\\qquad \\text{excesso}=\\frac{m_4}{m_2^2}-3\\\\[8pt] m_k=\\frac1n\\sum(x_i-\\bar x)^k");
  }

  A.laboratorio(desenhar);
})();
