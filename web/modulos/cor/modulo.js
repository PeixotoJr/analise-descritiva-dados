(function () {
  "use strict";
  const A = window.ADD, { el, br, COR } = A, D = A.DADOS.tres_lojas, LOJAS = ["L01", "L02", "L05"];
  const PALETAS = { rg: ["#D70000", "#00923E", "#B8860B"], curso: ["#132190", "#D70000", "#87B7FE"], al: ["#0B2E6F", "#C65D00", "#8DB4E2"] };
  const QUEM = { deuteranopia: "deuteranopia", protanopia: "protanopia", cinza: "impressão em cinza", tipica: "visão típica" };

  function contraste() {
    const texto = el("texto").value.trim(), fundo = el("fundo").value.trim(), c = A.contraste(texto, fundo), l = [A.luminancia(texto), A.luminancia(fundo)].sort((a, b) => b - a);
    el("texto_c").value = texto; el("fundo_c").value = fundo;
    const t = A.tela("amostra", 190, `Amostra de texto ${texto} sobre fundo ${fundo}. Contraste ${br(c, 2)}.`);
    t.p("rect", { x: 0, y: 0, width: t.w, height: 190, fill: fundo, stroke: COR.linha });
    [["Receita cresceu 3,9%", 60, 30, 650], ["Texto comum: entregas após o prazo", 98, 16, 400], ["Letra miúda: fonte, período e unidade", 126, 12, 400]].forEach(([s, y, px, peso]) => t.p("text", { x: 20, y, style: `font-size:${t.w < 420 ? px * 0.8 : px}px;font-weight:${peso};fill:${texto}` }, s));
    [40, 90, 65, 120].forEach((w, i) => t.p("rect", { x: 20 + i * 62, y: 150, width: 50, height: Math.min(26, w / 4), fill: texto }));
    const passa = (min) => (c >= min ? "✓ passa" : "✕ não passa");
    A.escrever("n_c", br(c, 2)); A.escrever("n_txt", passa(4.5)); A.escrever("n_gra", passa(3));
    A.frase("leitura", c >= 4.5 ? `**Serve para qualquer texto.** O contraste é ${br(c, 2)}.` : c >= 3 ? `**Só para texto grande e gráficos.** O contraste é ${br(c, 2)}, abaixo de 4,5.` : `**Não serve para informar.** O contraste é ${br(c, 2)}, abaixo de 3. Use essa combinação só como enfeite.`);
    A.escrever("leitura2", c >= 4.5 ? "" : "Trocar texto e fundo não resolve: a razão é a mesma. Escureça uma das cores.");
    A.tex("eq", `C=\\frac{L_{\\text{claro}}+0{,}05}{L_{\\text{escuro}}+0{,}05}=\\frac{${A.num(l[0], 3)}+0{,}05}{${A.num(l[1], 3)}+0{,}05}=${A.num(c, 2)}`);
  }

  function visao() {
    const k = el("paleta").value, v = el("visao").value, cores = k === "sua" ? [0, 1, 2].map((i) => el(`k${i}`).value) : PALETAS[k], sim = cores.map((c) => A.simularVisao(c, v)), reforco = el("reforco").checked;
    el("c_sua").style.display = k === "sua" ? "grid" : "none"; el("c_sua").hidden = k !== "sua";
    const t = A.tela("linhas", 270, `Receita de três lojas por trimestre, com a paleta vista em ${QUEM[v]}.`), X = A.escala(0, 7, 48, t.w - (reforco ? 48 : 14)), Y = A.escala(0, 800, 225, 32);
    A.eixoY(t, Y, 48, t.w - 14, 0, 800, "Receita média mensal (R$ mil)", 4);
    D.trimestre.forEach((q, i) => { if (t.w > 480 || i % 2 === 0) t.texto(X(i), 244, q, { "text-anchor": "middle" }); });
    LOJAS.forEach((l, i) => {
      t.p("polyline", { points: D[l].map((y, j) => `${X(j)},${Y(y)}`).join(" "), fill: "none", stroke: sim[i], "stroke-width": 4, "stroke-dasharray": reforco ? [null, "12 6", "3 5"][i] : null });
      if (reforco) t.texto(X(7) + 8, Y(D[l][7]) + [5, 13, -3][i], l, { class: "forte" });
    });
    if (!reforco) LOJAS.forEach((l, i) => { t.p("line", { x1: 60 + i * 72, x2: 84 + i * 72, y1: 262, y2: 262, stroke: sim[i], "stroke-width": 4 }); t.texto(90 + i * 72, 267, l); });
    const p = A.tela("pares", 78, cores.map((c, i) => `${LOJAS[i]}: ${c} vira ${sim[i]}`).join("; ")), w = (p.w - 90) / 3;
    [["Original", cores], ["Simulada", sim]].forEach(([nome, lista], j) => {
      p.texto(0, 22 + j * 38, nome);
      lista.forEach((c, i) => p.p("rect", { x: 82 + i * w, y: 4 + j * 38, width: w - 6, height: 28, fill: c, stroke: COR.cinza }));
    });
    const pares = [[0, 1], [0, 2], [1, 2]], menor = (l) => pares.map(([a, b]) => [A.distanciaCor(l[a], l[b]), a, b]).sort((a, b) => a[0] - b[0])[0], a = menor(cores), b = menor(sim);
    A.escrever("n_tip", br(a[0], 0)); A.escrever("n_sim", br(b[0], 0));
    A.frase("leitura", v === "tipica" ? `As duas cores mais parecidas são as de ${LOJAS[a[1]]} e ${LOJAS[a[2]]}, a ${br(a[0], 0)} de distância.` : `Em ${QUEM[v]}, a menor distância entre as cores vai de ${br(a[0], 0)} para **${br(b[0], 0)}**, entre ${LOJAS[b[1]]} e ${LOJAS[b[2]]}.`);
    A.escrever("leitura2", reforco ? "Com traço e rótulo, a leitura não depende mais da cor." : b[0] < 0.5 * a[0] ? "A separação caiu a menos da metade. Troque a paleta ou acrescente traço e rótulo." : "Mesmo quando as cores resistem, acrescente uma segunda pista.");
    A.tex("eq", "\\Delta E=\\sqrt{(L_1-L_2)^2+(a_1-a_2)^2+(b_1-b_2)^2}");
  }

  function desenhar() {
    const c = A.escolhido("modo") === "contraste";
    ["c_con", "d_con"].forEach((id) => { el(id).hidden = !c; });
    ["c_vis", "d_vis"].forEach((id) => { el(id).hidden = c; });
    (c ? contraste : visao)();
  }

  ["texto", "fundo"].forEach((id) => el(`${id}_c`).addEventListener("input", () => { el(id).value = el(`${id}_c`).value.toUpperCase(); }));
  el("trocar").addEventListener("click", () => { const v = el("texto").value; el("texto").value = el("fundo").value; el("fundo").value = v; atualizar(); });
  const atualizar = A.laboratorio(desenhar);
})();
