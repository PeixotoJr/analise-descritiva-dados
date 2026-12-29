(function () {
  "use strict";
  const A = window.ADD, { el, br, COR } = A, N = 120, NOMES = { nenhum: "nenhum defeito", curva: "curva", funil: "funil", ondas: "dependência", ponto: "ponto influente" };
  const PISTA = {
    nenhum: "Nuvem sem desenho: siga em frente. O modelo não esqueceu nada que estes resíduos mostrem.",
    curva: "Os resíduos começam de um lado do zero, trocam no meio e voltam. A forma não é uma reta.",
    funil: "Os erros crescem da esquerda para a direita. A reta está certa em média, mas a margem única engana.",
    ondas: "Cada resíduo se parece com o vizinho. Há menos informação do que parecem dizer os casos.",
    ponto: "Um caso distante puxou a reta para si. Por isso o resíduo dele parece comum.",
  };
  let rodada, acertos, jogadas, certo, respondeu, aberto;

  function simular(tipo, forca, semente) {
    const g = A.sorteador(semente), x = Array.from({ length: N }, () => 10 * g.uniforme()).sort((a, b) => a - b);
    let e = x.map(() => g.normal());
    if (tipo === "curva") e = e.map((v, i) => v + forca * 0.12 * ((x[i] - 5) ** 2 - 25 / 3));
    if (tipo === "funil") e = e.map((v, i) => (v * (1 + (forca * x[i]) / 4)) / (1 + forca * 0.6));
    if (tipo === "ondas") { const r = Math.min(0.95, forca / 5); e.forEach((v, i) => { if (i) e[i] = r * e[i - 1] + v * Math.sqrt(1 - r * r); }); }
    const y = x.map((v, i) => 5 + 2 * v + e[i]);
    if (tipo === "ponto") { x.splice(24); y.splice(24); x.forEach((_, i) => { x[i] = (x[i] / x[23]) * 6; y[i] = 5 + 2 * x[i] + e[i] * 0.8; }); x.push(14); y.push(33 - 5 * forca); }
    return { x, y };
  }

  function comESem(x, y, m, res) {
    const s = A.minimosQuadrados(x.slice(0, -1), y.slice(0, -1)), k = x.length - 1;
    return `Ele está a ${br(Math.abs(y[k] - s.b0 - s.b1 * x[k]), 1)} da reta dos demais, mas o resíduo é de só ${br(Math.abs(res[k]), 1)}. Sem ele, a inclinação é ${br(s.b1, 2)}; com ele, ${br(m.b1, 2)}.`;
  }

  function novo() {
    const g = A.sorteador(500 + rodada);
    certo = ["nenhum", "curva", "funil", "ondas"][Math.floor(g.uniforme() * 4)];
    respondeu = null;
    document.querySelectorAll('input[name="palpite"]').forEach((r) => { r.checked = false; r.disabled = false; });
  }

  function desenhar() {
    const jogo = A.escolhido("modo") === "jogo";
    el("c_ver").hidden = jogo; el("c_jogo").hidden = !jogo;
    aberto = !jogo || respondeu;
    el("g_dados").hidden = !aberto;
    const tipo = jogo ? certo : el("tipo").value, { x, y } = jogo ? simular(certo, 4, 900 + rodada) : simular(tipo, A.valor("forca"), 11), n = x.length;
    const m = A.inferencia(x, y), prev = x.map((v) => m.b0 + m.b1 * v), res = y.map((v, i) => v - prev[i]), dp = (l) => A.desvio(l), terco = Math.floor(n / 3);

    if (aberto) {
      const t = A.tela("fig", 235, `Dados e reta ajustada, com inclinação ${br(m.b1, 2)}.`), x1 = tipo === "ponto" ? 15 : 10, lo = Math.min(0, ...y), hi = Math.max(30, ...y), X = A.escala(0, x1, 40, t.w - 12), Y = A.escala(lo, hi, 195, 12);
      A.eixoY(t, Y, 40, t.w - 12, lo, hi, null, 4); A.eixoX(t, X, 195, 0, x1, "x");
      x.forEach((v, i) => t.p("circle", { cx: X(v), cy: Y(y[i]), r: tipo === "ponto" && i === n - 1 ? 7 : 3.5, fill: tipo === "ponto" && i === n - 1 ? COR.vermelho : COR.marinho, "fill-opacity": 0.75 }));
      const reta = (r, cor, traco) => t.p("line", { x1: X(0), x2: X(x1), y1: Y(r.b0), y2: Y(r.b0 + r.b1 * x1), stroke: cor, "stroke-width": 3, "stroke-dasharray": traco });
      if (tipo === "ponto") reta(A.minimosQuadrados(x.slice(0, -1), y.slice(0, -1)), COR.verde, "7 5");
      reta(m, COR.vermelho);
    }
    const lim = Math.max(...res.map(Math.abs)) * 1.1, a = Math.min(...prev), b = Math.max(...prev), f = (b - a) * 0.04 || 1;
    const q = A.tela("res", 270, aberto ? `Resíduos contra valores previstos: ${NOMES[tipo]}.` : `Resíduos de ${n} casos contra os valores previstos. Qual é o defeito?`), Xq = A.escala(a - f, b + f, 40, q.w - 12), Yq = A.escala(-lim, lim, 225, 20);
    A.eixoY(q, Yq, 40, q.w - 12, -lim, lim, "Resíduo", 4); A.eixoX(q, Xq, 225, a - f, b + f, "Valor previsto");
    q.p("line", { x1: 40, x2: q.w - 12, y1: Yq(0), y2: Yq(0), stroke: COR.vermelho, "stroke-width": 2 });
    if (tipo === "ondas" && aberto) q.p("polyline", { points: prev.map((v, i) => `${Xq(v)},${Yq(res[i])}`).join(" "), fill: "none", stroke: COR.claro, "stroke-width": 1.5 });
    prev.forEach((v, i) => q.p("circle", { cx: Xq(v), cy: Yq(res[i]), r: tipo === "ponto" && i === n - 1 ? 7 : 3.5, fill: tipo === "ponto" && i === n - 1 ? COR.vermelho : COR.marinho, "fill-opacity": 0.75 }));

    const viz = A.correlacao(res.slice(1), res.slice(0, -1));
    Object.entries({ n_r2: br(m.r2, 2), n_b1: br(m.b1, 2), n_esq: br(dp(res.slice(0, terco)), 2), n_dir: br(dp(res.slice(-terco)), 2), n_vz: br(viz, 2) }).forEach(([id, v]) => A.escrever(id, aberto ? v : "?"));
    A.escrever("placar", `${acertos} de ${jogadas} certas.`);
    if (jogo && !respondeu) { A.frase("leitura", "**Que defeito você vê?** Escolha um palpite."); A.escrever("leitura2", ""); }
    else if (jogo) { A.frase("leitura", respondeu === certo ? `**Certo:** ${NOMES[certo]}.` : `**Era ${NOMES[certo]}.** Você disse ${NOMES[respondeu]}.`); A.escrever("leitura2", PISTA[certo]); }
    else if (A.valor("forca") === 0) { A.frase("leitura", "Com força zero, **não há defeito**."); A.escrever("leitura2", PISTA.nenhum); }
    else { A.frase("leitura", `**${NOMES[tipo][0].toUpperCase()}${NOMES[tipo].slice(1)}.** ${PISTA[tipo]}`); A.escrever("leitura2", tipo === "nenhum" ? "" : tipo === "ponto" ? comESem(x, y, m, res) : `O R² é ${br(m.r2, 2)} e não avisa de nada.`); }
    A.tex("eq", aberto ? `e=y-\\hat y=y-(${A.num(m.b0, 2)}+${A.num(m.b1, 2)}\\,x)` : "e=y-\\hat y=y-(b_0+b_1x)");
  }

  document.querySelectorAll('input[name="palpite"]').forEach((r) => r.addEventListener("input", () => {
    respondeu = r.value; jogadas++;
    if (respondeu === certo) acertos++;
    document.querySelectorAll('input[name="palpite"]').forEach((k) => { k.disabled = true; });
  }));
  el("outro").addEventListener("click", () => { rodada++; novo(); atualizar(); });
  const atualizar = A.laboratorio(desenhar, () => { rodada = 1; acertos = 0; jogadas = 0; novo(); });
})();
