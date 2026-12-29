(function () {
  "use strict";
  const A = window.ADD, { el, br, COR } = A;
  const BASES = { aula: [12, 15, 15, 17, 18, 19, 20, 22, 24, 25, 90], dois: [12, 15, 15, 17, 18, 19, 20, 22, 24, 88, 95] };
  let x, faixa, passo;

  function carregar() {
    const k = el("base").value;
    el("c_seus").hidden = k !== "seus";
    const novo = k === "seus" ? A.lerNumeros(el("valores").value) : [...BASES[k]];
    if (novo.length < 5 || novo.length > 40) { x = null; throw new Error(`Informe de 5 a 40 valores. Você informou ${novo.length}.`); }
    x = novo;
    const a = Math.min(...x), b = Math.max(...x), f = b - a || Math.abs(a) || 1;
    faixa = k === "seus" ? [a - 0.3 * f, b + 0.5 * f] : [0, 200];
    passo = k === "seus" ? 10 ** Math.floor(Math.log10(f / 20)) : 1;
  }

  function desenhar() {
    if (!x) { carregar(); if (!x) return; }
    const k = A.valor("k"), lim = A.valor("lim"), metodo = A.escolhido("metodo"), n = x.length, casas = passo < 1 ? Math.min(3, -Math.floor(Math.log10(passo))) : 0;
    const [a, b] = A.cercas(x, k, metodo), [q1, md, q3] = A.quartis(x, metodo), m = A.media(x), s = A.desvio(x), constante = s === 0, z = constante ? x.map(() => 0) : A.escoresZ(x);
    const foraC = x.map((v) => v < a || v > b), foraZ = z.map((v) => Math.abs(v) > lim), X = (t) => A.escala(...faixa, 14, t.w - 14);
    const t = A.tela("fig", 330, `${n} valores. As cercas marcam ${foraC.filter(Boolean).length}; o escore z marca ${foraZ.filter(Boolean).length}.`, true), e = X(t);

    t.texto(0, 14, "Arraste um ponto", { class: "forte" });
    const pilha = {};
    x.forEach((v, i) => {
      const c = Math.round(e(v) / 6);
      pilha[c] = (pilha[c] || 0) + 1;
      const ponto = t.p("circle", { cx: e(v), cy: 92 - (pilha[c] - 1) * 14, r: 8, fill: COR.marinho, stroke: "#fff", "stroke-width": 1.5 });
      const por = (novo) => { x[i] = Number((Math.round(A.limitar(novo, ...faixa) / passo) * passo).toPrecision(8)); atualizar(); };
      A.arrastavel(ponto, { nome: `Valor ${i + 1}`, valor: v, texto: br(v, casas), min: faixa[0], max: faixa[1], chave: `v${i}`, mover: (px) => por(e.inversa(px)), tecla: (sx, sy) => por(x[i] + (sx || sy) * passo) });
    });

    // Cada critério tem sua régua: a faixa clara é o intervalo aceito.
    [["Cercas", a, b, foraC, 140], ["Escore z", m - lim * s, m + lim * s, foraZ, 218]].forEach(([nome, i0, i1, fora, y]) => {
      const p0 = A.limitar(e(i0), 0, t.w), p1 = A.limitar(e(i1), 0, t.w), q = fora.filter(Boolean).length;
      t.p("rect", { x: p0, y: y + 8, width: Math.max(1, p1 - p0), height: 34, fill: COR.gelo, stroke: COR.anil });
      t.texto(0, y, `${nome}: aceita de ${br(i0, 1)} a ${br(i1, 1)}. ${q ? `Marca ${q}.` : "Não marca nenhum."}`, { class: "forte" });
      x.forEach((v, i) => t.p("circle", { cx: e(v), cy: y + 25, r: 5.5, fill: fora[i] ? "#fff" : COR.marinho, stroke: fora[i] ? COR.vermelho : "none", "stroke-width": 3 }));
    });
    A.eixoX(t, e, 280, ...faixa, el("base").value === "seus" ? null : "Horas até a entrega");

    const maior = Math.max(...z.map(Math.abs)), teto = (n - 1) / Math.sqrt(n), iMaior = z.map(Math.abs).indexOf(maior);
    A.escrever("n_media", br(m, 1)); A.escrever("n_md", br(md, 1)); A.escrever("n_s", br(s, 1)); A.escrever("n_z", constante ? "–" : br(maior, 2)); A.escrever("n_zmax", br(teto, 2));
    const so = x.filter((_, i) => foraC[i] && !foraZ[i]), lista = (l) => l.map((v) => br(v, casas)).join("; ");
    if (constante) A.frase("leitura", "Todos os valores são iguais: não há o que marcar.");
    else if (so.length) A.frase("leitura", `**Os critérios discordam.** As cercas marcam ${lista(so)}; o escore z deixa passar.`);
    else if (foraC.some(Boolean) || foraZ.some(Boolean)) A.frase("leitura", foraC.every((v, i) => v === foraZ[i]) ? `**Os critérios concordam:** os dois marcam ${lista(x.filter((_, i) => foraC[i]))}.` : `**Os critérios discordam.** Só o escore z marca ${lista(x.filter((_, i) => foraZ[i] && !foraC[i]))}.`);
    else A.frase("leitura", "Nenhum dos critérios marca valores.");
    A.escrever("leitura2", !constante && teto <= lim ? `Com ${n} valores, |z| não passa de ${br(teto, 2)}: com limite ${br(lim, 1)}, o escore z nunca marcaria nada.` : so.length > 1 ? "Extremos em grupo inflam o desvio-padrão e se protegem." : "");
    const q = (v) => A.num(v, 1);
    A.tex("eq", `Q_3+${q(k)}\\,IQR=${q(q3)}+${q(k)}\\cdot${q(q3 - q1)}=${q(b)}\\\\[8pt] z=\\frac{x-\\bar x}{s}` + (constante ? "" : `=\\frac{${q(x[iMaior])}-${m < 0 ? `(${A.num(m, 2)})` : A.num(m, 2)}}{${A.num(s, 2)}}=${A.num(z[iMaior], 2)}`));
  }

  const trocar = () => { try { carregar(); } catch { x = null; } };
  ["base", "valores"].forEach((id) => el(id).addEventListener("input", trocar, true));
  const atualizar = A.laboratorio(desenhar, trocar);
})();
