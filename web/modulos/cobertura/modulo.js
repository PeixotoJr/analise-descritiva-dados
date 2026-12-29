(function () {
  "use strict";
  const A = window.ADD, { el, br, COR } = A, B0 = 320, B1 = 4;
  let estudos, ultimo, g;

  function estudar() {
    const n = A.daLista("n"), ruido = A.valor("ruido"), conf = A.daLista("conf") / 100;
    const x = Array.from({ length: n }, () => 8 + 37 * g.uniforme()), y = x.map((v) => B0 + B1 * v + ruido * g.normal());
    ultimo = { x, y, ...A.inferencia(x, y, conf) };
    estudos.push({ b: ultimo.b1, de: ultimo.de, ate: ultimo.ate, ok: ultimo.de <= B1 && B1 <= ultimo.ate, zero: ultimo.de > 0 || ultimo.ate < 0 });
  }
  const varios = (k) => { for (let i = 0; i < k; i++) estudar(); };
  function recomecar() { g = A.sorteador(29); estudos = []; varios(100); }

  function desenhar() {
    const N = estudos.length, ok = estudos.filter((e) => e.ok).length, det = estudos.filter((e) => e.zero).length, conf = A.daLista("conf"), larg = A.media(estudos.map((e) => e.ate - e.de));
    const v = estudos.slice(-40), fim = 20 + v.length * 8, t = A.tela("fig", fim + 48, `Intervalos dos últimos ${v.length} estudos. ${v.filter((e) => e.ok).length} contêm o valor verdadeiro, 4.`);
    const meia = A.limitar(larg * 1.1, 4, 60), lo = B1 - meia, hi = B1 + meia, X = A.escala(lo, hi, 12, t.w - 12);
    t.p("line", { x1: X(B1), x2: X(B1), y1: 14, y2: fim, stroke: COR.verde, "stroke-width": 3 });
    t.texto(X(B1) + 6, 10, "Verdadeiro: 4", { class: "forte" });
    if (lo < 0) t.p("line", { x1: X(0), x2: X(0), y1: 14, y2: fim, stroke: COR.cinza, "stroke-dasharray": "4 4" });
    v.forEach((e, i) => {
      const y = 22 + i * 8, cor = e.ok ? COR.marinho : COR.vermelho, a = A.limitar(X(e.de), 2, t.w - 2), b = A.limitar(X(e.ate), 2, t.w - 2);
      t.p("line", { x1: a, x2: b, y1: y, y2: y, stroke: cor, "stroke-width": e.ok ? 2 : 3.5 });
      const c = A.limitar(X(e.b), 5, t.w - 5);
      if (e.ok) t.p("circle", { cx: c, cy: y, r: 2.5, fill: cor });
      else t.p("path", { d: `M${c - 4} ${y - 4} l8 8 M${c + 4} ${y - 4} l-8 8`, stroke: cor, "stroke-width": 2.5 });
    });
    A.eixoX(t, X, fim + 4, lo, hi, "Receita a mais por R$ 1 mil de marketing (R$ mil)", t.w > 480 ? 7 : 4);

    const q = A.tela("ultimo", 215, `Dispersão do último estudo, com ${ultimo.x.length} lojas. Inclinação ${br(ultimo.b1, 2)}, intervalo de ${br(ultimo.de, 2)} a ${br(ultimo.ate, 2)}.`), Xq = A.escala(5, 48, 48, q.w - 12), Yq = A.escala(0, 1000, 165, 32);
    A.eixoY(q, Yq, 48, q.w - 12, 0, 1000, "Receita (R$ mil)", 4); A.eixoX(q, Xq, 165, 5, 48, "Marketing (R$ mil)", 5);
    ultimo.x.forEach((a, i) => q.p("circle", { cx: Xq(a), cy: Yq(A.limitar(ultimo.y[i], 0, 1000)), r: 3.5, fill: COR.marinho, "fill-opacity": 0.7 }));
    const reta = (b0, b1, cor, traco) => q.p("line", { x1: Xq(8), x2: Xq(45), y1: Yq(b0 + b1 * 8), y2: Yq(b0 + b1 * 45), stroke: cor, "stroke-width": 3, "stroke-dasharray": traco });
    reta(B0, B1, COR.verde, "7 5"); reta(ultimo.b0, ultimo.b1, COR.vermelho);

    A.escrever("n_est", br(N, 0)); A.escrever("n_ac", A.pct(ok / N)); A.escrever("n_larg", br(larg, 1)); A.escrever("n_det", A.pct(det / N, 0));
    A.frase("leitura", `Em ${br(N, 0)} estudos, **${br(ok, 0)}** intervalos contêm o valor verdadeiro: **${A.pct(ok / N)}**. O prometido era ${conf}%.`);
    A.escrever("leitura2", det / N < 0.5 ? `Só ${A.pct(det / N, 0)} dos estudos descartam o zero. Os outros diriam “não significante”, embora a relação exista.` : N < 300 ? "Repita mais vezes: a proporção se aproxima do prometido." : "O método cumpre o que promete, em muitos estudos. Nenhum deles sabe se está entre os que erraram.");
    const n = ultimo.x.length;
    A.tex("eq", `b_1\\pm t^{*}\\,\\frac{s_e}{\\sqrt{S_{xx}}}=${A.num(ultimo.b1, 2)}\\pm${A.num(A.tCritico(conf / 100, n - 2), 2)}\\cdot${A.num(ultimo.ep, 2)}\\\\[8pt] \\text{último estudo: }[\\,${A.num(ultimo.de, 2)};\\;${A.num(ultimo.ate, 2)}\\,]`);
  }

  el("um").addEventListener("click", () => { varios(1); atualizar(); });
  el("cem").addEventListener("click", () => { varios(100); atualizar(); });
  el("controles").addEventListener("input", recomecar, true);
  const atualizar = A.laboratorio(desenhar, recomecar);
})();
