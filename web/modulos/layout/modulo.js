(function () {
  "use strict";
  const A = window.ADD, { el, br, criar, COR } = A;
  // [nome, tipo, coluna, linha, largura, altura, está na tela]
  const B = (nome, tipo, c, l, w, h, tem = true) => ({ nome, tipo, c, l, w, h, tem });
  const RUIM = () => [B("Logotipo", "enfeite", 0, 0, 3, 3), B("Todos os pedidos", "tabela", 3, 0, 9, 3), B("Atraso por mês", "linha", 8, 3, 4, 3), B("Atraso por categoria", "barras", 0, 3, 5, 3), B("Atraso por cidade", "barras", 4, 3, 4, 3), B("Atraso por canal", "barras", 0, 6, 4, 2), B("Taxa de atraso e meta", "cartão", 9, 6, 3, 1), B("Relógio", "enfeite", 9, 7, 3, 1), B("Entregas da Rede Aroeira, 2025", "título", 4, 7, 5, 1), B("Canal ▾", "filtro", 4, 6, 2, 1), B("Período ▾", "filtro", 6, 6, 2, 1)];
  const BOM = () => [B("Logotipo", "enfeite", 0, 0, 3, 3, false), B("Todos os pedidos", "tabela", 0, 6, 12, 2), B("Atraso por mês", "linha", 0, 3, 8, 3), B("Atraso por categoria", "barras", 0, 3, 5, 3, false), B("Atraso por cidade", "barras", 4, 3, 4, 3, false), B("Atraso por canal", "barras", 8, 3, 4, 3), B("Taxa de atraso e meta", "cartão", 0, 1, 4, 2), B("Relógio", "enfeite", 9, 7, 3, 1, false), B("Entregas da Rede Aroeira, 2025", "título", 0, 0, 8, 1), B("Canal ▾", "filtro", 8, 0, 2, 1), B("Período ▾", "filtro", 10, 0, 2, 1)];
  const FUNDO = { cartão: COR.claro, linha: COR.gelo, barras: COR.gelo, tabela: "#F1F1F1", filtro: "#fff", título: COR.marinho, enfeite: "#F6DADA" }, LINHA = 44;
  let blocos;

  function escolher(i) {
    el("bloco").value = i;
    el("w").value = blocos[i].w; el("h").value = blocos[i].h; el("tem").checked = blocos[i].tem;
  }
  function carregar() {
    blocos = el("base").value === "ruim" ? RUIM() : BOM();
    el("bloco").replaceChildren(...blocos.map((b, i) => criar("option", { value: i }, b.nome)));
    escolher(0);
  }
  /* No celular, os blocos empilham na ordem de leitura: de cima para baixo, da esquerda para a direita. */
  function empilhar(lista) {
    let y = 0;
    return [...lista].sort((a, b) => a.l - b.l || a.c - b.c).map((b) => { const n = { ...b, c: 0, l: y, w: 12 }; y += b.h; return n; });
  }

  function desenhar() {
    const sel = Number(el("bloco").value), cel = el("celular").checked, vivos = blocos.filter((b) => b.tem), tela = cel ? empilhar(vivos) : vivos;
    const alto = Math.max(1, ...tela.map((b) => b.l + b.h)), extra = cel ? 0 : 1, t = A.tela("fig", (alto + extra) * LINHA, `Painel com ${vivos.length} blocos em uma grade de 12 colunas.`, true), larg = cel ? Math.min(300, t.w) : t.w, x0 = (t.w - larg) / 2, U = larg / 12;
    if (!cel) for (let i = 0; i < 12; i++) t.p("rect", { x: x0 + i * U + 2, y: 0, width: U - 4, height: (alto + extra) * LINHA, fill: "#F4F7FC" });
    const ordem = cel ? tela : [...tela].sort((a, b) => (a === blocos[sel]) - (b === blocos[sel])); // o escolhido fica por cima
    ordem.forEach((b) => {
      const i = blocos.findIndex((k) => k.nome === b.nome), marcado = i === sel && !cel, x = x0 + b.c * U + 3, y = b.l * LINHA + 3, w = b.w * U - 6, h = b.h * LINHA - 6;
      const g = t.p("g", {});
      g.append(criar("rect", { x, y, width: w, height: h, fill: FUNDO[b.tipo], "fill-opacity": 0.92, stroke: marcado ? COR.vermelho : COR.marinho, "stroke-width": marcado ? 3 : 1 }));
      const cabe = Math.max(3, Math.floor((w - 10) / 7.2)), palavras = b.nome.split(" "), linhas = [""];
      palavras.forEach((p) => { const k = linhas.length - 1; if ((linhas[k] + " " + p).trim().length <= cabe || !linhas[k]) linhas[k] = (linhas[k] + " " + p).trim(); else linhas.push(p); });
      const max = Math.max(1, Math.floor((h - 6) / 16)), mostra = linhas.slice(0, max).map((s, k) => (s.length > cabe || (k === max - 1 && linhas.length > max) ? s.slice(0, Math.max(1, cabe - 1)) + "…" : s));
      mostra.forEach((s, k) => g.append(criar("text", { x: x + 6, y: y + 17 + k * 16, class: b.tipo === "título" ? "branco" : "" }, s)));
      if (b.tipo === "enfeite" && max > linhas.length) g.append(criar("text", { x: x + 6, y: y + 17 + linhas.length * 16, class: "rotulo" }, "enfeite".slice(0, cabe)));
      if (cel) return;
      const por = (c, l) => { b.c = A.limitar(c, 0, 12 - Math.min(12, b.w)); b.l = A.limitar(l, 0, 14); escolher(i); atualizar(); };
      let dx = null;
      g.addEventListener("focus", () => { if (Number(el("bloco").value) !== i) { escolher(i); atualizar(); const n = t.svg.querySelector(`[data-chave="b${i}"]`); if (n) n.focus({ preventScroll: true }); } });
      A.arrastavel(g, {
        nome: b.nome, valor: b.l * 12 + b.c, texto: `coluna ${b.c + 1}, linha ${b.l + 1}, ${b.w} de largura por ${b.h} de altura`, min: 0, max: 179, chave: `b${i}`,
        mover: (px, py) => { if (!dx) dx = [px / U - b.c, py / LINHA - b.l]; por(Math.round(px / U - dx[0]), Math.round(py / LINHA - dx[1])); },
        tecla: (sx, sy) => por(b.c + sx, b.l - sy),
      });
    });

    const avisos = A.conferirTela(vivos.map((b) => ({ ...b, tipo: b.tipo })));
    vivos.filter((b) => b.tipo === "enfeite").forEach((b) => avisos.push(`“${b.nome}” não responde a nenhuma pergunta`));
    if (!vivos.some((b) => b.tipo === "cartão")) avisos.push("nenhum cartão responde “cumprimos o prazo?”");
    if (!vivos.some((b) => b.tipo === "linha")) avisos.push("nenhum gráfico responde “está melhorando?”");
    if (!vivos.some((b) => b.nome === "Atraso por canal")) avisos.push("nenhum bloco responde “onde agir?”");
    const maior = Math.max(0, ...vivos.filter((b) => b.tipo === "linha" || b.tipo === "barras").map((b) => b.w * b.h)), linha = vivos.find((b) => b.tipo === "linha");
    if (linha && linha.w * linha.h < maior) avisos.push("a tendência, pergunta principal, não é o maior gráfico");
    el("avisos").replaceChildren(...avisos.map((a) => criar("li", {}, a[0].toUpperCase() + a.slice(1) + ".")));
    ["w", "h", "bloco", "tem"].forEach((id) => { el(id).disabled = cel; });
    A.escrever("n_prob", br(avisos.length, 0)); A.escrever("n_bl", br(vivos.length, 0)); A.escrever("n_alt", br(cel ? alto : Math.max(0, ...vivos.map((b) => b.l + b.h)), 0));
    A.frase("leitura", avisos.length ? `**${avisos.length} ${avisos.length === 1 ? "problema" : "problemas"}** nesta tela.` : "**A tela responde às três perguntas** sem problema de grade. Agora mostre a alguém por cinco segundos.");
    A.escrever("leitura2", cel ? "Esta é a ordem de leitura no celular. O principal continua no alto?" : avisos.length ? "Retire o que não responde a uma pergunta antes de alinhar o resto." : "");
    const b = blocos[sel];
    A.tex("eq", `\\text{largura do bloco}=\\frac{${b.w}}{12}=${A.num((100 * b.w) / 12, 0)}\\%\\text{ da tela}`);
  }

  el("base").addEventListener("input", carregar, true);
  el("bloco").addEventListener("input", () => escolher(Number(el("bloco").value)), true);
  ["w", "h", "tem"].forEach((id) => el(id).addEventListener("input", () => {
    const b = blocos[Number(el("bloco").value)];
    b.w = A.valor("w"); b.h = A.valor("h"); b.tem = el("tem").checked;
    if (b.c + b.w > 12) b.c = 12 - b.w;
  }, true));
  const atualizar = A.laboratorio(desenhar, carregar);
})();
