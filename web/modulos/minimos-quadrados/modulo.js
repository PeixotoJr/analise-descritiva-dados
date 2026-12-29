(function () {
  "use strict";
  const A = window.ADD, { el, br, COR } = A;
  const BASES = {
    cinco: { x: [1, 2, 3, 4, 5], y: [4, 5, 8, 9, 9], rx: [0, 6], ry: [0, 13], b0: [0, 10, 0.1, 5], b1: [-1, 3, 0.05, 0.5], nx: "Marketing (R$ 10 mil)", ny: "Receita (R$ 10 mil)", frase: (b) => `Entre as cinco lojas, cada R$ 10 mil a mais de marketing está associado, em média, a R$ ${br(10 * b, 1)} mil a mais de receita.` },
    rede: { x: A.DADOS.marketing, y: A.DADOS.receita, rx: [0, 50], ry: [0, 1000], b0: [0, 800, 1, 600], b1: [-10, 20, 0.05, -2], nx: "Marketing (R$ mil no mês)", ny: "Receita (R$ mil no mês)", frase: (b) => `Entre lojas e meses, cada R$ 1 mil a mais de marketing está associado, em média, a R$ ${br(b, 2)} mil a mais de receita. A reta ignora o porte da loja e a época do ano.` },
  };
  let atual;

  function seus() {
    const x = A.lerNumeros(el("sx").value), y = A.lerNumeros(el("sy").value);
    if (x.length !== y.length) throw new Error(`x tem ${x.length} valores e y tem ${y.length}. Precisam ser iguais.`);
    if (x.length < 3 || x.length > 40) throw new Error("Informe de 3 a 40 pares.");
    const { b0, b1 } = A.minimosQuadrados(x, y), a = Math.min(...x), b = Math.max(...x), f = (b - a) * 0.15;
    const c = Math.min(...y), d = Math.max(...y), g = (d - c || Math.abs(d) || 1) * 0.3, ampl = (d - c || 1) / (b - a), pot = (v) => 10 ** (Math.floor(Math.log10(v)) - 2);
    const p0 = pot(Math.max(Math.abs(b0), d - c, 1e-6) * 3), p1 = pot(Math.max(Math.abs(b1), ampl) * 4), red = (v, p) => Math.round(v / p) * p;
    const m = (A.media(y));
    return { x, y, rx: [a - f, b + f], ry: [c - g, d + g], b0: [red(Math.min(b0, m) - 2 * (d - c || 1), p0), red(Math.max(b0, m) + 2 * (d - c || 1), p0), p0, red(m, p0)], b1: [red(b1 - 3 * ampl, p1), red(b1 + 3 * ampl, p1), p1, 0], nx: "x", ny: "y", frase: (v) => `Cada unidade a mais de x está associada, em média, a ${br(v, 2)} em y.` };
  }

  function preparar() {
    const k = el("base").value;
    el("c_seus").hidden = k !== "seus";
    A.erro("");
    try { atual = k === "seus" ? seus() : BASES[k]; } catch (e) { atual = null; A.erro(e.message); return; }
    ["b0", "b1"].forEach((id) => {
      const [min, max, step, value] = atual[id];
      Object.assign(el(id), { min, max, step: Number(step.toPrecision(3)) });
      el(id).value = value;
    });
  }

  function desenhar() {
    if (!atual) { preparar(); if (!atual) { seus(); return; } }
    el("quadrados").disabled = atual.x.length > 40; // com 288 pontos, os quadrados cobririam tudo
    const { x, y, rx, ry } = atual, b0 = A.valor("b0"), b1 = A.valor("b1"), q = A.minimosQuadrados(x, y), sq = A.somaQuadrados(x, y, b0, b1);
    const t = A.tela("fig", 400, `Dispersão com ${x.length} pontos e a reta y = ${br(b0, 2)} + ${br(b1, 2)}x. Soma dos quadrados: ${br(sq, 2)}.`, true);
    const X = A.escala(...rx, 48, t.w - 14), Y = A.escala(...ry, 350, 26), reta = (v) => b0 + b1 * v;
    A.eixoY(t, Y, 48, t.w - 14, ...ry, atual.ny); A.eixoX(t, X, 350, ...rx, atual.nx);
    if (el("quadrados").checked && x.length <= 40) x.forEach((v, i) => {
      const lado = Math.abs(Y(y[i]) - Y(reta(v)));
      t.p("rect", { x: X(v) + lado > t.w ? X(v) - lado : X(v), y: Math.min(Y(y[i]), Y(reta(v))), width: lado, height: lado, fill: COR.claro, "fill-opacity": 0.4, stroke: COR.anil });
    });
    if (el("melhor").checked) t.p("line", { x1: X(rx[0]), x2: X(rx[1]), y1: Y(q.b0 + q.b1 * rx[0]), y2: Y(q.b0 + q.b1 * rx[1]), stroke: COR.verde, "stroke-width": 3, "stroke-dasharray": "8 5" });
    x.forEach((v, i) => t.p("circle", { cx: X(v), cy: Y(y[i]), r: x.length > 40 ? 3 : 6, fill: COR.marinho, "fill-opacity": x.length > 40 ? 0.45 : 1 }));
    t.p("line", { x1: X(rx[0]), x2: X(rx[1]), y1: Y(reta(rx[0])), y2: Y(reta(rx[1])), stroke: COR.vermelho, "stroke-width": 3 });

    // Alças nas duas pontas. Arrastar uma mantém a outra parada.
    const largura = rx[1] - rx[0], xa = [rx[0] + 0.06 * largura, rx[1] - 0.06 * largura];
    xa.forEach((v, i) => {
      const outro = xa[1 - i], mudar = (novo) => {
        const yo = reta(outro), inc = (novo - yo) / (v - outro);
        el("b1").value = inc;
        el("b0").value = yo - A.valor("b1") * outro;
        atualizar();
      };
      const c = t.p("circle", { cx: X(v), cy: Y(reta(v)), r: 11, fill: "#fff", stroke: COR.vermelho, "stroke-width": 4 });
      A.arrastavel(c, { nome: i ? "Ponta direita da reta" : "Ponta esquerda da reta", valor: reta(v), texto: `altura ${br(reta(v), 1)}`, min: ry[0], max: ry[1], chave: `ponta${i}`, mover: (_, py) => mudar(Y.inversa(A.limitar(py, 0, 380))), tecla: (sx, sy) => mudar(reta(v) + ((sx || sy) * (ry[1] - ry[0])) / 50) });
    });

    const acima = q.sq > 1e-9 ? sq / q.sq - 1 : null;
    A.escrever("n_sq", br(sq, sq < 1000 ? 2 : 0)); A.escrever("n_min", br(q.sq, q.sq < 1000 ? 2 : 0)); A.escrever("n_a", acima === null ? "–" : A.pct(Math.max(0, acima)));
    A.frase("leitura", acima !== null && acima < 0.01 ? "**Você chegou lá.** A menos de 1% do mínimo, sua reta e a de mínimos quadrados são quase a mesma." : `Sua reta erra **${br(sq, sq < 1000 ? 2 : 0)}** ao quadrado. O mínimo possível é ${br(q.sq, q.sq < 1000 ? 2 : 0)}.`);
    A.escrever("leitura2", "Nenhuma reta fica abaixo do mínimo: é assim que o método a escolhe.");
    const s = A.somas(x, y);
    A.tex("eq", `b_1=\\frac{S_{xy}}{S_{xx}}=\\frac{${A.num(s.sxy)}}{${A.num(s.sxx)}}=${A.num(q.b1, 2)}\\\\[6pt] b_0=\\bar y-b_1\\bar x=${A.num(s.my, 2)}-(${A.num(q.b1, 2)})\\cdot${A.num(s.mx, 2)}=${A.num(q.b0, 2)}`);
    A.escrever("inclinacao", `${atual.frase(q.b1)} “Associado” não quer dizer “causado”.`);
  }

  ["base", "sx", "sy"].forEach((id) => el(id).addEventListener("input", preparar, true));
  const atualizar = A.laboratorio(desenhar, preparar);
})();
