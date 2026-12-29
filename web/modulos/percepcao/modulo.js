(function () {
  "use strict";
  const A = window.ADD, { el, br, COR } = A, TIPOS = ["Posição", "Comprimento", "Ângulo", "Área"];
  let rodada, erros, conferido, ordem;

  // Cada bloco de quatro rodadas passa pelos quatro desenhos, em ordem sorteada.
  function atual() {
    const bloco = Math.floor(rodada / 4), g = A.sorteador(70 + bloco);
    ordem = TIPOS.map((t) => [g.uniforme(), t]).sort((a, b) => a[0] - b[0]).map(([, t]) => t);
    const h = A.sorteador(9000 + rodada);
    h.uniforme();
    return { tipo: ordem[rodada % 4], p: 20 + Math.floor(76 * h.uniforme()) };
  }

  function desenho(tipo, p) {
    const t = A.tela("fig", 270, `Desenho em ${tipo.toLowerCase()}: compare B com A.`), cx = t.w / 2, letra = (x, y, s) => t.texto(x, y, s, { "text-anchor": "middle", class: "forte" });
    if (tipo === "Posição" || tipo === "Comprimento") {
      const L = 62, k = 2.1, sobe = tipo === "Comprimento" ? 24 : 0, chao = 240; // sem linha de base comum, só resta comparar comprimentos
      t.p("rect", { x: cx - 95, y: chao - 100 * k, width: L, height: 100 * k, fill: COR.marinho });
      t.p("rect", { x: cx + 33, y: chao - p * k - sobe * (1 - p / 100) * 2, width: L, height: p * k, fill: COR.anil });
      if (!sobe) t.p("line", { x1: cx - 120, x2: cx + 120, y1: chao, y2: chao, stroke: COR.cinza });
      letra(cx - 64, 262, "A"); letra(cx + 64, 262, "B");
    } else if (tipo === "Ângulo") {
      const total = 100 + p + 210, r = 112, cy = 130, ponto = (f) => [cx + r * Math.sin(2 * Math.PI * f), cy - r * Math.cos(2 * Math.PI * f)];
      let de = 0.11;
      [[100, COR.marinho, "A"], [p, COR.anil, "B"], [210, COR.linha, ""]].forEach(([v, cor, nome]) => {
        const ate = de + v / total, [x0, y0] = ponto(de), [x1, y1] = ponto(ate), m = 2 * Math.PI * ((de + ate) / 2);
        t.p("path", { d: `M${cx} ${cy} L${x0} ${y0} A${r} ${r} 0 ${v / total > 0.5 ? 1 : 0} 1 ${x1} ${y1} Z`, fill: cor, stroke: "#fff", "stroke-width": 2 });
        if (nome) letra(cx + (r + 16) * Math.sin(m), cy - (r + 16) * Math.cos(m) + 5, nome);
        de = ate;
      });
    } else {
      const r = 72;
      t.p("circle", { cx: cx - 80, cy: 120, r, fill: COR.marinho });
      t.p("circle", { cx: cx + 80, cy: 120, r: r * Math.sqrt(p / 100), fill: COR.anil });
      letra(cx - 80, 222, "A"); letra(cx + 80, 222, "B");
    }
  }

  function desenhar() {
    const { tipo, p } = atual(), palpite = A.valor("palpite");
    A.escrever("pergunta", `Rodada ${rodada + 1}, ${tipo.toLowerCase()}: quantos por cento de A vale B?`);
    desenho(tipo, p);
    const m = TIPOS.map((k) => { const e = erros.filter((v) => v.tipo === k).map((v) => Math.abs(v.e)); return { k, n: e.length, m: e.length ? A.media(e) : null }; });
    const max = Math.max(10, ...m.map((v) => v.m || 0)), t = A.tela("placar", 118, m.map((v) => `${v.k}: ${v.n ? `${br(v.m, 1)} pontos em ${v.n} rodadas` : "sem rodadas"}`).join("; ")), X = A.escala(0, max, 104, t.w - 150);
    m.forEach((v, i) => {
      const y = 4 + i * 28;
      t.texto(0, y + 14, v.k);
      if (v.n) t.p("rect", { x: 104, y, width: Math.max(1, X(v.m) - 104), height: 19, fill: COR.marinho });
      t.texto((v.n ? X(v.m) : 104) + 6, y + 14, v.n ? `${br(v.m, 1)} pontos (${v.n})` : "ainda não", { class: v.n ? "forte" : "rotulo" });
    });
    A.escrever("n_rod", br(erros.length, 0));
    A.escrever("n_erro", erros.length ? br(A.media(erros.map((v) => Math.abs(v.e))), 1) : "–");
    const u = erros[erros.length - 1];
    A.escrever("n_ult", u ? `${u.e > 0 ? "+" : ""}${br(u.e, 0)}` : "–");
    el("conferir").disabled = conferido; el("palpite").disabled = conferido;
    if (!conferido) {
      A.frase("leitura", "Dê o seu palpite **sem medir** e confira."); A.escrever("leitura2", "");
      A.tex("eq", "\\text{erro}=\\text{palpite}-\\text{valor}\\qquad \\text{área}=\\pi r^2"); return;
    }
    A.frase("leitura", `B vale **${p}%** de A. Você disse ${palpite}%: ${palpite === p ? "exato" : `${Math.abs(palpite - p)} pontos ${palpite > p ? "a mais" : "a menos"}`}.`);
    const com = m.filter((v) => v.n >= 2).sort((a, b) => a.m - b.m);
    A.escrever("leitura2", com.length === 4 ? `Até aqui, você lê melhor ${com[0].k.toLowerCase()} e pior ${com[3].k.toLowerCase()}. São poucas rodadas: não generalize.` : "Faça ao menos oito rodadas para comparar os quatro desenhos.");
    A.tex("eq", `\\text{erro}=\\text{palpite}-\\text{valor}=${palpite}-${p}=${palpite - p}` + (tipo === "Área" ? `\\\\[8pt] \\frac{r_B}{r_A}=\\sqrt{${A.num(p / 100, 2)}}=${A.num(Math.sqrt(p / 100), 2)}` : ""));
  }

  el("conferir").addEventListener("click", () => { const { tipo, p } = atual(); erros.push({ tipo, e: A.valor("palpite") - p }); conferido = true; atualizar(); });
  el("proxima").addEventListener("click", () => { rodada++; conferido = false; el("palpite").value = 50; atualizar(); });
  const atualizar = A.laboratorio(desenhar, () => { rodada = 0; erros = []; conferido = false; el("palpite").disabled = false; });
})();
