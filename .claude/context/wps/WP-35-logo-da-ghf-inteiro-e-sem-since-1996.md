---
id: WP-35
titulo: Logo da GHF inteiro, sem "since 1996" e legível no escuro
area: design
status: todo
depende_de: [WP-20]
adr: [ADR-002, ADR-006, ADR-009]
spec: docs/AVALIACAO.md
decisoes: [D13, D16, D25, D37]
tamanho: M
risco: medio
visual: true
branch: feat/wp-35-logo-da-ghf
---

# WP-35 — Logo da GHF inteiro, sem "since 1996" e legível no escuro

**Depende de:** WP-20 (as `og:image` `-v1` e `tools/og/`). Autorizado pelo usuário em 2026-11-29.
Vai no deploy único (D13) se fechar a tempo; não o segura. A branch sai de
`feat/wp-08-layout-unico` depois do merge do WP-20.

**Achados roteados** (hoje com destino `WP-20`; o `site-docs` reroteia antes do `done` do WP-20):
`LOGO-ANO-E-FUNDO-ESCURO-01` (`achados-novos.md:52`), `ORG-LOGO-NAO-QUADRADO-01` (duas linhas, `:142`
e `:218`), `LOGO-RECORTE-DECODIFICA-01` (`:180`), `JSONLD-IMAGE-FAVICON-PEQUENO-01` (`:217`). O corte
do ponto direito, medido no WP-20, ainda não tem linha em `achados-novos.md`.

**Objetivo:** o símbolo da GHF aparece inteiro no nav e no rodapé, e nenhuma imagem da marca em uso diz
"since 1996" nem serve ao buscador um logo retangular ou um ícone de 48 px.

**Contexto** (medido em 2026-11-29):

1. **Corte.** `src/components/Logo.astro:28-40`: caixa 52×22, imagem a 122 px, `left-[-65.4%]`. A escala
   é 122/677 = 0,1802, e a janela fica em x 188,7–477,2 do PNG. O alfa do símbolo vai de x 190 a 485 e
   de y 96 a 213 (`sharp`, alfa > 0, y < 228). O ponto direito perde cerca de 8 px do PNG (1,4 px CSS).
   `tools/og/modelo.html:41-42` usa a janela x 178–490 e não corta: a `ghf-v1.jpg` está certa. O veredito
   do WP-20 (§5) e o comentário de `Logo.astro:6-7` repetem a janela errada (189–478).
2. **Decodificação.** O `<Image>` de `Logo.astro:31-39` serve o PNG inteiro (122×66 e 2×) para mostrar
   52×22. O símbolo nativo tem 296×118 px, o bastante para 104×44 (2×).
3. **Ano.** A arte `GHFSoftware.png` (677×369, as duas cópias iguais byte a byte) diz "Innovating IoT
   since 1996"; o site publica 2004 (`src/i18n/home.ts:69,98`, `ui.ts:41,66`). Nav, rodapé e
   `ghf-v1.jpg` já escondem o texto. Ele continua inteiro em dois lugares: o `logo` do JSON-LD
   (`src/i18n/apps.ts:195`) e o favicon padrão (`src/layouts/Base.astro:80`, reduzido a 48 px em `:114`).
4. **Contraste.** O símbolo é ardósia (cerca de 2–3,9:1 no escuro, `achados-novos.md:52`) e é clareado
   com `brightness(1.9)` (`Logo.astro:38`, `modelo.html:42`). Logotipo é exceção do WCAG 1.4.3: é
   legibilidade, não conformidade. O handoff (`GHF Kit v3.dc.html:253,267`) pede ardósia clareada
   (cerca de `#94BEDD`), nós no ciano, e um SVG "pelo dono do logo".
5. **JSON-LD.** `Organization.logo` é 677×369, e o Google prefere quadrado. `MobileApplication.image` do EclipseGo é 48×48
   (`apps.ts:71,172`), abaixo de 112 px. O ADR-009 §2 amarra `image` ao favicon e
   `tools/regras_apps.py:426` cobra. Os outros três ícones passam de 112 px (512, 252×257, 225×223).

**Ler antes:** D37; ADR-006 §1-2; ADR-009 §1-2 e §5; `src/components/Logo.astro`;
`GHF Kit v3.dc.html:244-270` (rodada 3); `docs/AVALIACAO.md` §3.3.

## Fatia 1 — o símbolo inteiro (não depende de arte nem da D37)

Recorte mecânico do PNG atual, sem redesenho: `src/assets/img/ghf-simbolo.png`, por `sharp.extract` com a
janela que contém x 190–485 e y 96–213 e a proporção 52:22 (sugestão: `left 186, top 91, width 304,
height 128`; o texto do logo começa em y 235). O comando fica no comentário do `Logo.astro`. O
`<Image>` passa a 52×22, densidades 1 e 2, sem janela nem deslocamento, com o mesmo `brightness-[1.9]`. A
caixa 52×22 do handoff não muda. Fecha o corte e `LOGO-RECORTE-DECODIFICA-01`. O comentário do
`Logo.astro` (linhas 2-8 e 10-12) deixa de citar a sessão do WP-20 e a janela antiga.

O `/wp` para no pré-voo enquanto a D37 estiver aberta (`decisoes:` vale para o WP inteiro). Se o usuário
quiser o corte antes da arte, a fatia 1 sai para um WP próprio (S, `decisoes: []`), com estes critérios.

## Fatia 2 — a arte e os consumidores (depois da D37)

Conforme a resposta da D37. **PARA** com a arte pronta: o usuário aprova antes de qualquer arquivo entrar
em `public/assets/`.

1. `Logo.astro`: versão escura da arte no lugar do recorte; sai o `brightness`, porque a cor passa a
   ser da arte. Se for SVG, inline ou por `astro:assets`, sem texto.
2. `Organization.logo`: arquivo quadrado novo em `public/assets/` (URL fixa, ADR-006 §2), com lado de pelo
   menos 112 px, legível em fundo branco e escuro, sem ampliar raster. `GHFSoftware.png` fica em
   `public/assets/` (nunca sobrescrito: buscadores guardam a URL) e sem consumidor.
3. Favicon padrão (`Base.astro:80`): o mesmo quadrado, se a D37 (c) mandar.
4. `ghf-v2.jpg` **só se a arte do símbolo mudar**: `tools/og/gerar.mjs` grava `<nome>-v1.jpg` fixo no
   laço final, então o sufixo passa a ser por arte; só a da GHF vai a `-v2`; `-v1` fica no lugar,
   porque a prévia está em cache pela URL. `Base.astro` (`/assets/og/ghf-v1.jpg`) passa a `-v2`. O
   `check_site.py` já aceita `-v<n>`. Texto da imagem e `alt` não mudam (aprovados no WP-20).
5. EclipseGo: emenda ao ADR-009 §2 (`/adr`, antes do código), com a regra "`image` é o ícone do app em
   `public/assets/`, com o menor lado ≥ 112 px; é o favicon quando ele tem esse tamanho, senão um campo
   próprio em `apps.ts`". `apps.ts` e `tools/regras_apps.py` seguem a emenda, e a regra passa a ler o
   tamanho do arquivo. Origem da imagem: D37 (d).
6. `check_site.py` §14: `Organization.logo` quadrado e com lado ≥ 112 px, lido dos bytes.

**Arquivos-alvo:**

- Fatia 1: `src/assets/img/ghf-simbolo.png` (novo), `src/components/Logo.astro`
- Fatia 2: `src/components/Logo.astro`, `src/assets/img/` e `public/assets/` (só arquivos novos da
  arte), `src/layouts/Base.astro`, `src/i18n/apps.ts`, `tools/check_site.py`, `tools/regras_apps.py`,
  `tools/test_regras_apps.py`, `tools/fixtures/apps/`, `tools/og/gerar.mjs`, `tools/og/modelo.html`,
  `public/assets/og/ghf-v2.jpg` (novo, só se a arte mudar), `docs/ARQUITETURA.md` (`site-docs`) e a
  emenda do ADR-009

**Fora:** `tools/contrato.sha256` e os arquivos dele, convite, `public/assets/*` existente,
`tools/lighthouse.py` e o orçamento, `package.json`, texto da `ghf-v1.jpg`.

**Passos:** fatia 1; `/verify`; D37; arte; aprovação do usuário; fatia 2 com a emenda do ADR; `/verify`;
auditoria `site-qa`, `site-seo-perf` e `site-ux`.

**Critérios de aceite:**

- Fatia 1: `sharp` sobre `ghf-simbolo.png`: alfa 0 em toda a borda (nenhum pixel do símbolo encosta no
  limite), e a contagem de pixels com alfa > 0 é igual à do original na janela x 190–485, y 96–213.
- Fatia 1: o `src` e o `srcset` do logo em `dist/index.html` têm 52 px e 104 px de largura; nenhuma
  variante de 122×66.
- `grep -nE 'WP-20|34 px|x 189|since 1996' src/components/Logo.astro` sem resultado.
- `npm run build`, `python3 tools/check_site.py --raiz dist`, `python3 -B -m unittest
  tools/test_regras_i18n.py tools/test_regras_apps.py`, html-validate, lychee e `tools/lighthouse.py` verdes.
- Mutações da fatia 2, cada uma acusa e reverte: `Organization.logo` 677×369; quadrado de 100 px;
  `image` do EclipseGo de volta ao favicon de 48 px; `image` de arquivo inexistente.
- `(cd dist && sha256sum --quiet -c ../tools/contrato.sha256)` sai 0; `git diff` vazio em
  `tools/contrato.sha256`, `public/assets/GHFSoftware.png`, `public/assets/eclipse-go-favicon.png` e
  `public/assets/og/*-v1.jpg`.
- Se houver `-v2`: 1200×630, ≤ 307200 bytes, e só `ghf` mudou de sufixo.
- Aprovação da arte registrada neste arquivo, arquivo por arquivo.

**Só no navegador** (usuário):

1. Home `/` e `/en/`, a 360, 768 e 1280 px: os pontos do símbolo inteiros no nav e no rodapé (zoom
   de 300 %), sem deslocar o nome nem a altura da barra.
2. Landing e legal de um app: o símbolo sem o nome, ao lado do app.
3. Fatia 2: legibilidade no escuro, sem halo; ícone da aba no tema claro e no escuro do navegador.
4. Depois do deploy: prévia da home no WhatsApp, se houver `-v2`; `Organization` e `MobileApplication`
   no teste de resultados avançados do Google.

**Risco:** médio. O logo está em todas as páginas geradas. O que não volta: o logo e a prévia que os
buscadores e o WhatsApp guardam pela URL; por isso os arquivos são novos e os antigos ficam. Nenhuma URL
contratual, texto legal ou workflow de deploy.
