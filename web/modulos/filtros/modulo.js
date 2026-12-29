(function () {
  "use strict";
  const A = window.ADD, { el, br, pct, criar, COR } = A, REAIS = A.DADOS.recortes.map(([canal, categoria, cidade, n, k]) => ({ canal, categoria, cidade, n, k })), MIN = 30;
  const soma = (l) => ({ n: A.soma(l.map((r) => r.n)), k: A.soma(l.map((r) => r.k)) }), CAMPOS = ["canal", "categoria", "cidade"];
  const TAXA = Object.fromEntries([...new Set(REAIS.map((r) => r.canal))].map((c) => { const s = soma(REAIS.filter((r) => r.canal === c)); return [c, s.k / s.n]; }));
  let semente, vistos, sorteados;

  function sortear() {
    const g = A.sorteador(semente);
    sorteados = REAIS.map((r) => { let k = 0; for (let i = 0; i < r.n; i++) if (g.uniforme() < TAXA[r.canal]) k++; return { ...r, k }; });
  }
  CAMPOS.forEach((c) => el(c).append(...["Todos", ...new Set(REAIS.map((r) => r[c]))].map((v) => criar("option", { value: v }, v))));

  function desenhar() {
    const acaso = A.escolhido("dados") === "acaso", base = acaso ? sorteados : REAIS, f = Object.fromEntries(CAMPOS.map((c) => [c, el(c).value]));
    el("sortear").disabled = !acaso;
    const dentro = base.filter((r) => CAMPOS.every((c) => f[c] === "Todos" || r[c] === f[c])), { n, k } = soma(dentro), nome = CAMPOS.map((c) => f[c]).filter((v) => v !== "Todos").join(" + ") || "Rede inteira";
    if (nome !== "Rede inteira") vistos.add(nome);
    const pequeno = n < MIN, avisar = el("aviso").checked, rede = soma(base), t0 = rede.k / rede.n;
    A.escrever("c_titulo", `Atraso: ${nome}`);
    A.escrever("c_valor", avisar && pequeno ? `${k} de ${n} pedidos` : pct(k / n));
    A.escrever("c_nota", avisar ? (pequeno ? "Grupo pequeno: a porcentagem enganaria." : `${br(k, 0)} de ${br(n, 0)} pedidos`) : "");
    el("cartao").style.background = avisar && pequeno ? COR.gelo : "";

    const [a, b] = A.wilson(k, n), t = A.tela("faixa", 92, `Taxa observada ${pct(k / n)}. Intervalo de 95%: de ${pct(a, 0)} a ${pct(b, 0)}. Rede: ${pct(t0)}.`), X = A.escala(0, 100, 12, t.w - 18);
    A.eixoX(t, X, 52, 0, 100, "Taxa de atraso (%)", 5);
    t.p("line", { x1: X(100 * a), x2: X(100 * b), y1: 30, y2: 30, stroke: COR.marinho, "stroke-width": 9, "stroke-opacity": 0.45 });
    t.p("circle", { cx: X((100 * k) / n), cy: 30, r: 7, fill: COR.marinho });
    t.p("line", { x1: X(100 * t0), x2: X(100 * t0), y1: 10, y2: 52, stroke: COR.vermelho, "stroke-width": 2.5, "stroke-dasharray": "5 3" });
    t.texto(X(100 * t0) + 5, 12, "rede", { class: "forte" });

    const q = A.tela("funil", 270, `Os 60 recortes: pedidos na horizontal e taxa de atraso na vertical. ${base.filter((r) => r.n < MIN).length} têm menos de 30 pedidos.`), maxN = 10 * Math.ceil(Math.max(...REAIS.map((r) => r.n)) / 10), Xq = A.escala(0, maxN, 48, q.w - 12), Yq = A.escala(0, 60, 225, 32), tx = (r) => (100 * r.k) / r.n;
    q.p("rect", { x: Xq(0), y: 32, width: Xq(MIN) - Xq(0), height: 193, fill: COR.gelo });
    A.eixoY(q, Yq, 48, q.w - 12, 0, 60, "Taxa de atraso (%)", 4); A.eixoX(q, Xq, 225, 0, maxN, "Pedidos no recorte", 6);
    q.p("line", { x1: 48, x2: q.w - 12, y1: Yq(100 * t0), y2: Yq(100 * t0), stroke: COR.vermelho, "stroke-width": 2, "stroke-dasharray": "5 3" });
    base.forEach((r) => {
      const eu = nome !== "Rede inteira" && dentro.includes(r);
      q.p("circle", { cx: Xq(Math.min(maxN, r.n)), cy: Yq(Math.min(60, tx(r))), r: eu ? 7 : 4.5, fill: eu ? COR.vermelho : COR.marinho, "fill-opacity": eu ? 1 : 0.6 });
    });
    const pior = base.reduce((u, v) => (tx(v) > tx(u) ? v : u));
    A.escrever("n_rec", br(vistos.size, 0)); A.escrever("n_peq", `${base.filter((r) => r.n < MIN).length} de ${base.length}`); A.escrever("n_pior", `${pct(pior.k / pior.n)} (${pior.k} de ${pior.n})`);
    const contem = a <= t0 && t0 <= b;
    A.frase("leitura", `São **${br(k, 0)} atrasos em ${br(n, 0)} pedidos**. A taxa por trás deles pode ir de ${pct(a, 0)} a ${pct(b, 0)}.`);
    A.escrever("leitura2", acaso ? `Neste sorteio, o pior recorte é ${pior.canal} + ${pior.categoria} + ${pior.cidade}. Não há nada de especial nele.` : nome === "Rede inteira" ? "Filtre até achar um recorte assustador." : contem ? "O intervalo contém a taxa da rede: este recorte, sozinho, não mostra diferença." : pequeno ? "O intervalo não contém a taxa da rede, mas o grupo é pequeno e você escolheu entre 60. É uma pista, e não uma prova." : `O intervalo não contém a taxa da rede (${pct(t0)}). Compare também com o próprio canal antes de concluir.`);
    A.tex("eq", `\\text{taxa}=\\frac{${br(k, 0)}}{${br(n, 0)}}=${A.num((100 * k) / n)}\\%\\\\[8pt] 3\\text{ canais}\\times4\\text{ categorias}\\times5\\text{ cidades}=60`);
  }

  el("sortear").addEventListener("click", () => { semente++; sortear(); atualizar(); });
  const atualizar = A.laboratorio(desenhar, () => { semente = 1; vistos = new Set(); sortear(); });
})();
