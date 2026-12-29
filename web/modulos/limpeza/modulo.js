(function () {
  "use strict";
  const A = window.ADD, { el, criar, br, COR } = A, B = A.BRUTO, SINONIMOS = { app: "aplicativo" };
  const COLUNAS = ["id_pedido", "data", "id_cliente", "categoria", "canal", "quantidade", "preco_unitario", "valor_total", "prazo_entrega_dias", "atrasou"];
  const ler = (c, i) => (Array.isArray(B[c]) ? B[c][i] : B[c].nomes[B[c].codigos[i]]);

  // Uma linha por registro, com a marca de repetição idêntica (a primeira ocorrência fica).
  const vistas = new Set();
  const BASE = Array.from({ length: B.linhas }, (_, i) => {
    const r = Object.fromEntries(COLUNAS.map((c) => [c, ler(c, i)])), chave = JSON.stringify(COLUNAS.map((c) => r[c]));
    r.repetida = vistas.has(chave);
    vistas.add(chave);
    return r;
  });
  const primeira = (f) => BASE.findIndex(f), limpa = (r) => !r.repetida && r.valor_total !== null && r.prazo_entrega_dias !== null && r.quantidade > 0;
  const rep = primeira((r) => r.repetida), esperado = (r) => Math.abs(r.quantidade) * r.preco_unitario;
  const AMOSTRA = [
    primeira((r) => r.id_pedido === BASE[rep].id_pedido), rep, primeira((r) => limpa(r) && r.canal === "LOJA"), primeira((r) => limpa(r) && r.canal === " site"),
    primeira((r) => r.canal === "app" && r.prazo_entrega_dias === null), primeira((r) => r.quantidade < 0), primeira((r) => r.valor_total > 2 * esperado(r)), primeira((r) => r.valor_total === null),
  ];

  function tratar({ dup, graf, tot, prazo }) {
    const canal = (c) => { const k = c.trim().toLowerCase(); return SINONIMOS[k] || k; };
    const d = BASE.map((r, i) => ({ ...r, i })).filter((r) => !(dup && r.repetida));
    d.forEach((r) => {
      if (graf) r.canal = canal(r.canal);
      if (tot) { r.quantidade = Math.abs(r.quantidade); r.valor_total = Math.round(r.quantidade * r.preco_unitario * 100 + 1e-7) / 100; }
    });
    const med = (l) => A.mediana(l.map((r) => r.prazo_entrega_dias).filter((v) => v !== null)), grupos = {};
    if (prazo === "canal") d.forEach((r) => (grupos[r.canal] = grupos[r.canal] || []).push(r));
    const valor = prazo === "zero" ? () => 0 : prazo === "geral" ? ((m) => () => m)(med(d)) : prazo === "canal" ? ((m) => (r) => m[r.canal])(Object.fromEntries(Object.entries(grupos).map(([k, l]) => [k, med(l)]))) : null;
    if (valor) d.forEach((r) => { if (r.prazo_entrega_dias === null) { r.prazo_entrega_dias = valor(r); r.estimado = true; } });
    return d;
  }

  function desenhar() {
    const op = { dup: el("dup").checked, graf: el("graf").checked, tot: el("tot").checked, prazo: el("prazo").value }, d = tratar(op);
    const com = (c, f = () => true) => d.filter(f).map((r) => r[c]).filter((v) => v !== null), v = com("valor_total"), C = B.correta;
    const loja = d.filter((r) => r.canal === (op.graf ? "loja" : "Loja")).length, app = com("prazo_entrega_dias", (r) => r.canal === (op.graf ? "aplicativo" : "Aplicativo"));
    const ind = [
      ["Pedidos", d.length, C.linhas, 0], ["Pedidos na loja", loja, C.loja, 0], ["Receita (R$ mil)", A.soma(v) / 1000, C.receita / 1000, 0],
      ["Valor médio (R$)", A.media(v), C.media, 2], ["Prazo do aplicativo (dias)", A.media(app), C.prazo_aplicativo, 2],
    ];
    el("ind").replaceChildren(...ind.map(([nome, calc, certo, casas], k) => {
      const e = calc / certo - 1, igual = Math.abs(e) < 0.0005;
      return criar("tr", { id: `ind${k}` }, criar("th", { scope: "row" }, nome), criar("td", {}, br(calc, casas)), criar("td", {}, br(certo, casas)),
        criar("td", { style: igual ? `color:${COR.verde};font-weight:600` : Math.abs(e) >= 0.05 ? `color:${COR.vermelho};font-weight:600` : null }, igual ? "✓ nenhum" : `${e > 0 ? "+" : ""}${A.pct(e)}`));
    }));

    const por = new Map(d.map((r) => [r.i, r]));
    el("linhas").replaceChildren(...AMOSTRA.map((i) => {
      const antes = BASE[i], r = por.get(i), saiu = !r, q = r || antes, mostra = (x, casas) => (x === null ? "vazio" : typeof x === "string" ? x.replace(/^ /, "␣") : br(x, casas));
      const cel = (c, casas) => criar("td", { style: r && r[c] !== antes[c] ? `background:${COR.claro};font-weight:600` : null }, mostra(q[c], casas));
      return criar("tr", { style: saiu ? `text-decoration:line-through;color:${COR.cinza}` : null }, criar("th", { scope: "row" }, String(antes.id_pedido)), cel("canal"), cel("quantidade", 0), cel("preco_unitario", 2), cel("valor_total", 2), cel("prazo_entrega_dias", 0));
    }));

    const errados = ind.filter(([, a, c]) => Math.abs(a / c - 1) >= 0.0005), pior = [...errados].sort((a, b) => Math.abs(b[1] / b[2] - 1) - Math.abs(a[1] / a[2] - 1))[0];
    A.frase("leitura", errados.length ? `**${errados.length} de 5** indicadores ${errados.length === 1 ? "ainda está errado" : "ainda estão errados"}. ${errados.length === 1 ? "Falta" : "O pior é"} “${pior[0]}”, com ${pior[1] > pior[2] ? "+" : ""}${A.pct(pior[1] / pior[2] - 1)}.` : "Os cinco indicadores estão certos.");
    const est = d.filter((r) => r.estimado).length;
    A.escrever("leitura2", est ? `${br(est, 0)} prazos são estimativas suas, não medidas.` : errados.length === 1 && pior[0].startsWith("Prazo") ? "O prazo do aplicativo não volta exato: os valores ausentes se perderam." : "");
    A.tex("eq", `\\text{valor médio}=\\frac{\\text{receita}}{\\text{pedidos com valor}}\\\\[8pt] \\text{valor médio}=\\frac{${br(A.soma(v), 2).replace(",", "{,}")}}{${br(v.length, 0)}}=${A.num(A.media(v), 2)}`);
    A.escrever("ordem", op.prazo === "canal" && !op.graf ? "Você preencheu pela mediana do canal sem padronizar os nomes. “app” e “Aplicativo” viraram grupos separados, cada um com a sua mediana." : "Padronize o canal antes de calcular a mediana por canal. Corrija o sinal da quantidade antes de recalcular o total.");
  }

  A.laboratorio(desenhar);
})();
