(function () {
  "use strict";
  const A = window.ADD, { el, br, COR } = A;
  const BASES = { cinco: [[2, 3, 3, 4, 5], [0, 30]], seis: [[2, 3, 3, 4, 5, 100], [0, 110]] };
  let x, faixa, passo;

  function carregar() {
    const k = el("base").value;
    el("c_seus").hidden = k !== "seus";
    x = null;
    if (k !== "seus") { x = [...BASES[k][0]]; faixa = BASES[k][1]; passo = 0.5; return; }
    const v = A.lerNumeros(el("valores").value);
    if (v.length < 3 || v.length > 30) throw new Error(`Informe de 3 a 30 valores. Você informou ${v.length}.`);
    const a = Math.min(...v), b = Math.max(...v), f = b - a || Math.abs(a) || 1;
    faixa = [a - 0.3 * f, b + f];
    passo = 10 ** Math.floor(Math.log10(f / 10));
    x = v;
  }

  function desenhar() {
    if (!x) carregar();
    const n = x.length, m = A.media(x), md = A.mediana(x), mo = A.modas(x), casas = passo < 1 ? Math.min(3, Math.ceil(-Math.log10(passo))) : 0, f = (v) => br(v, casas).replace(/,0+$/, "");
    const t = A.tela("fig", 270, `${n} valores. Média ${br(m, 1)}, mediana ${br(md, 1)}.`, true), X = A.escala(...faixa, 14, t.w - 14), Y0 = 130;
    t.texto(0, 14, "Arraste um ponto", { class: "forte" });
    A.eixoX(t, X, Y0, ...faixa);
    // Média: apoio da gangorra, abaixo do eixo. Mediana: traço, acima.
    t.p("line", { x1: X(md), x2: X(md), y1: 40, y2: Y0, stroke: COR.verde, "stroke-width": 3 });
    const lado = X(md) > t.w - 110 ? "end" : "start";
    t.texto(X(md) + (lado === "end" ? -6 : 6), 42, `Mediana ${br(md, 1)}`, { class: "forte", "text-anchor": lado });
    t.p("path", { d: `M${X(m)} ${Y0 + 26} l-11 18 h22 z`, fill: COR.vermelho });
    const lm = X(m) > t.w - 100 ? "end" : "start";
    t.texto(X(m) + (lm === "end" ? -16 : 16), Y0 + 42, `Média ${br(m, 1)}`, { class: "forte", "text-anchor": lm });

    const pilha = {};
    x.forEach((v, i) => {
      const c = Math.round(X(v) / 8);
      pilha[c] = (pilha[c] || 0) + 1;
      const p = t.p("circle", { cx: X(v), cy: Y0 - 11 - (pilha[c] - 1) * 17, r: 9, fill: COR.marinho, stroke: "#fff", "stroke-width": 1.5 });
      const por = (novo) => { x[i] = Number((Math.round(A.limitar(novo, ...faixa) / passo) * passo).toPrecision(8)); atualizar(); };
      A.arrastavel(p, { nome: `Cliente ${i + 1}`, valor: v, texto: f(v), min: faixa[0], max: faixa[1], chave: `v${i}`, mover: (px) => por(X.inversa(px)), tecla: (sx, sy) => por(x[i] + (sx || sy) * passo) });
    });

    // As distâncias dos dois lados têm sempre a mesma soma.
    const esq = A.soma(x.filter((v) => v < m).map((v) => m - v)), dir = A.soma(x.filter((v) => v > m).map((v) => v - m)), B = A.escala(0, Math.max(esq, dir, 1e-9), 0, t.w * 0.55);
    t.texto(0, 200, "Distâncias até a média, somadas", { class: "rotulo" });
    [["Abaixo", esq, 208], ["Acima", dir, 232]].forEach(([nome, v, y]) => {
      t.p("rect", { x: 58, y, width: B(v), height: 16, fill: nome === "Abaixo" ? COR.claro : COR.anil });
      t.texto(0, y + 13, nome);
      t.texto(64 + B(v), y + 13, br(v, 1), { class: "forte" });
    });

    A.escrever("n_media", br(m, 1)); A.escrever("n_md", br(md, 1)); A.escrever("n_total", br(A.soma(x), 1));
    A.escrever("n_moda", mo.length ? mo.map(f).join("; ") : "não há");
    const abaixo = x.filter((v) => v < m).length;
    A.frase("leitura", `**${abaixo} de ${n}** estão abaixo da média. ${Math.abs(m - md) <= 0.1 * Math.abs(md) ? "Média e mediana contam quase a mesma história." : `A média é ${m > md ? "maior" : "menor"} que a mediana: há valores puxando para ${m > md ? "cima" : "baixo"}.`}`);
    A.escrever("leitura2", `Total estimado pela média: ${n} × ${br(m, 1)} = ${br(n * m, 1)}, certo. Pela mediana: ${br(n * md, 1)}${Math.abs(n * (m - md)) < 0.05 ? "." : ", errado."}`);
    A.tex("eq", `\\bar x=\\frac{\\sum x_i}{n}=\\frac{${A.num(A.soma(x))}}{${n}}=${A.num(m)}\\\\[8pt] \\text{mediana: ${n % 2 ? `o ${(n + 1) / 2}º valor, em ordem}` : `média do ${n / 2}º e do ${n / 2 + 1}º valores}`}=${A.num(md)}`);
    el("mais").disabled = n >= 30; el("menos").disabled = n <= 3;
  }

  const trocar = () => { try { carregar(); } catch { x = null; } };
  ["base", "valores"].forEach((id) => el(id).addEventListener("input", trocar, true));
  el("mais").addEventListener("click", () => { if (x) { x.push(Number((Math.round(A.mediana(x) / passo) * passo).toPrecision(8))); atualizar(); } });
  el("menos").addEventListener("click", () => { if (x) { x.splice(x.indexOf(Math.max(...x)), 1); atualizar(); } });
  const atualizar = A.laboratorio(desenhar, trocar);
})();
