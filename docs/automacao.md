# Automação

Cinco fluxos do GitHub Actions cuidam deste repositório. Eles estão em `.github/workflows/`. Só o do portal publica, e está **ligado** desde 29/12/2026, em <https://peixotojr.github.io/analise-descritiva-dados/>.

| Fluxo | Quando roda | O que faz |
|---|---|---|
| `python.yml` | a cada *pull request* e antes do portal | estilo, cálculos, números das notas, notebooks e aplicativos, no Python 3.12 e no 3.13 |
| `web.yml` | a cada *pull request* e antes do portal | ESLint, contas em JavaScript iguais às do Python, laboratórios e portal no navegador |
| `seguranca.yml` | a cada envio e a cada *pull request* | procura gabarito, solução, prova, dado pessoal e chave nos arquivos e em todo o histórico |
| `slides.yml` | quando um *pull request* muda os slides, e antes do portal | compila as 36 aulas e acusa erro, citação indefinida e conteúdo que passa do slide; o que não mudou é reaproveitado |
| `portal.yml` | a cada mudança na `main` | chama os quatro anteriores, gera o portal com os PDFs, confere os links e, se estiver ligado, publica |

O portal só é publicado se todos os anteriores passarem. No GitHub, teste pulado conta como falha: um navegador ausente não pode parecer aprovação.

A comparação com os gabaritos fica no repositório do professor, que tem os arquivos necessários. Lá também ficam os quadros das aulas 12 e 20 com o enunciado da AV1 e da AV2; os slides daqui são compilados sem eles.

## Antes de cada envio

A segurança roda **depois** do envio. Se o repositório já for público, um arquivo indevido fica exposto assim que é enviado, mesmo que o fluxo o acuse. Por isso, rode a trava no computador antes de cada envio:

```bash
python scripts/verificar_publicacao.py
```

Se o endereço mudar:

1. Preencha `site/config.json` com o endereço do repositório e gere de novo os notebooks, no repositório do professor.
2. Confira se os fluxos passaram na `main`.

## Ligar de novo, ou em uma cópia

No GitHub, em *Settings*:

1. Em *Pages*, escolha **GitHub Actions** como origem.
2. Em *Environments > github-pages*, permita só o ramo `main`. Se quiser aprovar cada publicação, marque-se como revisor, se o seu plano oferecer essa opção.
3. Em *Secrets and variables > Actions > Variables*, crie `PUBLICAR_PORTAL` com o valor `sim`.
4. Em *Actions*, rode o fluxo **Portal**. O endereço aparece ao final.

Os nomes dos menus podem mudar. Com repositório privado, o GitHub Pages depende do plano, e o site publicado pode ficar aberto a qualquer pessoa mesmo assim: confira antes.

## Desligar

Apague a variável `PUBLICAR_PORTAL`: as próximas mudanças deixam de ser publicadas. Para tirar do ar o que já foi publicado, use *Settings > Pages > Unpublish site*.

## Manutenção

- As ações do GitHub são presas ao código exato da versão. O Dependabot avisa, uma vez por mês, quando há versão nova.
- As bibliotecas do Python ficam fixas durante o semestre, em `requirements.txt` e `requirements-dev.txt`.
- Endereço externo novo no portal precisa entrar na lista de `scripts/verificar_portal.py`, depois de conferido.
