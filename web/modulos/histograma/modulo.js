(function () {
  "use strict";
  const A = window.ADD, { el, br, COR } = A, V = A.VALORES;
  const BASES = {
    pedido: { x: V.pedido, larguras: [25, 50, 100, 250, 500, 1000, 2000], i: 5, un: "R$ ", nome: "Valor do pedido (R$)", casos: "pedidos" },
    renda: { x: V.renda, larguras: [100, 250, 500, 1000, 2500, 5000, 10000], i: 3, un: "R$ ", nome: "Renda mensal (R$)", casos: "clientes" },
    idade: { x: V.idade, larguras: [1, 2, 5, 10, 20, 40], i: 2, un: "", nome: "Idade (anos)", casos: "clientes" },
  };
  let atual;

  function preparar() {
    const k = el("base").value;
    el("c_seus").hidden = k !== "seus";
    el("separar").disabled = k !== "pedido";
    if (k === "seus") {
      atual = null;
      const x = A.lerNumeros(el("valores").value);
      if (x.length < 5 || x.length > 200) throw new Error(`Informe de 5 a 200 valores. Você informou ${x.length}.`);
      const f = Math.max(...x) - Math.min(...x) || 1, p = 10 ** Math.floor(Math.log10(f / 8));
      atual = { x, larguras: [0.5, 1, 2, 5, 10, 20].map((m) => Number((m * p).toPrecision(6))), i: 2, un: "", nome: "Seus valores", casos: "valores" };
    } else atual = BASES[k];
    const r = el("largura");
    r.dataset.lista = atual.larguras.join(";");
    r.dataset.antes = atual.un;
    r.max = atual.larguras.length - 1;
    r.value = atual.i;
  }
  const casasDe = (v) => Math.min(4, (String(v).split(".")[1] || "").length);

  function desenhar() {
    if (!atual) preparar();
    const { x, un, nome, casos } = atual, L = A.daLista("largura"), ini = (A.valor("inicio") / 100) * L, c = A.classes(x, L, ini), casas = Math.max(casasDe(L), ini ? casasDe(ini) : 0);
    const f = (v) => un + br(v, casas), sep = el("separar").checked && !el("separar").disabled, n = x.length;
    const linhas = sep ? V.categorias.map((nomeCat, j) => [nomeCat, A.classes(x.filter((_, i) => V.categoria[i] === j), L, ini)]) : [[null, c]];
    const alt = sep ? 96 : 270, t = A.tela("fig", linhas.length * alt + 50, `Histograma de ${n} ${casos}, com ${c.length} classes de largura ${f(L)}${sep ? ", separado por categoria" : ""}.`);
    const X = A.escala(c[0].de, c[c.length - 1].ate, 48, t.w - 14);
    linhas.forEach(([cat, k], j) => {
      const base = (j + 1) * alt, max = Math.max(...k.map((v) => v.f)), Y = A.escala(0, max, base, base - alt + 26);
      A.eixoY(t, Y, 48, t.w - 14, 0, max, null, sep ? 2 : 5);
      A.histograma(t, k, X, Y, () => COR.marinho);
      t.texto(sep ? t.w - 14 : 4, base - alt + 14, cat || `Número de ${casos}`, { class: sep ? "forte" : "rotulo", "text-anchor": sep ? "end" : "start" });
    });
    const fim = linhas.length * alt;
    A.eixoX(t, X, fim, c[0].de, c[c.length - 1].ate, nome);

    const maior = c.reduce((a, b) => (b.f > a.f ? b : a));
    A.escrever("n_k", br(c.length, 0)); A.escrever("n_maior", `${f(maior.de)} a ${br(maior.ate, casas)}`);
    A.escrever("n_media", un + br(A.media(x), un ? 0 : 1)); A.escrever("n_md", un + br(A.mediana(x), un ? 0 : 1));
    A.frase("leitura", `Com classes de ${f(L)}, a mais cheia vai de **${f(maior.de)} a ${br(maior.ate, casas)}** e reúne **${A.pct(maior.f / n)}** dos ${casos}.`);
    A.escrever("leitura2", sep ? "Cada categoria tem o seu pico. O gráfico único misturava processos diferentes." : c.length <= 5 ? "São poucas classes: grupos diferentes podem estar escondidos na mesma barra." : c.length > 2 * Math.sqrt(n) ? "São classes demais para esta quantidade de casos: boa parte do sobe e desce é acaso." : "Compare com uma largura menor e uma maior. Se a história muda, investigue.");
    const st = A.sturges(n), fd = A.freedmanDiaconis(x);
    A.tex("eq", `\\text{Sturges: }1+\\log_2 ${br(n, 0)}\\approx ${st}\\text{ classes}\\\\[8pt] \\text{Freedman–Diaconis: }\\frac{2\\,IQR}{\\sqrt[3]{n}}\\approx ${A.num(fd, fd < 10 ? 1 : 0)}\\text{ de largura}`);
    A.escrever("regras", `As duas regras não concordam: a de Freedman–Diaconis daria ${fd > 0 ? br(Math.ceil((Math.max(...x) - Math.min(...x)) / fd), 0) : "infinitas"} classes. Sturges supõe forma parecida com a normal e costuma dar poucas classes quando há cauda longa.`);
  }

  ["base", "valores"].forEach((id) => el(id).addEventListener("input", () => { try { preparar(); } catch { atual = null; } }, true));
  A.laboratorio(desenhar, () => { atual = null; preparar(); });
})();
