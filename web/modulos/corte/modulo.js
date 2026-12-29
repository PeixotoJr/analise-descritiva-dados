(function () {
  "use strict";
  const A = window.ADD, { el, br, pct, COR } = A, { p, y } = A.DADOS.cancelamento;
  const CORTES = Array.from({ length: 76 }, (_, i) => (5 + i) / 100), MATRIZES = CORTES.map((c) => A.confusao(p, y, c));
  let melhor = 0.5;

  function pessoas(corte) {
    const t = A.tela("fig", 250, `Clientes por probabilidade de cancelar, com o corte em ${br(corte, 2)}. Acima, quem cancelou; abaixo, quem ficou.`), X = A.escala(0, 0.8, 8, t.w - 8), L = 0.02;
    const faixas = [1, 0].map((k) => {
      const f = Array(40).fill(0);
      p.forEach((v, i) => { if (y[i] === k) f[Math.min(39, Math.floor(v / L + 1e-9))]++; });
      return f;
    });
    const alto = Math.max(...faixas.flat()), H = A.escala(0, alto, 0, 90);
    faixas.forEach((f, k) => {
      const chao = k ? 210 : 100;
      f.forEach((q, i) => {
        if (!q) return;
        const passou = (i + 0.5) * L >= corte;
        t.p("rect", { x: X(i * L) + 1, y: chao - H(q), width: X(L) - X(0) - 2, height: H(q), fill: k ? (passou ? COR.vermelho : COR.claro) : passou ? COR.marinho : "#fff", stroke: k ? (passou ? COR.vermelho : COR.anil) : COR.marinho });
      });
      t.p("line", { x1: 8, x2: t.w - 8, y1: chao, y2: chao, stroke: COR.cinza });
      t.texto(t.w - 8, chao - 74, k ? "Ficaram (285)" : "Cancelaram (75)", { "text-anchor": "end", class: "forte" });
    });
    t.p("line", { x1: X(corte), x2: X(corte), y1: 0, y2: 212, stroke: COR.tinta, "stroke-width": 3 });
    A.eixoX(t, X, 212, 0, 0.8, null, 4);
    t.texto(8, 248, "Probabilidade prevista de cancelar", { class: "rotulo" });
  }

  function curva(corte, g, custo) {
    const t = A.tela("curva", 230, `Ganho do programa em cada corte. No corte atual, ${br(g[Math.round(corte * 100) - 5], 0)} reais.`);
    const a = Math.min(0, ...g), b = Math.max(custo, ...g), X = A.escala(0.05, 0.8, 58, t.w - 12), Y = A.escala(a, b, 180, 24);
    A.eixoY(t, Y, 58, t.w - 12, a, b, "Ganho (R$)", 4); A.eixoX(t, X, 184, 0.05, 0.8, "Corte", 4);
    t.p("line", { x1: 58, x2: t.w - 12, y1: Y(0), y2: Y(0), stroke: COR.vermelho, "stroke-width": 2 });
    t.p("polyline", { points: CORTES.map((c, i) => `${X(c)},${Y(g[i])}`).join(" "), fill: "none", stroke: COR.marinho, "stroke-width": 3 });
    t.p("circle", { cx: X(corte), cy: Y(g[Math.round(corte * 100) - 5]), r: 7, fill: "#fff", stroke: COR.marinho, "stroke-width": 4 });
  }

  function desenhar() {
    const corte = A.valor("corte"), custo = A.valor("custo"), valor = A.valor("valor"), red = A.valor("reducao") / 100;
    const m = A.confusao(p, y, corte), r = A.medidas(m), g = MATRIZES.map((k) => A.ganho(k, custo, valor, red)), i = g.indexOf(Math.max(...g));
    melhor = CORTES[i];
    pessoas(corte); curva(corte, g, custo);
    Object.entries({ m_vp: m.vp, m_fn: m.fn, m_fp: m.fp, m_vn: m.vn }).forEach(([id, v]) => A.escrever(id, br(v, 0)));
    Object.entries({ n_ac: r.acuracia, n_pr: r.precisao, n_se: r.sensibilidade, n_es: r.especificidade }).forEach(([id, v]) => A.escrever(id, pct(v)));
    const agora = A.ganho(m, custo, valor, red), n = m.vp + m.fp;
    A.frase("leitura", `Com corte de ${br(corte, 2)}, você envia ${br(n, 0)} cupons e alcança **${m.vp} dos 75** que cancelariam. Resultado: **R$ ${br(agora, 0)}**.`);
    A.escrever("leitura2", g[i] > 0 ? `O melhor resultado é R$ ${br(g[i], 0)}, com corte de ${br(melhor, 2)}. Dizer que ninguém cancela acertaria 79,2% e não reteria ninguém.` : "Com essas hipóteses, nenhum corte dá lucro. Barateie o programa antes de melhorar o modelo.");
    A.tex("eq", `\\text{precisão}=\\frac{${m.vp}}{${m.vp}+${m.fp}}\\\\[8pt] \\text{sensibilidade}=\\frac{${m.vp}}{${m.vp}+${m.fn}}`);
    const teorico = custo / (red * valor);
    A.tex("eq2", `\\text{corte}=\\frac{\\text{custo}}{\\text{redução}\\times\\text{valor}}=\\frac{${custo}}{${A.num(red, 2)}\\cdot ${br(valor, 0)}}=${A.num(teorico, 2)}`);
    A.escrever("teorico", teorico >= 1 ? "O corte passaria de 1: o cupom custa mais do que rende, mesmo com certeza de cancelamento." : `Em teoria, vale enviar o cupom a quem tem probabilidade acima de ${br(teorico, 2)}. Nos 360 clientes, o melhor foi ${br(melhor, 2)}; a diferença vem da amostra pequena e dos erros do modelo.`);
  }

  el("ir").addEventListener("click", () => { el("corte").value = melhor; atualizar(); });
  const atualizar = A.laboratorio(desenhar);
})();
