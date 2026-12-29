(function () {
  "use strict";
  const A = window.ADD, { el, br, COR } = A, POP = A.VALORES.satisfacao, M = A.media(POP), CASAS = 2;
  const RESPONDE = [0.6, 0.4, 0.08, 0.12, 0.45]; // chance de resposta de cada nota, com a diferença no máximo
  const IGUAL = 0.25; // chance de todos quando não há diferença
  const parte = (l) => [1, 2, 3, 4, 5].map((k) => l.filter((v) => v === k).length / l.length), TODOS = parte(POP);
  let medias, respostas, desvios, ultima, g;

  function pesquisar() {
    const n = A.daLista("n"), f = A.escolhido("quem") === "todos" ? null : A.valor("forca") / 100, fila = [...POP], r = [];
    for (let i = 0; i < n; i++) { // sorteio sem reposição
      const j = i + Math.floor(g.uniforme() * (fila.length - i));
      [fila[i], fila[j]] = [fila[j], fila[i]];
      if (f === null || g.uniforme() < IGUAL + f * (RESPONDE[fila[i] - 1] - IGUAL)) r.push(fila[i]);
    }
    if (!r.length) return;
    ultima = r;
    medias.push(A.media(r));
    respostas.push(r.length);
    if (r.length > 1) desvios.push(A.desvio(r));
  }
  const varias = (k) => { for (let i = 0; i < k; i++) pesquisar(); };
  function recomecar() { g = A.sorteador(7); medias = []; respostas = []; desvios = []; ultima = null; varias(200); }

  function desenhar() {
    el("c_forca").hidden = A.escolhido("quem") === "todos";
    const p = parte(ultima), t = A.tela("fig", 190, `Notas de 1 a 5 na última pesquisa: ${p.map((v, i) => `nota ${i + 1}, ${A.pct(v, 0)} contra ${A.pct(TODOS[i], 0)} de todos`).join("; ")}.`);
    const topo = Math.max(0.5, ...p), Y = A.escala(0, topo, 160, 18), L = t.w / 5;
    p.forEach((v, i) => {
      const w = Math.min(60, L * 0.38), c = L * (i + 0.5);
      t.p("rect", { x: c - w, y: Y(v), width: w - 1, height: 160 - Y(v), fill: COR.marinho });
      t.p("rect", { x: c + 2, y: Y(TODOS[i]), width: w - 1, height: 160 - Y(TODOS[i]), fill: "#fff", stroke: COR.cinza, "stroke-width": 2 });
      t.texto(c - w / 2, Y(v) - 5, A.pct(v, 0), { "text-anchor": "middle" });
      t.texto(c, 179, `Nota ${i + 1}`, { "text-anchor": "middle" });
    });

    const m = A.media(medias), s = medias.length > 1 ? A.desvio(medias) : null;
    const q = A.tela("medias", 215, `Médias de ${medias.length} pesquisas, em torno de ${br(m, CASAS)}. A média de todos os clientes é ${br(M, CASAS)}.`), X = A.escala(2.4, 4.9, 12, q.w - 12);
    const c = A.classes(medias, 0.05, 0), H = A.escala(0, Math.max(...c.map((v) => v.f)), 165, 30);
    A.histograma(q, c, X, H, () => COR.marinho);
    A.eixoX(q, X, 165, 2.4, 4.9, "Satisfação média", 5);
    [[M, COR.verde, `Todos: ${br(M, CASAS)}`, null, 12], [m, COR.vermelho, `Pesquisas: ${br(m, CASAS)}`, "6 4", 26]].forEach(([v, cor, nome, traco, y], k) => {
      q.p("line", { x1: X(v), x2: X(v), y1: y + 4, y2: 165, stroke: cor, "stroke-width": 3, "stroke-dasharray": traco });
      const dir = k ? m >= M : m < M;
      q.texto(X(v) + (dir ? 6 : -6), y + 4, nome, { "text-anchor": dir ? "start" : "end", class: "forte" });
    });

    const vies = m - M, nm = A.media(respostas), sp = desvios.length ? A.media(desvios) : A.desvio(POP);
    A.escrever("n_pesq", br(medias.length, 0)); A.escrever("n_resp", br(nm, 0));
    A.escrever("n_vies", (vies > 0.005 ? "+" : "") + br(vies, CASAS)); A.escrever("n_osc", br(s, CASAS));
    const alguns = A.escolhido("quem") === "alguns" && A.valor("forca") > 0;
    A.frase("leitura", `Em média, as pesquisas dão **${br(m, CASAS)}**; o certo é ${br(M, CASAS)}. Uma pesquisa costuma oscilar **${br(s, CASAS)}** para mais ou para menos em torno do próprio centro.`);
    A.escrever("leitura2", alguns ? "O centro está deslocado. Mais convites estreitam o monte, mas não o levam ao lugar certo." : nm === POP.length ? "Você ouviu todos: não sobra erro de sorteio." : "O monte está centrado no valor certo. Aqui, o único erro é o do sorteio.");
    A.tex("eq", `\\text{oscilação}\\approx\\frac{s}{\\sqrt n}=\\frac{${A.num(sp, 2)}}{\\sqrt{${br(nm, 0)}}}=${A.num(sp / Math.sqrt(nm), 2)}`);
  }

  el("uma").addEventListener("click", () => { varias(1); atualizar(); });
  el("cem").addEventListener("click", () => { varias(200); atualizar(); });
  el("controles").addEventListener("input", recomecar, true); // outra regra, outras pesquisas
  const atualizar = A.laboratorio(desenhar, recomecar);
})();
