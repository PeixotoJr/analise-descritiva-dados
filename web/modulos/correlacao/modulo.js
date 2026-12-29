(function () {
  "use strict";
  const A = window.ADD, { el, br, COR } = A;
  let rodada, erros, conferido, pontos;

  function sortear() {
    const g = A.sorteador(1000 + rodada), alvo = Math.round((g.uniforme() * 2 - 1) * 97) / 100, n = 30 + Math.floor(g.uniforme() * 70);
    const x = Array.from({ length: n }, g.normal), y = x.map((v) => alvo * v + Math.sqrt(1 - alvo * alvo) * g.normal());
    pontos = { x, y, r: A.correlacao(x, y) };
    conferido = false;
  }

  function moldura(rx, ry, rotX, rotY, descricao) {
    const t = A.tela("fig", 340, descricao), X = A.escala(...rx, 40, t.w - 12), Y = A.escala(...ry, 290, 24);
    A.eixoY(t, Y, 40, t.w - 12, ...ry, rotY); A.eixoX(t, X, 290, ...rx, rotX);
    return { t, X, Y };
  }
  const limites = (v) => { const a = Math.min(...v), b = Math.max(...v), f = (b - a) * 0.06; return [a - f, b + f]; };

  function olho() {
    const { x, y, r } = pontos, { t, X, Y } = moldura(limites(x), limites(y), "x", "y", conferido ? `Nuvem de ${x.length} pontos com r de ${br(r, 2)}.` : `Nuvem de ${x.length} pontos. Estime a correlação.`);
    x.forEach((v, i) => t.p("circle", { cx: X(v), cy: Y(y[i]), r: 4.5, fill: COR.marinho, "fill-opacity": 0.75 }));
    A.escrever("n_rodadas", br(erros.length, 0));
    A.escrever("n_erro", erros.length ? br(A.media(erros), 2) : "–");
    A.escrever("n_melhor", erros.length ? br(Math.min(...erros), 2) : "–");
    el("conferir").disabled = conferido;
    const { sxy, sxx, syy } = A.somas(x, y);
    A.tex("eq", conferido ? `r=\\frac{S_{xy}}{\\sqrt{S_{xx}S_{yy}}}=\\frac{${A.num(sxy)}}{\\sqrt{${A.num(sxx)}\\cdot${A.num(syy)}}}=${A.num(r, 2)}` : "r=\\frac{S_{xy}}{\\sqrt{S_{xx}S_{yy}}}");
    if (!conferido) { A.frase("leitura", "Qual é o **r** destes pontos? Dê o palpite e confira."); A.escrever("leitura2", ""); return; }
    const p = A.valor("palpite"), e = Math.abs(p - r);
    A.frase("leitura", `O r é **${br(r, 2)}**. Você disse ${br(p, 2)}: erro de ${br(e, 2)}.`);
    A.escrever("leitura2", `Uma reta explicaria ${br(100 * r * r, 0)}% da variação de y (r²). ${Math.abs(r) < 0.3 ? "Com um r assim, saber x quase não ajuda a prever y." : Math.abs(r) < 0.7 ? "Há tendência, mas os casos se espalham muito em torno dela." : "Os pontos seguem a reta de perto."}`);
  }

  function simpson() {
    const g = A.sorteador(2), d = A.valor("dentro"), dist = A.valor("distancia");
    const x1 = Array.from({ length: 40 }, () => 1 + 4 * g.uniforme()), x2 = x1.map((v) => v + 4);
    const y1 = x1.map((v) => 20 + d * (v - 3) + 0.6 * g.normal()), y2 = x2.map((v) => 20 + dist + d * (v - 7) + 0.6 * g.normal());
    const x = [...x1, ...x2], y = [...y1, ...y2], r = [A.correlacao(x, y), A.correlacao(x1, y1), A.correlacao(x2, y2)];
    const { t, X, Y } = moldura([0, 10], [4, 36], "Desconto (%)", "Vendas (unidades)", `Desconto e vendas em 80 lojas. r de todas: ${br(r[0], 2)}; pequenas: ${br(r[1], 2)}; grandes: ${br(r[2], 2)}.`);
    x1.forEach((v, i) => t.p("circle", { cx: X(v), cy: Y(y1[i]), r: 4.5, fill: COR.marinho }));
    x2.forEach((v, i) => t.p("rect", { x: X(v) - 4, y: Y(y2[i]) - 4, width: 8, height: 8, fill: COR.vermelho }));
    [[x1, y1, COR.marinho, null], [x2, y2, COR.vermelho, null], [x, y, COR.tinta, "7 5"]].forEach(([a, b, cor, traco]) => {
      const q = A.minimosQuadrados(a, b), i = Math.min(...a), f = Math.max(...a);
      t.p("line", { x1: X(i), x2: X(f), y1: Y(q.b0 + q.b1 * i), y2: Y(q.b0 + q.b1 * f), stroke: cor, "stroke-width": 2.5, "stroke-dasharray": traco });
    });
    ["n_total", "n_peq", "n_gra"].forEach((id, i) => A.escrever(id, br(r[i], 2)));
    const inverte = r[1] * r[0] < 0 && r[2] * r[0] < 0 && Math.min(...r.map(Math.abs)) >= 0.1;
    A.frase("leitura", inverte ? `**Paradoxo criado.** No total, mais desconto anda com ${r[0] > 0 ? "mais" : "menos"} vendas. Dentro de cada porte, é o contrário.` : "**Sem paradoxo.** O total e os grupos não apontam para lados opostos.");
    A.escrever("leitura2", inverte ? "A tendência do total vem da diferença entre os portes. Para decidir o desconto de uma loja, olhe o grupo dela." : "Tente fazer o total e os grupos discordarem.");
    A.tex("eq", "r=\\frac{S_{xy}}{\\sqrt{S_{xx}S_{yy}}}");
  }

  function desenhar() {
    const o = A.escolhido("modo") === "olho";
    ["c_olho", "placar"].forEach((id) => { el(id).hidden = !o; });
    ["c_simpson", "tres", "legenda"].forEach((id) => { el(id).hidden = o; });
    (o ? olho : simpson)();
  }

  el("conferir").addEventListener("click", () => { erros.push(Math.abs(A.valor("palpite") - pontos.r)); conferido = true; atualizar(); });
  el("novo").addEventListener("click", () => { rodada++; sortear(); atualizar(); });
  el("palpite").addEventListener("input", () => { if (conferido) { rodada++; sortear(); } }, true);
  const atualizar = A.laboratorio(desenhar, () => { rodada = 1; erros = []; sortear(); });
})();
