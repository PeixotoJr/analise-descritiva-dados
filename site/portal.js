(function () {
  "use strict";
  document.documentElement.classList.add("com-js");

  const botao = document.getElementById("menu"), menu = document.getElementById("lista-menu");
  const abrir = (sim) => { menu.classList.toggle("aberto", sim); botao.setAttribute("aria-expanded", String(sim)); };
  botao.addEventListener("click", () => abrir(botao.getAttribute("aria-expanded") !== "true"));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && botao.getAttribute("aria-expanded") === "true") { abrir(false); botao.focus(); } });

  if (window.katex) {
    document.querySelectorAll(".tex").forEach((e) => window.katex.render(e.textContent, e, { displayMode: e.classList.contains("bloco"), throwOnError: false, strict: false }));
    // Fórmula larga demais para a tela: reduz até 75%; se ainda assim não couber, rola e aceita o teclado.
    const ajustar = () => document.querySelectorAll(".tex.bloco").forEach((e) => {
      e.style.fontSize = ""; e.removeAttribute("tabindex");
      if (e.scrollWidth > e.clientWidth) e.style.fontSize = `${Math.max(75, Math.floor((97 * e.clientWidth) / e.scrollWidth))}%`;
      if (e.scrollWidth > e.clientWidth) e.tabIndex = 0;
    });
    document.fonts.ready.then(ajustar);
    window.addEventListener("resize", ajustar);
  }

  const busca = document.getElementById("q");
  if (!busca) return;
  const simples = (s) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
  const aulas = [...document.querySelectorAll("[data-busca]")].map((e) => [e, simples(e.dataset.busca)]), aviso = document.getElementById("achados");
  busca.closest(".busca").hidden = false;
  busca.addEventListener("input", () => {
    const termos = simples(busca.value).split(/\s+/).filter(Boolean);
    let n = 0;
    aulas.forEach(([e, t]) => { const ok = termos.every((x) => t.includes(x)); e.hidden = !ok; n += ok; });
    document.querySelectorAll(".grupo").forEach((g) => { g.hidden = !g.querySelector("[data-busca]:not([hidden])"); });
    aviso.textContent = !termos.length ? "" : n === 0 ? "Nenhuma aula com esse assunto. Tente uma palavra mais geral." : n === 1 ? "1 aula encontrada." : `${n} aulas encontradas.`;
  });
})();
