(function () {
  "use strict";
  const A = window.ADD, { el, br, pct, COR } = A, C = A.DADOS.logistica, BASE = 255 / 1200;

  function curva(z0, z1, descricao) {
    const t = A.tela("fig", 290, descricao), lim = Math.max(5, Math.ceil(Math.max(Math.abs(z0 ?? 0), Math.abs(z1)) + 0.5)), X = A.escala(-lim, lim, 48, t.w - 14), Y = A.escala(0, 100, 240, 32);
    A.eixoY(t, Y, 48, t.w - 14, 0, 100, "Probabilidade (%)", 4); A.eixoX(t, X, 240, -lim, lim, "Log-chance", 5);
    t.p("polyline", { points: Array.from({ length: 121 }, (_, i) => -lim + (i * lim) / 60).map((z) => `${X(z)},${Y(100 * A.sigmoide(z))}`).join(" "), fill: "none", stroke: COR.marinho, "stroke-width": 3 });
    const pontos = z0 === null ? [[z1, COR.vermelho, ""]] : [[z0, COR.marinho, "antes"], [z1, COR.vermelho, "depois"]];
    pontos.forEach(([z, cor]) => {
      const p = 100 * A.sigmoide(z);
      t.p("polyline", { points: `${X(z)},240 ${X(z)},${Y(p)} 48,${Y(p)}`, fill: "none", stroke: cor, "stroke-width": 1.5, "stroke-dasharray": "5 4" });
    });
    pontos.forEach(([z, cor, nome], i) => {
      const p = A.sigmoide(z), maior = z0 === null ? z < 0 : i ? z1 >= z0 : z0 > z1, x = X(z);
      const dir = maior ? x < t.w - 110 : x < 150; // o menor escreve acima, à esquerda; o maior, abaixo, à direita
      t.p("circle", { cx: X(z), cy: Y(100 * p), r: 7, fill: i || z0 === null ? "#fff" : cor, stroke: cor, "stroke-width": 4 });
      const aperto = !maior && dir; // sem espaço à esquerda, o rótulo sobe até a área vazia
      t.texto(aperto ? 52 : x + (dir ? 13 : -13), Y(100 * p) + (maior ? 16 : aperto ? -42 : -12), `${pct(p)}${nome ? ` ${nome}` : ""}`, { class: "forte", "text-anchor": dir ? "start" : "end" });
    });
  }

  function conversor() {
    const p0 = A.valor("p") / 100, rc = A.valor("rc"), o0 = A.chance(p0), o1 = o0 * rc, p1 = o1 / (1 + o1), z0 = Math.log(o0), z1 = Math.log(o1);
    curva(z0, z1, `Curva logística. A probabilidade vai de ${pct(p0)} a ${pct(p1)}.`);
    Object.entries({ p0: pct(p0), p1: pct(p1), o0: br(o0, 2), o1: br(o1, 2), z0: br(z0, 2), z1: br(z1, 2) }).forEach(([id, v]) => A.escrever(id, v));
    A.frase("leitura", `A chance foi multiplicada por ${br(rc, 1)}. A probabilidade foi de ${pct(p0)} para **${pct(p1)}**, ou ${br(p1 / p0, 2)} vezes a anterior.`);
    A.escrever("leitura2", Math.abs(rc - 1) < 0.05 ? "Razão de chances igual a 1: nada muda." : p0 <= 0.1 ? "Com probabilidade baixa, as duas razões são parecidas. É o único caso em que a confusão custa pouco." : "As duas razões são diferentes. Quem lê uma como se fosse a outra exagera o efeito.");
    A.tex("eq", `\\text{chance}=\\frac{p}{1-p}=\\frac{${A.num(p0, 2)}}{${A.num(1 - p0, 2)}}=${A.num(o0, 2)}\\\\[8pt] ${A.num(o0, 2)}\\times ${A.num(rc)}=${A.num(o1, 2)}\\\\[8pt] p=\\frac{${A.num(o1, 2)}}{1+${A.num(o1, 2)}}=${A.num(p1, 3)}`);
  }

  function perfil() {
    const s = A.valor("satisfacao"), r = A.valor("reclamacoes"), m = A.valor("meses"), app = el("app").checked ? 1 : 0;
    const partes = [["Ponto de partida", C.Intercept], [`Nota ${s}`, C.satisfacao * s], [`Reclamações: ${r}`, C.reclamacoes * r], [`Meses de casa: ${m}`, C.meses_relacionamento * m], [app ? "Prefere o aplicativo" : "Outro canal", C.app * app]];
    const z = A.soma(partes.map(([, v]) => v)), p = A.sigmoide(z), o = Math.exp(z);
    curva(null, z, `Curva logística. Este perfil tem ${pct(p)} de probabilidade de cancelar.`);
    const t = A.tela("partes", partes.length * 30 + 12, partes.map(([n, v]) => `${n}: ${br(v, 2)}`).join("; ")), max = Math.max(1, ...partes.map(([, v]) => Math.abs(v))), x0 = 168, X = A.escala(-max, max, x0, t.w - 44);
    t.p("line", { x1: X(0), x2: X(0), y1: 2, y2: partes.length * 30, stroke: COR.cinza });
    partes.forEach(([nome, v], i) => {
      const y = 6 + i * 30;
      t.texto(0, y + 14, nome);
      t.p("rect", { x: Math.min(X(0), X(v)), y, width: Math.abs(X(v) - X(0)), height: 19, fill: v > 0 ? COR.vermelho : COR.verde });
      t.texto(v > 0 ? X(v) + 5 : X(0) + 5, y + 14, (v > 0 ? "+" : "") + br(v, 2), { class: "forte" });
    });
    A.escrever("n_p", pct(p)); A.escrever("n_o", br(o, 2)); A.escrever("n_z", br(z, 2));
    A.frase("leitura", `Clientes com este perfil têm **${pct(p)}** de probabilidade prevista de cancelar. Na base toda, são ${pct(BASE)}.`);
    A.escrever("leitura2", p < 0.5 ? `Mesmo assim, o mais provável é que este cliente fique.${p > 1.5 * BASE ? " Vale priorizar o contato." : ""}` : "Priorize o contato. A previsão não garante que ele sairá nem que o contato o segure.");
    const n = (v) => (v < 0 ? `-${A.num(-v, 2)}` : `+${A.num(v, 2)}`);
    A.tex("eq", `z=${A.num(C.Intercept, 2)}${partes.slice(1).map(([, v]) => n(v)).join("")}=${A.num(z, 2)}\\\\[8pt] p=\\frac{1}{1+e^{-z}}=${A.num(p, 3)}`);
  }

  function desenhar() {
    const conv = A.escolhido("modo") === "conv";
    ["c_conv", "d_conv"].forEach((id) => { el(id).hidden = !conv; });
    ["c_perfil", "d_perfil"].forEach((id) => { el(id).hidden = conv; });
    (conv ? conversor : perfil)();
  }

  A.laboratorio(desenhar);
})();
