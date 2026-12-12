---
id: WP-35
titulo: Logo da GHF inteiro, sem "since 1996" e legível no escuro
area: design
status: done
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

## Veredito de arquitetura (site-arquiteto, 2026-11-30): APROVADO, com as condições abaixo

Onde divergir das fatias, vale esta seção. Nenhuma URL contratual, texto legal ou workflow de deploy; a
lista fechada `PUBLIC` (`check_site.py:998`) não muda. Medidas com `sharp` sobre `GHFSoftware.png` e o
`dist/` de 2026-11-30.

1. **Recorte (corrige a fatia 1).** `left 182, top 89, width 312, height 132`: 52:22 exato, 17151 pixels com
   alfa > 0 (todos) e, reduzido a 104×44, alfa máximo 3 na borda. A sugestão 304×128 não é 52:22: o
   `sharp` do Astro usa `cover` quando recebe largura e altura, e apara 0,5 px; 298×126 encosta o
   símbolo na borda (alfa 133 em 104×44). Custo: o símbolo exibido vai de 53,3 (cortado em 52) a
   49,3 px de largura. Critério a mais: alfa ≤ 8 na borda das duas variantes publicadas.
2. **Arquivos.** Três, e nenhum outro:
   - `src/assets/img/ghf-simbolo.png`, 312×132: fatia 1 com a cor original; fatia 2 regrava o mesmo
     arquivo com a cor fixada. Não tem URL fixa (sai com hash), então regravar é permitido;
   - `public/assets/ghf-logo-v1.png`: o quadrado, URL fixa do `Organization.logo`. Arte nova é `-v2`;
   - `src/assets/img/ghf-logo-v1.png`: cópia byte a byte (`cmp`), que o `Base.astro:109-112` exige pelo
     mesmo nome para o favicon de 48 px (ADR-006 §1).
3. **`src/assets/img/GHFSoftware.png` sai na fatia 2.** O glob `eager` de `Base.astro:109` (e o de
   `LegalLayout.astro:63`) publica em `dist/_astro/` o PNG original que nenhuma página transforma: hoje
   acontece com `eclipse-go.CDNhVVkm.png` (339 KB). Sem consumidor, o `GHFSoftware.png` iria ao ar
   inteiro, com "since 1996". O `gerar.mjs:61` passa a lê-lo de `public/assets/` (mesmos bytes), sem
   outra mudança na composição. Critério: `ls dist/_astro | grep -E 'GHFSoftware|^ghf-(simbolo|logo).*\.png'`
   mostra só o favicon de 48 px. O `eclipse-go` em `_astro` é achado do `site-docs`, não deste WP.
4. **Derivação reproduzível.** `tools/logo/gerar.mjs` (novo, fatia 2; `sharp` do lockfile, fora do build e do
   CI, saída nunca em `public/`, como `tools/og/`): lê `public/assets/GHFSoftware.png` e o `--color-bg` de
   `src/styles/tokens.css`, grava os dois PNG. Nenhum hex digitado. Na fatia 1 basta o comando no
   comentário do `Logo.astro`; na fatia 2 o comentário aponta o script.
5. **Cor.** Padrão proposto ao usuário: `min(255, round(1,9·v))` em R, G e B, alfa intacto, que é o filtro
   publicado e o que o handoff desenha (`GHF Kit v3.dc.html:250`). Ardósia mediana (84,111,129) vira
   (160,211,245): 11,77:1 sobre `--color-bg`.
6. **Quadrado: fundo sólido, não transparente.** O projeto já obriga: "legível em branco e escuro" mais
   cor fixada para escuro (D37 a2). O símbolo clareado sobre branco dá 1,60:1 (nós 1,22:1), e o
   original transparente dá 5,29:1 no branco, com nós a 2,00:1, e 3,04:1 na aba escura (`#202124`). O
   handoff também desenha o favicon em quadrado com `--bg` (`GHF Kit v3.dc.html:265`). Então: 336×336
   (48×7), fundo `--color-bg` opaco, símbolo nativo 296×118 centrado (folga lateral de 20 px), sem
   escala. O usuário escolhe na aprovação da arte: cantos retos (padrão) ou arredondados com borda,
   como no handoff (canto transparente); a folga, que muda só o lado, nunca a escala; e se a leitura
   a 16 px (símbolo de 14×6 px) serve. Se não servir, é decisão nova (D37 c1), não redesenho do agente.
   Mostrar em 336, 48, 32 e 16 px, sobre branco, `--color-bg` e `#202124`.
7. **`ghf-v2.jpg`: critério.** Para cada pixel com alfa > 0 do símbolo, comparar R, G, B e alfa da arte com o
   PNG original depois do item 5. Diferença ≤ 1 em todo canal: a arte **não mudou**; não há `-v2`, e
   `modelo.html`, o sufixo do `gerar.mjs` e `Base.astro:93` não mudam (o `filter` do modelo dá a mesma
   cor). Qualquer diferença > 1 (o usuário pediu outra cor, por exemplo `#94BEDD`): há `-v2` pelo item 4 da
   fatia 2, e o modelo troca o `filter` pela arte nova. Não comparar JPEG: o raster muda com a
   versão do Chrome. Mudar só o recorte ou o quadrado não muda a `og:image`.
8. **EclipseGo.** Emenda de 2026-11-30 no ADR-009. Em `apps.ts`, campo opcional `imagem` (só em `eclipsego`,
   `/assets/eclipse-go.png`) e `image: SITE + (a.imagem ?? a.icone)`. O `favicon` do `Base`, o ícone da
   legal e `icones-apps.ts` não mudam. Em `regras_apps.py`: `le_apps_ts` confere `imagem` sob
   `/assets/` (fora de `OBRIGATORIOS`); `confere_adr009` troca o `existe(rel)` por `tamanho(rel)` → `(l, a)`
   ou `None` (o módulo segue sem ler disco; o `check_site.py` passa `dimensoes` de `:1147` guardado por
   `isfile`). Acusa: `image` ≠ esperada; arquivo ausente ou ilegível; menor lado < 112; `imagem`
   declarada com `icone` já ≥ 112. Nos testes, `existe_fixture` e o `lambda rel: False`
   (`test_regras_apps.py:202,266`) viram tamanhos; casos novos por `dict(apps["alfa"], imagem=…)`, como
   o de `indisponivel` (`:282`): as fixtures HTML não mudam; `valido.ts` ganha um `imagem` para o parse.
9. **`Organization.logo`.** Em `check_site.py` (bloco do `logo`, depois de `isfile`): dimensões lidas, lado igual e ≥ 112.
   Também atualizar a docstring do §14 (`:90-94`). `organization.html` pode seguir com o logo antigo: a
   regra não está em `confere_adr009`.
10. **Arquivos-alvo a mais:** `tools/logo/gerar.mjs` (novo), remoção de `src/assets/img/GHFSoftware.png`.

**Erros do WP contra o código:** `image` está em `apps.ts:173`, não `:172`; a regra vai de
`regras_apps.py:425` a `:429`; o texto do logo começa em y 234, não 235; o corte já tem linha,
`LOGO-CORTE-DIREITO-01` (`achados-novos.md:271`), e os achados já estão roteados para o `WP-35`.

**Ler antes:** D37; ADR-006 §1-2; ADR-009 §1-2 e §5; `src/components/Logo.astro`;
`GHF Kit v3.dc.html:244-270` (rodada 3); `docs/AVALIACAO.md` §3.3.

## Fatia 1 — o símbolo inteiro (não depende da arte)

Recorte mecânico do PNG atual, sem redesenho: `src/assets/img/ghf-simbolo.png`, por `sharp.extract` com a
janela que contém x 190–485 e y 96–213 e a proporção 52:22 (sugestão: `left 186, top 91, width 304,
height 128`; o texto do logo começa em y 235). O comando fica no comentário do `Logo.astro`. O
`<Image>` passa a 52×22, densidades 1 e 2, sem janela nem deslocamento, com o mesmo `brightness-[1.9]`. A
caixa 52×22 do handoff não muda. Fecha o corte e `LOGO-RECORTE-DECODIFICA-01`. O comentário do
`Logo.astro` (linhas 2-8 e 10-12) deixa de citar a sessão do WP-20 e a janela antiga.

## Fatia 2 — a arte e os consumidores

D37 (decidida em 2026-11-30): o agente deriva a arte do PNG atual, sem redesenhar (a2) e sem texto (b1).
**PARA** com a arte pronta: o usuário aprova cada arquivo antes de ele entrar em `public/assets/`.

1. `Logo.astro`: versão escura da arte (o símbolo recortado, com a cor fixada para fundo escuro) no
   lugar do recorte; sai o `brightness`, porque a cor passa a ser da arte. Raster, por `astro:assets`, sem
   texto. O SVG do handoff fica para depois (D37 (a2)).
2. `Organization.logo`: arquivo quadrado novo em `public/assets/` (URL fixa, ADR-006 §2), com lado de pelo
   menos 112 px, legível em fundo branco e escuro, sem ampliar raster. `GHFSoftware.png` fica em
   `public/assets/` (nunca sobrescrito: buscadores guardam a URL) e sem consumidor.
3. Favicon padrão (`Base.astro:80`): o mesmo quadrado (D37 (c1)).
4. `ghf-v2.jpg` **só se a arte do símbolo mudar**: `tools/og/gerar.mjs` grava `<nome>-v1.jpg` fixo no
   laço final, então o sufixo passa a ser por arte; só a da GHF vai a `-v2`; `-v1` fica no lugar,
   porque a prévia está em cache pela URL. `Base.astro` (`/assets/og/ghf-v1.jpg`) passa a `-v2`. O
   `check_site.py` já aceita `-v<n>`. Texto da imagem e `alt` não mudam (aprovados no WP-20).
5. EclipseGo: emenda ao ADR-009 §2 (`/adr`, antes do código), com a regra "`image` é o ícone do app em
   `public/assets/`, com o menor lado ≥ 112 px; é o favicon quando ele tem esse tamanho, senão um campo
   próprio em `apps.ts`". `apps.ts` e `tools/regras_apps.py` seguem a emenda, e a regra passa a ler o
   tamanho do arquivo. Origem da imagem: `public/assets/eclipse-go.png`,
   442×442 (D37 (d1)).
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

**Passos:** fatia 1; `/verify`; arte; aprovação do usuário; fatia 2 com a emenda do ADR; `/verify`;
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

## Aprovação da arte (usuário, 2026-11-30, questionário)

- `public/assets/ghf-logo-v1.png` (336×336, `Organization.logo` e favicon): aprovado o quadrado A, de
  cantos retos. Leitura a 16 px: "Serve".
- `src/assets/img/ghf-logo-v1.png`: cópia byte a byte do arquivo acima.
- `src/assets/img/ghf-simbolo.png` (312×132, cor fixada): aprovado.
- `public/assets/og/ghf-v2.jpg`: não há (diferença 0 pelo item 7 do veredito).

Fatia 1 no navegador (nav e rodapé, home pt e `/en/` a 360, 768 e 1280 px, landing e legal): "Está ok".

## Estado (2026-11-30)

Status `done` em 2026-11-30. **Mesclado** no PR #70 em `83efc7d` (commits `9687a0a`, `bfa91f0`, `1bf7bc7`) na integração. Fatias 1 e 2 **implementadas e aprovadas no navegador**: `9687a0a` (logo inteiro, quadrado novo e
`image` do EclipseGo) e `bfa91f0` (correções da auditoria: `icone` ausente volta a acusar, caixa do símbolo conferida). Arte
aprovada em 2026-11-30 (seção acima).

- **Verificação** (agente principal, no estado final): `gen_estado.py`, `check_plano.py`, `npm ci`, build, `check_site.py` (28 páginas,
  808 links), contrato byte a byte, html-validate, 52 unittests e reprodução da arte byte a byte por `tools/logo/gerar.mjs`.
- **Lighthouse** "orçamento cumprido" rodado pelo site-dev e de novo pelo site-qa no código de `9687a0a`; **não repetido** depois das
  correções, que só tocaram `tools/`. `npm run test:css` pelo site-dev em `9687a0a`. `lychee` não rodou (só no CI).
- **Mutações** da fatia 2 relatadas pelo site-dev e em parte repetidas pelo site-qa.
- **Auditorias:** `site-seo-perf` sem alta nem média. `site-ux` sem bloqueante nem alto (não abriu as capturas a 768 nem as de 1280 em
  escala 1). `site-qa`: 1 média (`icone` ausente calado, corrigida) e 8 baixas (corrigidos os itens de teste, docstring, caixa do
  símbolo e comentário).
- **Achados:** os cinco roteados que o código cobre estão `resolvido` em `achados-novos.md`. `LOGO-ANO-E-FUNDO-ESCURO-01` está `nota`
  (ano e contraste resolvidos; o SVG da D37 (a2) fica sem dono). Das sete linhas novas, duas foram para o WP-36
  (`ECLIPSE-ORIGINAL-EM-ASTRO-01`, `GHFSOFTWARE-VOLTA-AO-SRC-01`) e cinco são `nota`.
- **Navegador, fatia 2 (usuário, 2026-11-30, questionário):** a pergunta cobriu nav e rodapé em `/` e `/en/` a 360, 768 e 1280 px
  com zoom de 300 %, uma landing, uma legal e o ícone da aba em `/`, `/en/` e `/404.html` nos temas claro e escuro, com o símbolo a
  49,3 px e sem filtro. Resposta literal: "Está ok".

**CI:** o `pr.yml` só roda em PR e push para `develop`/`master`; o PR #70 mirou a integração e não o disparou. A prova veio do #37 em
`83efc7d`: run 46477072474, `success` nos três jobs (plano, site com `lychee`, lighthouse). Cobre o `lychee` e o Lighthouse depois das
correções.

**Pós-deploy único, não verificado:** teste de resultados avançados do Google (`Organization`, `MobileApplication`). Não há `-v2`, então
a prévia do WhatsApp não se aplica. Checklist no handoff §3.

Publicação: no deploy único (D13); ainda não publicado.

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

Publicado em 2026-12-05 (PR #96, `develop → master`).
