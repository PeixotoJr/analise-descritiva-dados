(function () {
  "use strict";
  const A = window.ADD, { br, pct, COR } = A;

  function desenhar() {
    const b = A.valor("base") / 100, s = A.valor("sens") / 100, f = A.valor("falso") / 100, p = A.bayes(b, s, f);
    const fraudes = Math.round(1000 * b), vp = Math.round(fraudes * s), fp = Math.round((1000 - fraudes) * f), fn = fraudes - vp, vn = 1000 - fraudes - fp;
    Object.entries({ l_vp: vp, l_fp: fp, l_fn: fn, l_vn: vn }).forEach(([id, v]) => A.escrever(id, br(v, 0)));

    // Um quadrado por pedido, com os quatro grupos em sequência.
    const larga = A.el("fig").parentElement.clientWidth > 480, col = larga ? 50 : 40, lado = Math.floor(Math.min(620, Math.max(260, A.el("fig").parentElement.clientWidth)) / col);
    const t = A.tela("fig", (1000 / col) * lado, `Mil pedidos: ${vp} fraudes acusadas, ${fp} honestos acusados, ${fn} fraudes que passaram e ${vn} honestos aprovados.`);
    const tipos = [[vp, COR.vermelho, null], [fp, COR.marinho, null], [fn, "#fff", COR.vermelho], [vn, COR.linha, null]];
    let i = 0;
    tipos.forEach(([n, cor, borda]) => {
      for (let j = 0; j < n; j++, i++) t.p("rect", { x: (i % col) * lado + 1, y: Math.floor(i / col) * lado + 1, width: lado - 2, height: lado - 2, fill: cor, stroke: borda, "stroke-width": borda ? 2 : null });
    });

    const a = A.tela("alertas", 54, `Entre os alertas, ${pct(p)} são fraude.`);
    a.p("rect", { x: 0, y: 4, width: a.w, height: 24, fill: COR.marinho });
    a.p("rect", { x: 0, y: 4, width: a.w * p, height: 24, fill: COR.vermelho });
    a.texto(0, 46, `Fraude: ${pct(p)}`, { class: "forte" });
    a.texto(a.w, 46, `Honesto: ${pct(1 - p)}`, { "text-anchor": "end", class: "forte" });

    const c = A.tela("curva", 210, `Chance de o alerta ser fraude conforme a taxa-base. Hoje, ${pct(b)} de fraudes dão ${pct(p)}.`), X = A.escala(0, 50, 48, c.w - 14), Y = A.escala(0, 100, 165, 24);
    A.eixoY(c, Y, 48, c.w - 14, 0, 100, "Alertas que são fraude (%)", 4); A.eixoX(c, X, 165, 0, 50, "Fraudes entre os pedidos (%)", 5);
    const pontos = Array.from({ length: 100 }, (_, k) => (k + 1) / 200);
    c.p("polyline", { points: pontos.map((v) => `${X(100 * v)},${Y(100 * A.bayes(v, s, f))}`).join(" "), fill: "none", stroke: COR.marinho, "stroke-width": 3 });
    c.p("circle", { cx: X(100 * b), cy: Y(100 * p), r: 7, fill: "#fff", stroke: COR.vermelho, "stroke-width": 4 });

    A.frase("leitura", `De 1.000 pedidos, cerca de ${br(vp + fp, 0)} disparam o alerta e ${br(vp, 0)} são fraude: **${pct(p)}** dos alertas estão certos.`);
    A.escrever("leitura2", p < 0.5 ? "A maioria dos acusados é honesta. Verifique antes de cancelar." : p < 0.9 ? "A maioria dos alertas está certa, mas ainda há honestos entre os acusados. Mantenha uma verificação." : "Quase todo alerta é fraude. Mesmo assim, ofereça um caminho para o cliente honesto contestar.");
    const n = (v) => A.num(v, 4);
    A.tex("eq", `P(F\\mid E)=\\frac{P(F)\\,P(E\\mid F)}{P(F)\\,P(E\\mid F)+P(\\bar F)\\,P(E\\mid\\bar F)}\\\\[8pt] P(F\\mid E)=\\frac{${n(b * s)}}{${n(b * s)}+${n((1 - b) * f)}}=${A.num(100 * p)}\\%`);
  }

  A.laboratorio(desenhar);
})();
