(function () {
  "use strict";
  const A = window.ADD, { el, br, COR } = A, ULTIMO = 5, BASES = { b: [50, 30, 70, 40, 60], a: [48, 50, 50, 51, 51] };
  let x, passo = 0;

  function carregar() {
    const k = el("base").value;
    el("c_seus").hidden = k !== "seus";
    x = null;
    if (k !== "seus") { x = [...BASES[k]]; return; }
    const v = A.lerNumeros(el("valores").value);
    if (v.length < 2 || v.length > 12) throw new Error(`Informe de 2 a 12 valores. Você informou ${v.length}.`);
    if (v.some((q) => q < 0)) throw new Error("Use valores positivos.");
    x = v;
  }

  function desenhar() {
    if (!x) carregar();
    const n = x.length, div = A.escolhido("div") === "n" ? n : n - 1, m = A.media(x), d = x.map((v) => v - m), sq = A.soma(d.map((v) => v * v)), vari = sq / div, s = Math.sqrt(vari), ver = (p) => passo >= p;
    const teto = Math.max(100, ...x.map((v) => v * 1.25)), t = A.tela("fig", 330, `Vendas de ${n} semanas em torno da média ${br(m, 1)}. Desvio-padrão ${br(s, 1)}.`, true);
    const Y = A.escala(0, teto, 285, 24), X = (i) => 48 + ((t.w - 62) * (i + 0.5)) / n;
    A.eixoY(t, Y, 48, t.w - 14, 0, teto, "R$ mil");
    if (ver(5)) {
      t.p("rect", { x: 48, y: Y(Math.min(teto, m + s)), width: t.w - 62, height: Y(Math.max(0, m - s)) - Y(Math.min(teto, m + s)), fill: COR.verde, "fill-opacity": 0.14 });
      t.texto(48, 326, "Faixa verde: um desvio-padrão para cada lado", { class: "rotulo" });
    }
    if (ver(1)) t.p("line", { x1: 48, x2: t.w - 14, y1: Y(m), y2: Y(m), stroke: COR.verde, "stroke-width": 3 });
    x.forEach((v, i) => {
      const lado = Math.abs(Y(v) - Y(m));
      if (ver(3)) t.p("rect", { x: X(i) + lado > t.w - 14 ? X(i) - lado : X(i), y: Math.min(Y(v), Y(m)), width: lado, height: lado, fill: COR.claro, "fill-opacity": 0.4, stroke: COR.anil });
      if (ver(2)) {
        t.p("line", { x1: X(i), x2: X(i), y1: Y(m), y2: Y(v), stroke: COR.vermelho, "stroke-width": 3 });
        t.texto(X(i), v >= m ? Y(v) - 15 : Y(v) + 26, (d[i] > 0 ? "+" : "") + br(d[i], 1), { "text-anchor": "middle", class: "forte" });
      }
      t.texto(X(i), 304, n > 7 && t.w < 480 ? String(i + 1) : `sem. ${i + 1}`, { "text-anchor": "middle" });
      const c = t.p("circle", { cx: X(i), cy: Y(v), r: 9, fill: COR.marinho, stroke: "#fff", "stroke-width": 1.5 });
      const por = (novo) => { x[i] = Math.round(A.limitar(novo, 0, teto)); atualizar(); };
      A.arrastavel(c, { nome: `Semana ${i + 1}`, valor: v, texto: `${br(v, 0)} mil reais`, min: 0, max: Math.round(teto), chave: `v${i}`, mover: (_, py) => por(Y.inversa(py)), tecla: (sx, sy) => por(x[i] + (sx || sy)) });
    });

    const nomeDiv = div === n ? "n" : "n − 1";
    A.frase("passo_txt", [
      "**Passo 0. Olhe os pontos.** Cada ponto é uma semana. Você pode arrastá-los.",
      `**Passo 1. Média.** ${br(A.soma(x), 0)} ÷ ${n} = ${br(m, 1)}.`,
      "**Passo 2. Desvios.** A distância de cada semana até a média, com sinal. Somados, dão sempre zero.",
      `**Passo 3. Quadrados.** Eleve cada desvio ao quadrado e some as áreas: ${br(sq, 1)}.`,
      `**Passo 4. Variância.** Divida a soma por ${nomeDiv}: ${br(sq, 1)} ÷ ${div} = ${br(vari, 1)}. A unidade é R$ mil ao quadrado, difícil de ler.`,
      `**Passo 5. Raiz.** √${br(vari, 1)} = ${br(s, 1)}. De volta a R$ mil.`,
    ][passo]);
    el("antes").disabled = passo === 0; el("depois").disabled = passo === ULTIMO; el("tudo").disabled = passo === ULTIMO;
    const cv = m > 0 ? s / m : null;
    [["n_media", 1, br(m, 1)], ["n_sq", 3, br(sq, 1)], ["n_var", 4, br(vari, 1)], ["n_s", 5, br(s, 1)], ["n_cv", 5, A.pct(cv)]].forEach(([id, p, v]) => A.escrever(id, ver(p) ? v : "?"));
    A.tex("eq", ver(5) ? `s=\\sqrt{\\frac{\\sum(x_i-\\bar x)^2}{${div === n ? "n" : "n-1"}}}=\\sqrt{\\frac{${A.num(sq)}}{${div}}}=${A.num(s)}\\\\[8pt] CV=\\frac{s}{\\bar x}=\\frac{${A.num(s)}}{${A.num(m)}}=${cv === null ? "\\text{indefinido}" : `${A.num(100 * cv)}\\%`}` : "s=\\sqrt{\\frac{\\sum(x_i-\\bar x)^2}{n-1}}\\\\[8pt] CV=\\frac{s}{\\bar x}");
    if (!ver(5)) { A.escrever("leitura", "Avance os passos para construir o desvio-padrão."); A.escrever("leitura2", ""); return; }
    A.frase("leitura", s === 0 ? "Todas as semanas são iguais: não há variação." : `A venda semanal costuma ficar a cerca de **R$ ${br(s, 1)} mil** da média${cv === null ? "" : `, ou ${A.pct(cv)} dela`}.`);
    const maior = d.map((v) => v * v), i = maior.indexOf(Math.max(...maior));
    A.escrever("leitura2", s > 0 && maior[i] / sq > 0.5 ? `A semana ${i + 1} sozinha responde por ${A.pct(maior[i] / sq, 0)} da soma dos quadrados. Investigue-a antes de tratar tudo como risco.` : "");
  }

  const trocar = () => { try { carregar(); } catch { x = null; } };
  const ir = (p) => () => { passo = A.limitar(p(), 0, ULTIMO); atualizar(); };
  el("antes").addEventListener("click", ir(() => passo - 1));
  el("depois").addEventListener("click", ir(() => passo + 1));
  el("tudo").addEventListener("click", ir(() => ULTIMO));
  ["base", "valores"].forEach((id) => el(id).addEventListener("input", trocar, true));
  const atualizar = A.laboratorio(desenhar, () => { passo = 0; trocar(); });
})();
