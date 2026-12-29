# Como contribuir

Alunos e colegas podem apontar erros, sugerir exercícios e propor melhorias. Abra uma *issue* antes de uma mudança grande.

## Passo a passo

1. Crie um ramo a partir da `main`, com nome curto: `corrige-aula-10`, `novo-exercicio-correlacao`.
2. Faça uma mudança por vez.
3. Execute `ruff check .`, `pytest` e `python scripts/verificar_publicacao.py`.
4. Abra o *pull request* e preencha o modelo.

## Código

- Python, com nomes de variáveis e docstrings em português.
- Sementes fixas: `np.random.default_rng(semente)`.
- Nenhum caminho absoluto.
- Verifique vazios, tipos e denominador zero antes de calcular.
- Não apresente número que não tenha saído do código.

## Laboratórios web

- Conta nova entra em `web/nucleo/estatistica.js`, com teste que a compara com o Python.
- Cada módulo é uma pasta em `web/modulos/`, com `index.html` e `modulo.js`. Use `condicional` como modelo.
- Depois de criar um módulo, rode `python scripts/gerar_planejamento.py`: os links são gerados.
- Tudo funciona por teclado, em tela de 360 px e sem acesso à rede. Nada é enviado nem guardado.
- Execute `npm run lint` e `pytest tests/web`.

## Portal

- As páginas são geradas por `python scripts/gerar_portal.py`. Edite a nota, a lista ou o guia, e nunca o arquivo gerado.
- Aparência e comportamento ficam em `site/`. Execute `pytest tests/portal`.

## Notação

- Desvio-padrão amostral, com divisor n − 1. Se usar outro, avise.
- Taxa é soma sobre soma, com numerador e denominador à vista. Nunca média de taxas.
- Vírgula decimal nos textos; ponto no código e nos CSV.
- Associação não é causa. Escreva "está associado a".

## Gráficos

- Título, unidade, período e fonte.
- Barras começam no zero.
- A cor nunca é a única pista. Texto com contraste mínimo de 4,5.
- Grupos com menos de 30 casos trazem aviso.

## Dados

- Prefira dados sintéticos. Dados públicos precisam de fonte, data de coleta e licença.
- **Nenhum dado pessoal real**, nem em exemplo, nem em imagem.
- Toda coluna nova entra no dicionário de dados.

## O que não entra aqui

Gabaritos, soluções, provas, trechos de livros e exercícios copiados. Se encontrar algum, **não abra uma issue pública**: avise o professor pelo e-mail institucional que está nos slides.
