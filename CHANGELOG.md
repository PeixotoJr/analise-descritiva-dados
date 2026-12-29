# Registro de alterações

Mais recente primeiro. A partir da publicação, cada semestre letivo recebe uma versão.

## 1.0.0 – 29/12/2026 (primeira versão pública)

### Acrescentado
- Portal publicado em <https://peixotojr.github.io/analise-descritiva-dados/>.
- A tabela do README leva à página de cada aula, ao PDF dos slides e ao laboratório pronto para usar.

## 0.9.2 – 29/12/2026

### Corrigido
- No celular, com letras mais largas, uma tabela dos laboratórios `limpeza` e `corte` e um endereço das Referências passavam da tela.

## 0.9.1 – 29/12/2026 (primeiro envio ao GitHub)

### Acrescentado
- Botão para abrir cada notebook no Google Colab, com leitura das bases direto do repositório.

## 0.9.0 – 29/12/2026 (Fase 6, preparação para publicar)

### Acrescentado
- Slides das 36 aulas, com o template da UNIFOR, e o fluxo que os compila. Os PDFs aparecem na página de cada aula do portal.
- Licenças: MIT para o código e CC BY-NC-SA 4.0 para o material. Marca da UNIFOR, template e KaTeX ficam de fora; veja `LICENSE-CONTEUDO.md`.
- Crédito a Maurício Moreira Neto, autor do template original.

### Alterado
- Os quadros das aulas 12 e 20 com o enunciado da AV1 e da AV2 ficam no repositório do professor até as avaliações serem aplicadas.

## 0.8.0 – 29/12/2026 (Fase 5, automação; não publicada)

### Acrescentado
- Quatro fluxos do GitHub Actions: Python, laboratórios web, segurança e portal. A publicação começa desligada; veja `docs/automacao.md`.
- `scripts/verificar_portal.py`, que confere os links do portal gerado.
- No GitHub, teste pulado conta como falha (variável `SEM_PULAR`).
- Dependabot mensal para as ações dos fluxos, presas ao código exato da versão.

## 0.7.0 – 29/12/2026 (Fase 4, portal; não publicada)

### Acrescentado
- Portal da disciplina, gerado por `scripts/gerar_portal.py`: 56 páginas, com uma por aula, além dos 21 laboratórios. Abre do disco ou no GitHub Pages, sem rastreadores.
- Cada aula reúne nota, laboratório, notebook, exercícios e leituras. A página de aulas tem busca por assunto.
- `site/config.json`, com o endereço do repositório. Enquanto estiver vazio, não há links para o Colab.
- Testes do portal: links e âncoras, conteúdo, fórmulas, celular, teclado, acessibilidade e uso sem JavaScript.

### Alterado
- Títulos de 12 notas da Unidade IV, agora iguais aos do planejamento e dos slides.

## 0.6.0 – 29/12/2026 (Fase 3, Unidade IV; não publicada)

### Acrescentado
- Quatro laboratórios web: `percepcao`, `cor`, `layout` e `filtros`. Os 21 previstos estão prontos.
- Notas das aulas 21 a 36, com os números conferidos por teste. As 36 aulas têm nota.
- Contraste, simulação de daltonismo, distância entre cores, intervalo de Wilson e verificador de grade no núcleo em JavaScript, comparados com o Python.
- Fonte para a frequência do daltonismo (Birch, 2012) e as referências de Becker e Wickham na bibliografia da Unidade IV.

## 0.5.0 – 29/12/2026 (Fase 3, Unidade III; não publicada)

### Acrescentado
- Três laboratórios web: `cobertura`, `residuos` e `logistica`. São 17 de 21.
- Notas das aulas 13 a 20, com os números conferidos por teste.
- Distribuição t, inferência na reta e sigmoide no núcleo em JavaScript, comparadas com o Python.

## 0.4.0 – 29/12/2026 (Fase 3, Unidade II; não publicada)

### Acrescentado
- Cinco laboratórios web: `amostragem`, `histograma`, `centro`, `dispersao` e `forma`. São 14 de 21.
- Notas das aulas 7 a 12, com os números conferidos por teste.
- Classes, modas, assimetria e curtose no núcleo em JavaScript, comparadas com o Python.

## 0.3.0 – 29/12/2026 (Fase 3, primeira entrega; não publicada)

### Acrescentado
- Nove laboratórios web, de 21 previstos: `condicional`, `bayes`, `limpeza`, `atipicos`, `boxplot`, `correlacao`, `minimos-quadrados`, `corte` e `eixo`. Abrem sem instalação, sem conta e sem internet.
- Núcleo em JavaScript (`web/nucleo/`), comparado com o pacote Python por teste.
- Notas das aulas 1 a 6, com os números conferidos por teste.
- Testes no navegador: controles, celular e acessibilidade.
- Coluna de notas na tabela do README.

### Material de terceiros
- KaTeX 0.19.4, licença MIT, em `web/nucleo/katex/`, com as fontes só em woff2.

## 0.2.0 – 29/12/2026 (Fase 2, não publicada)

### Acrescentado
- 35 notebooks do aluno, 2 aplicativos, bases, listas, guias, planejamento e bibliografia.
- Pacote `analise`, com funções conferidas contra pandas, statsmodels e scikit-learn.
- Notação, convenções de cálculo e dicionário de dados.
- Testes de unidade, reprodutibilidade, notebooks, aplicativos e estrutura, e versões do Colab para teste.
- Os notebooks já sabem ler as bases pela web e exibir o botão do Colab. Os dois recursos se ligam quando houver endereço público.

### Alterado
- A amplitude interquartil é **IQR** em todo o material (a Unidade IV usava AIQ).
- Os títulos das aulas no planejamento passam a ser os dos slides.
- `requirements.txt` com versões fixas.
- A matriz de avaliação não cita mais pesos de outra disciplina.

### Corrigido
- Os notebooks 29, 30 e 32 a 35 não achavam as bases do painel, que ficam em `datasets/painel`.

## 0.1.0 – 29/12/2026 (Fase 1, não publicada)

### Acrescentado
- Estrutura do repositório, regras de contribuição, código de conduta e citação.
- Modelos de *issue* e de *pull request*.
- Trava de publicação, que examina os arquivos e todo o histórico, com testes.
