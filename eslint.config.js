const js = require("@eslint/js");
const globals = require("globals");

module.exports = [
  { ignores: ["web/nucleo/katex/**", "web/nucleo/dados*.js", "node_modules/**"] },
  js.configs.recommended,
  {
    files: ["web/**/*.js", "site/*.js"],
    languageOptions: { ecmaVersion: 2022, sourceType: "script", globals: { ...globals.browser, module: "readonly" } },
    rules: { eqeqeq: "error", "no-var": "error", "prefer-const": "error" },
  },
];
