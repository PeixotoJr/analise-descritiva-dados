(function () {
  "use strict";
  const A = window.ADD, { br, COR } = A;

  function desenhar() {
    const v1 = A.valor("v1"), v2 = A.valor("v2");
    if (!(v1 > 0 && v2 > 0)) throw new Error("Use dois números positivos.");
    const inicio = (v1 * A.valor("inicio")) / 100, topo = Math.max(v1, v2) + 0.06 * (Math.max(v1, v2) - inicio);
    if (v2 <= inicio) throw new Error(`O segundo valor ficou abaixo do início do eixo (${br(inicio, 1)}). Diminua o início.`);
    const barras = A.escolhido("tipo") === "barras", cresce = v2 / v1 - 1, razao = (v2 - inicio) / (v1 - inicio), fator = A.distorcao(v1, inicio);
    const t = A.tela("fig", 320, `Dois gráficos dos mesmos valores, ${br(v1, 2)} e ${br(v2, 2)}. À esquerda, eixo a partir de ${br(inicio, 1)}. À direita, eixo a partir de zero.`);
    const meio = t.w / 2;
    [[inicio, "Seu eixo", 0], [0, "Eixo no zero", meio]].forEach(([ini, titulo, x0]) => {
      const e = x0 + 44, d = x0 + meio - 8, Y = A.escala(ini, ini ? topo : Math.max(v1, v2) * 1.06, 280, 40), c = [e + (d - e) * 0.28, e + (d - e) * 0.72], l = (d - e) * 0.3;
      t.texto(x0, 16, titulo, { class: "forte" });
      const marcas = A.marcas(ini, ini ? topo : Math.max(v1, v2) * 1.06, 4);
      marcas.forEach((v) => {
        t.p("line", { x1: e, x2: d, y1: Y(v), y2: Y(v), stroke: COR.linha });
        t.texto(e - 5, Y(v) + 4, br(v, marcas.casas), { "text-anchor": "end" });
      });
      t.p("line", { x1: e, x2: d, y1: 280, y2: 280, stroke: COR.cinza, "stroke-dasharray": ini ? "5 4" : null });
      if (!barras) t.p("line", { x1: c[0], x2: c[1], y1: Y(v1), y2: Y(v2), stroke: COR.marinho, "stroke-width": 3 });
      [v1, v2].forEach((v, i) => {
        if (barras) t.p("rect", { x: c[i] - l / 2, y: Y(v), width: l, height: 280 - Y(v), fill: i ? COR.marinho : COR.cinza });
        else t.p("circle", { cx: c[i], cy: Y(v), r: 6, fill: COR.marinho });
        const abaixo = !barras && !i === v2 > v1; // na linha, o rótulo foge do traço
        t.texto(c[i], Y(v) + (abaixo ? 20 : -9), br(v, 1), { "text-anchor": "middle", class: "forte" });
        t.texto(c[i], 300, meio < 240 ? (i ? "2º" : "1º") : i ? "Segundo" : "Primeiro", { "text-anchor": "middle" });
      });
    });
    A.escrever("n_real", (cresce > 0 ? "+" : "") + A.pct(cresce)); A.escrever("n_vis", barras ? br(razao, 1) : "–"); A.escrever("n_f", barras ? br(fator, 1) : "–"); // só valem para barras
    const dir = cresce >= 0 ? "Alta" : "Queda";
    if (barras) A.frase("leitura", inicio ? `O eixo começa em ${br(inicio, 1)}. ${dir} real de ${A.pct(Math.abs(cresce))}; no desenho, a segunda barra tem **${br(razao, 1)} vezes** a altura da primeira.` : `O eixo começa no zero. ${dir} de **${A.pct(Math.abs(cresce))}**, e o desenho diz o mesmo.`);
    else A.frase("leitura", inicio ? `O eixo começa em ${br(inicio, 1)}. A linha parece **mais inclinada**, mas a variação continua sendo ${A.pct(Math.abs(cresce))}. Avise o corte no gráfico.` : "Com o eixo no zero, a variação pequena quase some. Em linhas, cortar pode ser legítimo, com aviso.");
    A.escrever("leitura2", barras && fator > 1.05 ? `A variação aparece ${br(fator, 1)} vezes maior do que é.` : "");
    A.tex("eq", `F=\\frac{\\text{variação mostrada}}{\\text{variação nos dados}}=\\frac{v_1}{v_1-\\text{início}}\\\\[8pt] F=\\frac{${A.num(v1, 2)}}{${A.num(v1, 2)}-${A.num(inicio, 2)}}=${A.num(fator)}`);
  }

  A.laboratorio(desenhar);
})();
