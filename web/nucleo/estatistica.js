/* Contas dos laboratórios web. Sem interface: roda no navegador (window.ADD) e no Node.
   Cada função é comparada com o pacote Python em tests/web/test_nucleo.py. */
(function (raiz) {
  "use strict";

  function numeros(x, minimo = 1) {
    if (!Array.isArray(x) || x.some((v) => typeof v !== "number" || !Number.isFinite(v))) throw new Error("Use só números.");
    if (x.length < minimo) throw new Error(`São necessários ao menos ${minimo} valores.`);
    return x;
  }
  const ordenar = (x) => [...x].sort((a, b) => a - b);
  const soma = (x) => x.reduce((a, b) => a + b, 0);
  const media = (x) => soma(numeros(x)) / x.length;

  function mediana(x) {
    const s = ordenar(numeros(x)), m = s.length >> 1;
    return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
  }

  /* "metades": medianas das metades, sem o valor central quando n é ímpar. "interpolacao": o padrão do pandas. */
  function quartis(x, metodo = "metades") {
    const s = ordenar(numeros(x, 2)), n = s.length;
    if (metodo === "metades") {
      const m = n >> 1;
      return [mediana(s.slice(0, m)), mediana(s), mediana(s.slice(n - m))];
    }
    if (metodo !== "interpolacao") throw new Error("Método desconhecido.");
    return [0.25, 0.5, 0.75].map((p) => {
      const i = p * (n - 1), k = Math.floor(i);
      return k + 1 < n ? s[k] + (i - k) * (s[k + 1] - s[k]) : s[k];
    });
  }

  function cercas(x, k = 1.5, metodo = "metades") {
    const [q1, , q3] = quartis(x, metodo);
    return [q1 - k * (q3 - q1), q3 + k * (q3 - q1)];
  }

  function desvio(x) {
    const m = media(numeros(x, 2));
    return Math.sqrt(soma(x.map((v) => (v - m) ** 2)) / (x.length - 1));
  }

  function escoresZ(x) {
    const m = media(x), s = desvio(x);
    if (s === 0) throw new Error("Todos os valores são iguais: o escore z não está definido.");
    return x.map((v) => (v - m) / s);
  }

  function somas(x, y) {
    numeros(x, 2); numeros(y, 2);
    if (x.length !== y.length) throw new Error("x e y têm tamanhos diferentes.");
    const mx = media(x), my = media(y);
    return {
      mx, my,
      sxy: soma(x.map((v, i) => (v - mx) * (y[i] - my))),
      sxx: soma(x.map((v) => (v - mx) ** 2)),
      syy: soma(y.map((v) => (v - my) ** 2)),
    };
  }

  function correlacao(x, y) {
    const { sxy, sxx, syy } = somas(x, y);
    if (sxx === 0 || syy === 0) throw new Error("Uma das variáveis não varia: a correlação não está definida.");
    return sxy / Math.sqrt(sxx * syy);
  }

  const somaQuadrados = (x, y, b0, b1) => soma(x.map((v, i) => (y[i] - b0 - b1 * v) ** 2));

  function minimosQuadrados(x, y) {
    const { mx, my, sxy, sxx } = somas(x, y);
    if (sxx === 0) throw new Error("x não varia: não há reta única.");
    const b1 = sxy / sxx, b0 = my - b1 * mx;
    return { b0, b1, sq: somaQuadrados(x, y, b0, b1) };
  }

  /* Valores mais frequentes. Sem repetição, a lista fica vazia. */
  function modas(x) {
    const vezes = new Map();
    numeros(x).forEach((v) => vezes.set(v, (vezes.get(v) || 0) + 1));
    const maior = Math.max(...vezes.values());
    return maior > 1 ? ordenar([...vezes].filter(([, n]) => n === maior).map(([v]) => v)) : [];
  }

  /* Assimetria e excesso de curtose com a correção de amostra usada por pandas e Excel. A normal tem zero nas duas. */
  function forma(x) {
    numeros(x, 4);
    const n = x.length, z = escoresZ(x), s3 = soma(z.map((v) => v ** 3)), s4 = soma(z.map((v) => v ** 4));
    return {
      assimetria: (n / ((n - 1) * (n - 2))) * s3,
      curtose: ((n * (n + 1)) / ((n - 1) * (n - 2) * (n - 3))) * s4 - (3 * (n - 1) ** 2) / ((n - 2) * (n - 3)),
    };
  }

  /* Classes de mesma largura. Cada uma inclui o limite inferior e exclui o superior. */
  function classes(x, largura, inicio) {
    if (!(largura > 0)) throw new Error("A largura da classe deve ser positiva.");
    const i = numeros(x).map((v) => Math.floor((v - inicio) / largura + 1e-9)), primeira = Math.min(...i), k = Math.max(...i) - primeira + 1;
    if (k > 2000) throw new Error("São classes demais. Use uma largura maior.");
    const r = Array.from({ length: k }, (_, j) => ({ de: inicio + (primeira + j) * largura, ate: inicio + (primeira + j + 1) * largura, f: 0 }));
    i.forEach((j) => { r[j - primeira].f++; });
    return r;
  }
  const sturges = (n) => Math.ceil(1 + Math.log2(n));
  function freedmanDiaconis(x) {
    const [q1, , q3] = quartis(x, "interpolacao");
    return (2 * (q3 - q1)) / Math.cbrt(x.length);
  }

  /* Distribuição t: P(T <= t) pela beta incompleta (fração contínua de Lentz) e o valor crítico por bisseção. */
  function lnGama(v) {
    const c = [76.18009172947146, -86.50532032941678, 24.01409824083091, -1.231739572450155, 0.001208650973866179, -0.000005395239384953];
    let s = 1.000000000190015, y = v;
    c.forEach((k) => { s += k / ++y; });
    return Math.log((2.5066282746310007 * s) / v) - (v + 5.5) + (v + 0.5) * Math.log(v + 5.5);
  }
  function betaIncompleta(a, b, x) {
    if (x <= 0) return 0;
    if (x >= 1) return 1;
    if (x > (a + 1) / (a + b + 2)) return 1 - betaIncompleta(b, a, 1 - x);
    const seguro = (v) => (Math.abs(v) < 1e-300 ? 1e-300 : v);
    let c = 1, d = 1 / seguro(1 - ((a + b) * x) / (a + 1)), h = d;
    for (let m = 1; m <= 300; m++) {
      let k = (m * (b - m) * x) / ((a + 2 * m - 1) * (a + 2 * m));
      d = 1 / seguro(1 + k * d); c = seguro(1 + k / c); h *= d * c;
      k = (-(a + m) * (a + b + m) * x) / ((a + 2 * m) * (a + 2 * m + 1));
      d = 1 / seguro(1 + k * d); c = seguro(1 + k / c);
      const passo = d * c;
      h *= passo;
      if (Math.abs(passo - 1) < 1e-14) break;
    }
    return (Math.exp(lnGama(a + b) - lnGama(a) - lnGama(b) + a * Math.log(x) + b * Math.log(1 - x)) * h) / a;
  }
  /* Área das duas caudas além de |t|: é o valor-p bilateral. */
  const caudasT = (t, gl) => betaIncompleta(gl / 2, 0.5, gl / (gl + t * t));
  function tCritico(confianca, gl) {
    if (!(confianca > 0 && confianca < 1) || !(gl >= 1)) throw new Error("Confiança entre 0 e 1 e ao menos 1 grau de liberdade.");
    let a = 0, b = 1e4;
    for (let i = 0; i < 200; i++) { const m = (a + b) / 2; if (caudasT(m, gl) > 1 - confianca) a = m; else b = m; }
    return (a + b) / 2;
  }

  /* Reta com incerteza: erro típico, erro-padrão da inclinação, intervalo e valor-p. */
  function inferencia(x, y, confianca = 0.95) {
    if (x.length < 3) throw new Error("São necessários ao menos 3 pares.");
    const r = minimosQuadrados(x, y), { sxx, syy } = somas(x, y), gl = x.length - 2, se = Math.sqrt(r.sq / gl), ep = se / Math.sqrt(sxx), margem = tCritico(confianca, gl) * ep;
    return { ...r, r2: syy === 0 ? null : 1 - r.sq / syy, se, ep, de: r.b1 - margem, ate: r.b1 + margem, p: ep === 0 ? null : caudasT(r.b1 / ep, gl) };
  }

  const sigmoide = (z) => 1 / (1 + Math.exp(-z));
  function chance(p) {
    if (!(p > 0 && p < 1)) throw new Error("A chance exige probabilidade entre 0 e 1, sem os extremos.");
    return p / (1 - p);
  }

  /* P(evento | condição) a partir de contagens. */
  function condicional(casos, base) {
    if (!(casos >= 0) || casos > base) throw new Error("Os casos devem estar entre zero e a base.");
    if (base === 0) throw new Error("Nenhum caso atende à condição: a probabilidade não está definida.");
    return casos / base;
  }

  function bayes(prevalencia, sensibilidade, falsoPositivo) {
    if ([prevalencia, sensibilidade, falsoPositivo].some((p) => !(p >= 0 && p <= 1))) throw new Error("Probabilidades ficam entre 0 e 1.");
    const vp = prevalencia * sensibilidade, fp = (1 - prevalencia) * falsoPositivo;
    if (vp + fp === 0) throw new Error("O teste nunca dá positivo: a probabilidade não está definida.");
    return vp / (vp + fp);
  }

  function confusao(p, y, corte) {
    const r = { vp: 0, fp: 0, fn: 0, vn: 0 };
    p.forEach((v, i) => { r[v >= corte ? (y[i] ? "vp" : "fp") : y[i] ? "fn" : "vn"]++; });
    return r;
  }

  /* Medidas sem casos no denominador ficam null, e não zero. */
  function medidas({ vp, fp, fn, vn }) {
    const d = (a, b) => (b ? a / b : null);
    return { acuracia: d(vp + vn, vp + fp + fn + vn), precisao: d(vp, vp + fp), sensibilidade: d(vp, vp + fn), especificidade: d(vn, vn + fp) };
  }

  /* Ganho da ação sobre os apontados: quem sairia é mantido na fração "reducao". */
  const ganho = ({ vp, fp }, custo, valor, reducao) => reducao * valor * vp - custo * (vp + fp);

  /* Quantas vezes a variação desenhada em barras é maior que a real. */
  function distorcao(v1, inicio) {
    if (!(inicio < v1)) throw new Error("O eixo precisa começar abaixo do primeiro valor.");
    return v1 / (v1 - inicio);
  }

  /* Intervalo de Wilson para uma proporção: funciona com poucos casos. */
  function wilson(casos, base, z = 1.959964) {
    if (!(base > 0) || !(casos >= 0 && casos <= base)) throw new Error("É preciso ter base positiva e casos entre 0 e a base.");
    const p = casos / base, d = 1 + (z * z) / base, c = (p + (z * z) / (2 * base)) / d, h = (z * Math.sqrt((p * (1 - p)) / base + (z * z) / (4 * base * base))) / d;
    return [Math.max(0, c - h), Math.min(1, c + h)];
  }

  /* Cor: luminância e contraste da WCAG 2.1. */
  function rgbLinear(cor) {
    if (!/^#[0-9a-f]{6}$/i.test(cor)) throw new Error("Escreva a cor no formato #RRGGBB, como #132190.");
    return [1, 3, 5].map((i) => parseInt(cor.slice(i, i + 2), 16) / 255).map((c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
  }
  const luminancia = (cor) => { const [r, g, b] = rgbLinear(cor); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  function contraste(a, b) {
    const [x, y] = [luminancia(a), luminancia(b)];
    return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05);
  }

  /* Simulação aproximada de daltonismo: Machado, Oliveira e Fernandes (2009), em RGB linear. */
  const VISAO = {
    deuteranopia: [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.01182, 0.04294, 0.968881]],
    protanopia: [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]],
  };
  function simularVisao(cor, visao) {
    const c = rgbLinear(cor);
    if (visao === "tipica") return cor.toUpperCase();
    const v = visao === "cinza" ? Array(3).fill(luminancia(cor)) : VISAO[visao].map((l) => l.reduce((s, k, i) => s + k * c[i], 0));
    return "#" + v.map((x) => Math.min(1, Math.max(0, x))).map((x) => Math.round(255 * (x <= 0.0031308 ? 12.92 * x : 1.055 * x ** (1 / 2.4) - 0.055)).toString(16).padStart(2, "0").toUpperCase()).join("");
  }

  /* Distância entre duas cores no espaço CIELAB (delta E de 1976). Perto de zero, parecem iguais. */
  function lab(cor) {
    const [r, g, b] = rgbLinear(cor), f = (t) => (t > (6 / 29) ** 3 ? Math.cbrt(t) : t / (3 * (6 / 29) ** 2) + 4 / 29);
    const x = f((0.4124564 * r + 0.3575761 * g + 0.1804375 * b) / 0.95047), y = f(0.2126729 * r + 0.7151522 * g + 0.072175 * b), z = f((0.0193339 * r + 0.119192 * g + 0.9503041 * b) / 1.08883);
    return [116 * y - 16, 500 * (x - y), 200 * (y - z)];
  }
  const distanciaCor = (a, b) => { const [p, q] = [lab(a), lab(b)]; return Math.hypot(...p.map((v, i) => v - q[i])); };

  /* Conferência de uma tela na grade de 12 colunas. Bloco: { nome, tipo, c, l, w, h }. */
  function conferirTela(blocos) {
    const ocupado = new Map(), avisos = new Set(), conta = (...t) => blocos.filter((b) => t.includes(b.tipo)).length, linhas = (...t) => blocos.filter((b) => t.includes(b.tipo)).map((b) => b.l);
    blocos.forEach(({ nome, c, l, w, h }) => {
      if (c < 0 || w < 1 || c + w > 12) avisos.add(`“${nome}” sai da grade de 12 colunas`);
      for (let x = c; x < c + w; x++) for (let y = l; y < l + h; y++) {
        const k = `${x},${y}`;
        if (ocupado.has(k) && ocupado.get(k) !== nome) avisos.add(`“${nome}” cobre “${ocupado.get(k)}”`);
        ocupado.set(k, nome);
      }
    });
    if (conta("cartão") > 5) avisos.add("mais de 5 cartões");
    if (conta("linha", "barras") > 3) avisos.add("mais de 3 gráficos");
    if (conta("filtro") > 4) avisos.add("mais de 4 filtros");
    if (!conta("título")) avisos.add("falta o título com o escopo");
    const topoC = linhas("cartão"), topoG = linhas("linha", "barras");
    if (topoC.length && topoG.length && Math.min(...topoC) > Math.min(...topoG)) avisos.add("os cartões estão abaixo dos gráficos");
    return [...avisos];
  }

  /* Sorteio com semente: a mesma semente repete a mesma sequência. */
  function sorteador(semente) {
    let a = semente >>> 0;
    const uniforme = () => {
      a = (a + 0x6d2b79f5) >>> 0;
      let t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
    const normal = () => Math.sqrt(-2 * Math.log(1 - uniforme())) * Math.cos(2 * Math.PI * uniforme());
    return { uniforme, normal };
  }

  /* Número em português: vírgula decimal, ponto de milhar, metade para cima. */
  function br(v, casas = 1) {
    if (v === null || !Number.isFinite(v)) return "–";
    const n = Math.round(Number((Math.abs(v) * 10 ** casas).toPrecision(12))) / 10 ** casas;
    const [i, d] = n.toFixed(casas).split(".");
    return (v < 0 && n > 0 ? "−" : "") + i.replace(/\B(?=(\d{3})+$)/g, ".") + (d ? "," + d : "");
  }
  const pct = (p, casas = 1) => (p === null ? "–" : br(100 * p, casas) + "%");

  /* Lê "12, 15; 3,5" ou "1 2 3". Com ponto e vírgula ou espaço, a vírgula sem espaço é decimal. */
  function lerNumeros(texto) {
    const partes = texto.trim().split(/;\s*|,\s+|\s+/).filter(Boolean);
    const x = partes.map((p) => Number(p.replace(/,$/, "").replace(",", ".")));
    if (x.some((v) => !Number.isFinite(v))) throw new Error("Separe os números com vírgula e espaço, assim: 2, 3,5, 8.");
    return x;
  }

  const api = { ordenar, soma, media, mediana, quartis, cercas, desvio, escoresZ, modas, forma, classes, sturges, freedmanDiaconis, somas, correlacao, somaQuadrados, minimosQuadrados, caudasT, tCritico, inferencia, sigmoide, chance, condicional, bayes, confusao, medidas, ganho, distorcao, wilson, luminancia, contraste, simularVisao, distanciaCor, conferirTela, sorteador, br, pct, lerNumeros };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else raiz.ADD = Object.assign(raiz.ADD || {}, api);
})(typeof window !== "undefined" ? window : globalThis);
