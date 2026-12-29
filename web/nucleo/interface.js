/* Peças de tela comuns aos laboratórios: controles, gráficos em SVG, arraste e equações. */
(function () {
  "use strict";
  const ADD = (window.ADD = window.ADD || {});
  const SVG = "http://www.w3.org/2000/svg";
  const DO_SVG = new Set(["svg", "g", "path", "line", "rect", "circle", "text", "polyline"]);

  ADD.COR = { marinho: "#132190", anil: "#004AF7", claro: "#87B7FE", gelo: "#E4F2FE", vermelho: "#D70000", verde: "#007A33", cinza: "#5B6280", linha: "#C9D3E6", tinta: "#1B2140" };
  ADD.el = (id) => document.getElementById(id);

  ADD.criar = function (tag, atributos = {}, ...filhos) {
    const e = DO_SVG.has(tag) ? document.createElementNS(SVG, tag) : document.createElement(tag);
    for (const [k, v] of Object.entries(atributos)) {
      if (v !== null && v !== undefined && v !== false) e.setAttribute(k, v === true ? "" : v);
    }
    e.append(...filhos.filter((f) => f !== null && f !== undefined));
    return e;
  };

  ADD.valor = (id) => Number(ADD.el(id).value.toString().replace(",", "."));
  ADD.daLista = (id) => Number(ADD.el(id).dataset.lista.split(";")[ADD.valor(id)]); // controle que percorre valores fixos
  ADD.escolhido = (nome) => document.querySelector(`input[name="${nome}"]:checked`).value;
  ADD.escrever = (id, texto) => { const e = ADD.el(id); if (e.textContent !== texto) e.textContent = texto; };

  /* Frase com trechos em destaque: **assim**. Sem innerHTML, porque o texto pode conter o que o aluno digitou. */
  ADD.frase = function (id, texto) {
    const partes = texto.split("**").map((t, i) => (i % 2 ? ADD.criar("strong", {}, t) : t));
    ADD.el(id).replaceChildren(...partes);
  };

  ADD.tex = function (id, formula) {
    const e = ADD.el(id);
    e.style.fontSize = "";
    window.katex.render(formula, e, { displayMode: true, throwOnError: false, output: "htmlAndMathml" });
    if (e.scrollWidth > e.clientWidth) e.style.fontSize = `${Math.max(0.7, (0.97 * e.clientWidth) / e.scrollWidth)}em`; // cabe no celular
  };
  ADD.num = (v, casas = 1) => ADD.br(v, casas).replace(",", "{,}").replace("−", "-"); // número dentro de equação

  /* Tabela mais larga que a tela, comum com letras largas no celular: reduz letra e espaço até caber, no máximo a 70%. */
  ADD.caber = function (caixa) {
    const t = caixa.querySelector("table");
    if (!t) return;
    t.style.fontSize = ""; t.style.setProperty("--aperto", 1);
    const normal = parseFloat(getComputedStyle(t).fontSize);
    for (let k = 0.95; caixa.scrollWidth > caixa.clientWidth + 1 && k > 0.69; k -= 0.05) {
      t.style.fontSize = `${normal * k}px`; t.style.setProperty("--aperto", k * k);
    }
  };

  /* Redesenha a cada mudança de controle, de largura da tela e ao reiniciar. */
  ADD.laboratorio = function (desenhar, aoReiniciar) {
    const f = ADD.el("controles");
    const atualizar = () => {
      f.querySelectorAll("input[type=range]").forEach((r) => {
        const o = f.querySelector(`output[for="${r.id}"]`);
        if (o) {
          o.textContent = (r.dataset.antes || "") + (r.dataset.lista ? ADD.br(ADD.daLista(r.id), 0) : ADD.br(Number(r.value), (r.step.split(".")[1] || "").length)) + (r.dataset.unidade || "");
          r.setAttribute("aria-valuetext", o.textContent);
        }
      });
      ADD.erro("");
      try { desenhar(); } catch (e) { ADD.erro(e.message); }
      document.querySelectorAll(".rolar").forEach(ADD.caber);
    };
    f.addEventListener("submit", (e) => e.preventDefault());
    f.addEventListener("input", atualizar);
    f.addEventListener("reset", () => setTimeout(() => { if (aoReiniciar) aoReiniciar(); atualizar(); }));
    let largura = 0;
    new ResizeObserver(([r]) => {
      if (Math.abs(r.contentRect.width - largura) > 1) { largura = r.contentRect.width; atualizar(); }
    }).observe(document.querySelector(".figura"));
    if (aoReiniciar) aoReiniciar();
    atualizar();
    return atualizar;
  };

  ADD.erro = function (texto) {
    const e = ADD.el("erro");
    e.textContent = texto;
    e.hidden = !texto;
  };

  /* Prepara o SVG na largura real, para o texto não encolher no celular. */
  ADD.tela = function (id, altura, descricao, interativo = false) {
    const s = ADD.el(id), w = Math.max(260, Math.floor(s.parentElement.clientWidth));
    s.setAttribute("viewBox", `0 0 ${w} ${altura}`);
    s.setAttribute("height", altura);
    s.setAttribute("role", interativo ? "group" : "img");
    s.setAttribute("aria-label", descricao);
    s.replaceChildren();
    const p = (tag, a, ...f) => { const e = ADD.criar(tag, a, ...f); s.append(e); return e; };
    return { svg: s, w, h: altura, p, texto: (x, y, t, a = {}) => p("text", { x, y, ...a }, t) };
  };

  ADD.escala = (a, b, c, d) => {
    const f = (v) => c + ((v - a) / (b - a)) * (d - c);
    f.inversa = (v) => a + ((v - c) / (d - c)) * (b - a);
    return f;
  };

  /* Marcas em números redondos entre a e b. */
  ADD.marcas = function (a, b, n = 5) {
    const bruto = (b - a) / n, pot = 10 ** Math.floor(Math.log10(bruto));
    const passo = [1, 2, 2.5, 5, 10].map((m) => m * pot).find((m) => m >= bruto * 0.999), r = [];
    for (let v = Math.ceil(a / passo - 1e-9) * passo; v <= b + passo * 1e-9; v += passo) r.push(Number(v.toPrecision(10)));
    r.casas = Math.max(0, Math.min(3, (String(Number(passo.toPrecision(6))).split(".")[1] || "").length));
    return r;
  };

  ADD.eixoX = function (t, x, y, a, b, rotulo, n) {
    t.p("line", { x1: x(a), x2: x(b), y1: y, y2: y, stroke: ADD.COR.cinza });
    const m = ADD.marcas(a, b, n || Math.max(3, Math.floor(t.w / 90)));
    m.forEach((v) => {
      t.p("line", { x1: x(v), x2: x(v), y1: y, y2: y + 5, stroke: ADD.COR.cinza });
      t.texto(x(v), y + 19, ADD.br(v, m.casas), { "text-anchor": "middle" });
    });
    if (rotulo) t.texto((x(a) + x(b)) / 2, y + 38, rotulo, { "text-anchor": "middle", class: "rotulo" });
  };

  ADD.eixoY = function (t, y, x0, x1, a, b, rotulo, n = 5) {
    const m = ADD.marcas(a, b, n);
    m.forEach((v) => {
      t.p("line", { x1: x0, x2: x1, y1: y(v), y2: y(v), stroke: ADD.COR.linha });
      t.texto(x0 - 6, y(v) + 4, ADD.br(v, m.casas), { "text-anchor": "end" });
    });
    if (rotulo) t.texto(4, 14, rotulo, { class: "rotulo" });
  };

  /* Torna um elemento arrastável por mouse, toque e setas do teclado.
     mover(dx, dy) recebe a posição do ponteiro no SVG; tecla(sx, sy) recebe -1, 0 ou 1. */
  ADD.arrastavel = function (elemento, { nome, valor, texto, min, max, mover, tecla, chave }) {
    const svg = elemento.ownerSVGElement;
    const a = { tabindex: 0, role: "slider", "aria-label": nome, "aria-valuenow": valor, "aria-valuetext": texto, "aria-valuemin": min, "aria-valuemax": max, "data-chave": chave, class: "arrastavel" };
    Object.entries(a).forEach(([k, v]) => elemento.setAttribute(k, v));
    const refocar = () => { const n = svg.querySelector(`[data-chave="${chave}"]`); if (n) n.focus({ preventScroll: true }); };
    elemento.addEventListener("pointerdown", (e) => {
      e.preventDefault();
      const seguir = (ev) => {
        const r = svg.getBoundingClientRect(), k = svg.viewBox.baseVal.width / r.width;
        mover((ev.clientX - r.left) * k, (ev.clientY - r.top) * k);
      };
      const soltar = () => {
        window.removeEventListener("pointermove", seguir);
        window.removeEventListener("pointerup", soltar);
        window.removeEventListener("pointercancel", soltar);
        refocar();
      };
      window.addEventListener("pointermove", seguir);
      window.addEventListener("pointerup", soltar);
      window.addEventListener("pointercancel", soltar);
    });
    elemento.addEventListener("keydown", (e) => {
      const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] }[e.key];
      if (!d) return;
      e.preventDefault();
      tecla(...d);
      refocar();
    });
  };

  /* Barras coladas de um histograma. cor(classe) escolhe o preenchimento. */
  ADD.histograma = function (t, classes, X, Y, cor) {
    const vao = Math.abs(X(classes[0].ate) - X(classes[0].de)) > 4 ? 1 : 0;
    classes.forEach((c) => {
      if (c.f) t.p("rect", { x: X(c.de) + vao / 2, y: Y(c.f), width: Math.max(0.5, X(c.ate) - X(c.de) - vao), height: Y(0) - Y(c.f), fill: cor(c) });
    });
  };

  const limitar = (v, a, b) => Math.min(b, Math.max(a, v));
  ADD.limitar = limitar;
})();
