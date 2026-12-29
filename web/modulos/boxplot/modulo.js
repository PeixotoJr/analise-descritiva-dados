(function () {
  "use strict";
  const A = window.ADD, { el, br, COR } = A, ULTIMO = 5;
  let passo = 0;

  function desenhar() {
    const x = A.ordenar(A.lerNumeros(el("valores").value)), n = x.length, metodo = A.escolhido("metodo");
    if (n < 4 || n > 40) throw new Error(`Informe de 4 a 40 valores. Você informou ${n}.`);
    const [q1, md, q3] = A.quartis(x, metodo), iqr = q3 - q1, [a, b] = A.cercas(x, 1.5, metodo);
    const dentro = x.filter((v) => v >= a && v <= b), fora = x.filter((v) => v < a || v > b);
    const casas = 2, f = (v) => br(v, casas).replace(/,?0+$/, (z) => (z.startsWith(",") ? "" : z.replace(/0+$/, "")));
    const ver = (p) => passo >= p;

    const min = x[0], max = x[n - 1], folga = (max - min || 1) * 0.06;
    const lo = Math.min(min, ver(4) && a > min - (max - min) ? a : min) - folga, hi = Math.max(max, ver(4) && b < max + (max - min) ? b : max) + folga;
    const t = A.tela("fig", 250, `Pontos e boxplot de ${n} valores, de ${f(min)} a ${f(max)}.`), X = A.escala(lo, hi, 14, t.w - 14);

    // Pontos empilhados; as metades mudam de cor quando entram na conta.
    const pilha = {}, m = n >> 1;
    x.forEach((v, i) => {
      const k = Math.round(X(v)); pilha[k] = (pilha[k] || 0) + 1;
      const baixo = metodo === "metades" && i < m, alto = metodo === "metades" && i >= n - m;
      const cor = ver(4) && fora.includes(v) ? COR.vermelho : ver(2) && baixo ? COR.anil : ver(3) && alto ? COR.verde : COR.marinho;
      t.p("circle", { cx: X(v), cy: 100 - (pilha[k] - 1) * Math.min(13, 84 / (n / 2)), r: 5, fill: cor });
    });
    A.eixoX(t, X, 206, lo, hi);
    const y = 158, h = 22, linha = (v, cor) => t.p("line", { x1: X(v), x2: X(v), y1: y - h, y2: y + h, stroke: cor, "stroke-width": 3 });
    if (ver(3)) t.p("rect", { x: X(q1), y: y - h, width: Math.max(1, X(q3) - X(q1)), height: 2 * h, fill: COR.gelo, stroke: COR.marinho, "stroke-width": 2 });
    if (ver(1)) { linha(md, COR.vermelho); t.texto(X(md), y - h - 8, "mediana", { "text-anchor": "middle", class: "forte" }); }
    if (ver(2) && !ver(3)) linha(q1, COR.marinho);
    if (ver(4)) [[a, "cerca"], [b, "cerca"]].forEach(([c, r]) => {
      if (c < lo || c > hi) return;
      t.p("line", { x1: X(c), x2: X(c), y1: y - 34, y2: y + 34, stroke: COR.cinza, "stroke-dasharray": "5 4" });
      t.texto(X(c), y + 46 - 84, r, { "text-anchor": "middle", class: "rotulo" });
    });
    if (ver(5)) {
      [[q1, dentro[0]], [q3, dentro[dentro.length - 1]]].forEach(([de, ate]) => {
        t.p("line", { x1: X(de), x2: X(ate), y1: y, y2: y, stroke: COR.marinho, "stroke-width": 2 });
        t.p("line", { x1: X(ate), x2: X(ate), y1: y - 10, y2: y + 10, stroke: COR.marinho, "stroke-width": 2 });
      });
      fora.forEach((v) => t.p("circle", { cx: X(v), cy: y, r: 5, fill: "#fff", stroke: COR.vermelho, "stroke-width": 2.5 }));
    }

    const meio = n % 2 ? `o ${m + 1}º valor` : `a média entre o ${m}º e o ${m + 1}º valores`;
    const como = metodo === "metades" ? (de) => `É a mediana dos ${m} ${de} valores${n % 2 ? ", sem contar o do meio" : ""}.` : (de) => `O pandas interpola entre os vizinhos da posição ${f(de === "menores" ? 0.25 * (n - 1) + 1 : 0.75 * (n - 1) + 1)}.`;
    A.frase("passo_txt", [
      `**Passo 0. Ordene.** São ${n} valores: ${x.map(f).join("; ")}.`,
      `**Passo 1. Mediana.** Com ${n} valores, é ${meio}: ${f(md)}.`,
      `**Passo 2. Primeiro quartil.** ${como("menores")} Q₁ = ${f(q1)}.`,
      `**Passo 3. Terceiro quartil.** ${como("maiores")} Q₃ = ${f(q3)}. A caixa vai de ${f(q1)} a ${f(q3)}.`,
      `**Passo 4. Cercas.** IQR = ${f(q3)} − ${f(q1)} = ${f(iqr)}. As cercas ficam a 1,5 vez isso: ${f(a)} e ${f(b)}.`,
      `**Passo 5. Hastes e pontos.** A haste vai até o último dado dentro da cerca (${f(dentro[0])} e ${f(dentro[dentro.length - 1])}), e não até a cerca.`,
    ][passo]);
    el("antes").disabled = passo === 0; el("depois").disabled = passo === ULTIMO; el("tudo").disabled = passo === ULTIMO;
    A.escrever("n_md", ver(1) ? f(md) : "?"); A.escrever("n_q1", ver(2) ? f(q1) : "?"); A.escrever("n_q3", ver(3) ? f(q3) : "?");
    A.escrever("n_iqr", ver(4) ? f(iqr) : "?"); A.escrever("n_cerca", ver(4) ? `${f(a)} e ${f(b)}` : "?");
    const q = (v) => f(v).replace(",", "{,}").replace("−", "-");
    A.tex("eq", ver(4) ? `Q_1-1{,}5\\,IQR=${q(q1)}-1{,}5\\cdot${q(iqr)}=${q(a)}\\\\ Q_3+1{,}5\\,IQR=${q(q3)}+1{,}5\\cdot${q(iqr)}=${q(b)}` : "Q_1-1{,}5\\,IQR\\qquad Q_3+1{,}5\\,IQR");
    if (!ver(5)) { A.escrever("leitura", "Avance os passos para completar o desenho."); A.escrever("leitura2", ""); return; }
    A.frase("leitura", `A metade central dos dados está entre **${f(q1)}** e **${f(q3)}**.`);
    A.escrever("leitura2", fora.length ? `Além das cercas: ${fora.map(f).join("; ")}. Investigue antes de decidir: ponto isolado não é sinônimo de erro.` : "Nenhum valor passou das cercas.");
  }

  const ir = (p) => () => { passo = A.limitar(p(), 0, ULTIMO); atualizar(); };
  el("antes").addEventListener("click", ir(() => passo - 1));
  el("depois").addEventListener("click", ir(() => passo + 1));
  el("tudo").addEventListener("click", ir(() => ULTIMO));
  const atualizar = A.laboratorio(desenhar, () => { passo = 0; });
})();
