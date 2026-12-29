(function () {
  "use strict";
  const A = window.ADD, { el, criar, br, pct, COR } = A;
  // Textos de cada base: o denominador precisa aparecer por extenso.
  const BASES = {
    canal: { linhas: A.DADOS.atraso_por_canal, sim: "Atrasou", nao: "No prazo", plural: "pedidos", evento: "atrasados", acao: "atrasaram", grupo: (g) => (g === "Loja" ? "da loja" : `do ${g.toLowerCase()}`) },
    nota: { linhas: A.DADOS.cancelamento_por_nota, sim: "Cancelou", nao: "Ficou", plural: "clientes", evento: "que cancelaram", acao: "cancelaram", grupo: (g) => `com ${g.toLowerCase()}` },
    sua: { linhas: [["Grupo A", 30, 70], ["Grupo B", 20, 180]], sim: "Sim", nao: "Não", plural: "casos", evento: "com “sim”", acao: "são “sim”", grupo: (g) => `do ${g}` },
  };
  let base, celulas;

  function montar() {
    base = BASES[el("base").value];
    celulas = [];
    const entrada = (i, j, v) => {
      const c = criar("input", { type: "number", min: 0, step: 1, value: v, "aria-label": `${base.linhas[i][0]}, ${j ? base.nao : base.sim}` });
      (celulas[i] = celulas[i] || [])[j] = c;
      return criar("td", { id: `c${i}${j}` }, c);
    };
    const corpo = base.linhas.map(([g, a, b], i) => criar("tr", {}, criar("th", { scope: "row" }, g), entrada(i, 0, a), entrada(i, 1, b), criar("td", { id: `t${i}` })));
    el("tabela").replaceChildren(
      criar("thead", {}, criar("tr", {}, criar("td"), ...[base.sim, base.nao, "Total"].map((t) => criar("th", { scope: "col" }, t)))),
      criar("tbody", {}, ...corpo, criar("tr", {}, criar("th", { scope: "row" }, "Total"), ...["s0", "s1", "s"].map((id) => criar("td", { id })))),
    );
    el("grupo").replaceChildren(...base.linhas.map(([g], i) => criar("option", { value: i }, g)));
  }

  function desenhar() {
    const g = Number(el("grupo").value), den = A.escolhido("den"), nome = base.grupo(base.linhas[g][0]);
    A.escrever("r_linha", `Só os ${base.plural} ${nome}`);
    A.escrever("r_coluna", `Só os ${base.plural} ${base.evento}`);
    A.escrever("r_total", `Todos os ${base.plural}`);
    const n = celulas.map((l) => l.map((c) => Number(c.value)));
    if (celulas.flat().some((c) => c.value === "") || n.flat().some((v) => !(v >= 0) || !Number.isInteger(v))) throw new Error("Use números inteiros, de zero para cima.");
    const linha = n.map((l) => l[0] + l[1]), col = [0, 1].map((j) => A.soma(n.map((l) => l[j]))), tudo = col[0] + col[1];
    linha.forEach((v, i) => A.escrever(`t${i}`, br(v, 0)));
    A.escrever("s0", br(col[0], 0)); A.escrever("s1", br(col[1], 0)); A.escrever("s", br(tudo, 0));

    const naBase = (i, j) => den === "total" || (den === "linha" ? i === g : j === 0);
    n.forEach((l, i) => l.forEach((_, j) => {
      el(`c${i}${j}`).style.background = i === g && j === 0 ? COR.marinho : naBase(i, j) ? COR.claro : "";
    }));
    const casos = n[g][0], bases = { linha: linha[g], coluna: col[0], total: tudo };
    const nomes = { linha: `Dos ${br(linha[g], 0)} ${base.plural} ${nome}`, coluna: `Dos ${br(col[0], 0)} ${base.plural} ${base.evento}`, total: `De todos os ${br(tudo, 0)} ${base.plural}` };
    const fim = { linha: `${br(casos, 0)} ${base.acao}`, coluna: `${br(casos, 0)} são ${nome}`, total: `${br(casos, 0)} são ${nome} e ${base.acao}` };

    // As três barras têm o mesmo comprimento: cada uma vale 100% da sua base.
    const t = A.tela("barras", 176, `As três bases, cada uma como 100%. ${Object.keys(bases).map((k) => `${nomes[k]}, ${fim[k]}: ${bases[k] ? pct(casos / bases[k]) : "sem casos"}`).join(". ")}`);
    Object.keys(bases).forEach((k, i) => {
      const y = 18 + i * 56, p = bases[k] ? casos / bases[k] : 0, w = t.w - 62;
      t.texto(0, y, nomes[k], { class: k === den ? "forte" : "rotulo" });
      t.p("rect", { x: 0, y: y + 7, width: w, height: 18, fill: k === den ? COR.claro : COR.gelo });
      t.p("rect", { x: 0, y: y + 7, width: w * p, height: 18, fill: k === den ? COR.marinho : COR.cinza });
      t.texto(w + 8, y + 21, bases[k] ? pct(p) : "–", { class: k === den ? "forte" : "rotulo" });
    });

    const p = A.condicional(casos, bases[den]);
    A.frase("leitura", `${nomes[den]}, ${fim[den]}: **${pct(p)}**.`);
    A.escrever("leitura2", {
      linha: "Mede a falha dentro do grupo. Serve para decidir se o processo dele precisa mudar.",
      coluna: "Mede a composição do problema. Serve para dividir o trabalho de quem atende esses casos.",
      total: "É a proporção conjunta: as duas coisas ao mesmo tempo, sobre todos.",
    }[den]);
    const F = { linha: "P(\\text{evento}\\mid\\text{grupo})", coluna: "P(\\text{grupo}\\mid\\text{evento})", total: "P(\\text{grupo}\\cap\\text{evento})" };
    A.tex("eq", `${F[den]}=\\frac{${br(casos, 0)}}{${br(bases[den], 0)}}=${A.num(100 * p)}\\%`);
    if (linha[g] && tudo) {
      const r = casos / linha[g], geral = col[0] / tudo;
      A.frase("indep", `No grupo escolhido, a taxa é **${pct(r)}**. No total, ${pct(geral)}. ${geral ? `É ${br(r / geral, 2)} vez${r / geral >= 2 ? "es" : ""} a taxa geral.` : ""}`);
    }
  }

  el("base").addEventListener("change", () => { montar(); atualizar(); });
  el("tabela").addEventListener("input", () => atualizar());
  const atualizar = A.laboratorio(desenhar, montar);
})();
