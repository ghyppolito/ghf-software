---
id: WP-36
titulo: Arquivo de dist/_astro sem consumidor não vai ao ar
area: infra
status: doing
depende_de: [WP-35]
adr: [ADR-002, ADR-006]
spec: ""
decisoes: [D13, D37]
tamanho: S
risco: baixo
visual: false
branch: feat/wp-36-original-sem-consumidor
---

# WP-36 — Arquivo de `dist/_astro` sem consumidor não vai ao ar

**Depende de:** WP-35 (parâmetro `pasta` de `imagem()` em `tools/og/gerar.mjs`; saída do `GHFSoftware.png` de
`src/assets/img/`, sem a qual a mutação abaixo não existe; `image` do EclipseGo em `public/assets/`). Pedido
do usuário em 2026-11-30. A branch sai de `feat/wp-08-layout-unico` (integração da D13), **depois** do merge
do WP-35, e o PR mira essa integração, não `develop`: `src/assets/img/` e `tools/og/` só existem nela.

**Achados roteados:** `GHFSOFTWARE-VOLTA-AO-SRC-01` (Média), `ECLIPSE-ORIGINAL-EM-ASTRO-01` (Baixa).

**Objetivo:** nenhum arquivo de `dist/_astro/` vai ao ar sem que o site o use, e o `check_site.py` acusa o
que voltar.

**Contexto** (medido em 2026-11-30 sobre o código de `bfa91f0`, numa cópia fora do repositório):

1. **O que sobra.** De 66 arquivos de `dist/_astro/` (subpastas inclusive), o único cujo nome não aparece em
   html, css, js, xml ou txt de `dist/` é `eclipse-go.CDNhVVkm.png`, 339105 bytes. O resultado é o mesmo
   partindo só do que está fora de `_astro/` e seguindo as citações (alcance).
2. **Por quê.** `src/layouts/Base.astro:109` e `src/layouts/LegalLayout.astro:63` têm
   `import.meta.glob('../assets/img/*.png', { eager: true })`. O glob importa todo PNG da raiz da pasta. O
   original que uma página transforma não fica no `dist/`; o que ninguém transforma fica inteiro.
3. **Quem usa `src/assets/img/eclipse-go.png`.** Nenhuma página, componente ou layout. Só
   `tools/og/gerar.mjs:86` (`soIcone`, arte do EclipseGo), fora do build. O arquivo é igual byte a byte a
   `public/assets/eclipse-go.png` (`cmp`), que é o `image` do JSON-LD (`src/i18n/apps.ts:74`, D37 d1) e não muda.
4. **Prova da parte (a).** Sem o arquivo em `src/`, o build passa (27 páginas), `check_site.py` sai verde e
   `diff -rq` dos dois `dist/` dá uma linha: `Somente em d1/_astro: eclipse-go.CDNhVVkm.png`.
5. **Prova da falta da regra.** Com `GHFSoftware.png` de volta a `src/assets/img/`, o build publica
   `_astro/GHFSoftware.FNnjBKsD.png` (com "since 1996") e o `check_site.py` responde "site consistente".
6. **Alcance em produção.** Nenhum: `origin/master` não tem `src/assets/img/`. O arquivo só iria ao ar no
   deploy único (D13).

**Ler antes:** ADR-006 §1-2; WP-35, veredito item 3. Nenhum ADR novo: a regra aplica o ADR-006.

**Arquivos-alvo:**

- `src/assets/img/eclipse-go.png` (remoção)
- `tools/og/gerar.mjs`
- `tools/check_site.py`
- `docs/ARQUITETURA.md` (`site-docs`: a linha do `check_site.py` na seção de verificação, se listar as regras)

**Fora:** `public/assets/` inteiro (o `GHFSoftware.png` de lá fica sem consumidor de propósito, WP-35 fatia 2
item 2; a regra não cobre `public/`), `public/assets/og/`, `tools/og/modelo.html`, `tools/logo/`, `src/i18n/apps.ts`,
os dois globs (mudar o glob para uma lista fechada repetiria a lista de favicons de `apps.ts`), `astro.config.mjs`,
`tools/contrato.sha256`, `.github/workflows/`, `tools/orcamento-lighthouse.json`, e os cinco achados do WP-35
que ficaram `nota`.

**Passos:**

1. **Parte (a).** `soIcone` passa a receber a pasta e o EclipseGo lê de `public/assets/`, como `marca()` já faz
   com o `GHFSoftware.png`. Remover `src/assets/img/eclipse-go.png`. Nenhuma outra mudança na composição.
2. **Parte (b).** Regra nova (§22) em `check_site.py`, com a docstring. Para cada arquivo de `dist/_astro/`,
   em qualquer subpasta: erro se ele não é alcançado a partir dos textos de `dist/` **fora** de `_astro/`
   (`.html`, `.css`, `.js`, `.xml`, `.txt`), seguindo as citações dos `.css` e `.js` de `_astro/` já
   alcançados. Arquivo que só outro sem consumidor cita, ou que só cita a si mesmo, é erro. O nome é
   comparado inteiro, com o hash e com fronteira (nada de prefixo: `a.X.png` não vale por
   `aa.X.png`). A mensagem traz o caminho, os bytes e a causa provável (original em `src/assets/img/`
   que nenhuma página transforma). Sem lista de exceções. Pasta `_astro/` ausente continua
   sendo do §18.

**Critérios de aceite:**

- `npm run build` e `python3 tools/check_site.py --raiz dist` saem 0; `ls dist/_astro | grep '^eclipse-go\.'` vazio.
- `diff -rq` entre o `dist/` de antes e o de depois, mesma máquina: só `_astro/eclipse-go.CDNhVVkm.png` some.
- `cmp public/assets/eclipse-go.png dist/assets/eclipse-go.png` sai 0, e `git diff` vazio em `public/` e em
  `tools/contrato.sha256`; `(cd dist && sha256sum --quiet -c ../tools/contrato.sha256)` sai 0.
- `node tools/og/gerar.mjs --saida <dir>` antes e depois, mesma máquina e mesmo Chrome: as cinco `-v1.jpg` iguais
  (`cmp`). `grep -rn 'assets/img/eclipse-go\.png' src tools` vazio.
- Mutações, cada uma acusa (saída 1, com o nome do arquivo) e reverte ao verde:
  1. `cp public/assets/GHFSoftware.png src/assets/img/` e build: acusa `_astro/GHFSoftware.<hash>.png`;
  2. `eclipse-go.png` de volta a `src/assets/img/` e build: acusa `_astro/eclipse-go.<hash>.png`;
  3. em `dist/` (sem build): `_astro/x.css` que ninguém cita, com `url(y.woff2)`, e `_astro/y.woff2`: acusa os dois;
  4. em `dist/`: cópia de um `.webp` em uso com um caractere a mais no começo do nome: acusa a cópia;
  5. em `dist/`: arquivo sem citação em `_astro/fonts/`: acusa.
- Sem falso positivo: nenhum dos 65 arquivos restantes é acusado (o CSS, o woff2 da Inter, os favicons PNG e os WebP).
- `python3 -B -m unittest tools/test_regras_i18n.py tools/test_regras_apps.py`, html-validate e, no CI, lychee e
  Lighthouse verdes.

**Só no navegador:** nada. O `diff -rq` prova que nenhuma página muda.

**Irreversível:** nada. Não toca URL contratual, texto legal nem workflow. O nome com hash nunca esteve no ar.

**Risco:** baixo. O `check_site.py` também roda no `deploy.yml`: um falso positivo barra o deploy, nunca
publica errado, e sai com um revert. A medição deu zero falso positivo. Limite conhecido: nome montado
em tempo de execução por JavaScript seria acusado; hoje `dist/_astro/` não tem `.js`.
