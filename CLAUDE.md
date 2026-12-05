# GHF Software — site (ghfsoftware.com) — regras do projeto

Site estático da GHF Software: landing corporativa, uma landing por app (TopoWalk, LottoExpert,
Pole Position, EclipseGo), políticas de privacidade, termos de uso e a página do convite de bolão
do LottoExpert. **Em produção**, servido pelo GitHub Pages (por Actions) a partir da branch `master`.

As páginas são geradas pelo Astro a partir de `src/` (Tailwind 4 pelo plugin do Vite, ADR-008) em `dist/`, com `public/`
copiado byte a byte; o CI do PR (`check_site.py`, html-validate, lychee) prova `dist/`. A
evolução dessa stack é o backlog (ver `docs/AVALIACAO.md`). Este arquivo é curto de propósito — leia inteiro. O detalhe
está em `.claude/context/` e é lido **sob demanda**:

| Arquivo | O que tem |
|---|---|
| `.claude/context/handoff.md` | onde a última sessão parou — **leia ao começar** |
| `.claude/context/ESTADO.md` | **backlog** — status e sequência recomendada, gerado de `wps/` |
| `.claude/context/wps/WP-NN-*.md` | um arquivo por Work Package: objetivo, arquivos-alvo, critérios, o que só o navegador prova |
| `.claude/context/achados-novos.md` | o que foi achado fora de escopo, com destino |
| `.claude/context/decisoes.md` | decisões de produto e processo — em aberto bloqueiam o WP |
| `.claude/context/invariantes.md` | regras com a mesma autoridade deste arquivo, em detalhe |
| `.claude/context/decisions/ADR-NNN-*.md` | o **porquê** de cada decisão de arquitetura |
| `docs/AVALIACAO.md` | diagnóstico do site (2026-10-12) e a direção recomendada — origem do backlog |

---

## Fontes de verdade

| Documento | Autoridade |
|---|---|
| Repositório de cada app (`../lotto-expert/docs/PRIVACY_POLICY.md` e `TERMS_OF_SERVICE.md`; `../topo-walk/PRIVACY_POLICY.md` e `TERMS_OF_USE.md`, com os `.en.md`; `../pole-position-app/PRIVACY_POLICY.md` e `TERMS_OF_USE.md`; `../eclipse-go/docs/PRIVACY_POLICY.md` e `TERMS_OF_USE.md`) | **texto legal** — o site publica cópia; nunca é a origem |
| `../lotto-expert/docs/ASO_METADATA.md`, `LottoExpertContent.md` (e equivalentes) | copy de produto e funcionalidades de cada app |
| `design/handoff/<data>/` (quando existir, D4) | sistema visual — prevalece sobre o que está no HTML |
| `docs/AVALIACAO.md` | direção técnica e de design do site |

**Texto legal o agente não redige.** Política e termos nascem no repositório do app; aqui o
agente espelha (`/legal <app>`) e atualiza a data. O inglês que o app publica (`.en.md`) é
espelhado byte a byte, do mesmo commit (ADR-010); só documento sem inglês no app é traduzido
aqui, com fidelidade. Mudar o
sentido de uma cláusula é decisão do humano, no repositório do app.

---

## URLs que são contrato (ADR-001)

Os apps instalados e a Play Store apontam para estes caminhos. **Nunca mudam, nem ganham
redirecionamento como substituto** — o Android App Links não segue redirect:

```
/.well-known/assetlinks.json
/lottoexpert-privacy.html          /lottoexpert-terms.html
/topowalk-privacy.html             /topowalk-terms.html
/poleposition-privacy.html         /eclipsego-privacy.html
/eclipsego-terms.html              /poleposition-terms.html
/lotto-expert/sweepstake-invite/lottoexpert-invite.html   (deep link do bolão; lê ?d= do link)
```

Toda mudança de stack (WP-07/08) prova com `tools/check_site.py` que esses caminhos continuam
existindo no resultado publicado.

## Produto e copy

- **Jogo responsável** nas páginas do LottoExpert: nada de "aumenta suas chances", "maximize",
  "garantia de prêmio". O app garante matemática provada (fechamento) e diz só isso.
  `tools/check_site.py` barra os termos — mesma régua do `PaywallCopyComplianceTest` do app.
- Marca **privacy-first** em todos os apps: o site segue a mesma régua (sem rastreador sem
  consentimento; D3 decide a medição).
- Português é o idioma primário. **Toda língua listada para uma página em `src/i18n/idiomas.json`
  é espelho completo, nunca parcial; língua não listada não aparece** (nem página, nem seletor,
  nem `hreflang`). pt fica na raiz e as outras em `/<código>/`, sem redirecionamento (ADR-007).
  Texto de interface e comentários em português.
- Data de "Última atualização" de uma página legal é o `lastUpdated` do `.pt.md` em
  `src/content/legal/`, igual à linha do corpo e ao repositório do app. `check_site.py` confere.

## Arquitetura

Detalhe em **`docs/ARQUITETURA.md`** (build, rotas, layouts, componentes, conteúdo legal, i18n,
verificação, CI e deploy). O essencial: a fonte é `src/` (páginas em `src/pages/`, pt na raiz e as
outras línguas em `[lang]/`; layouts, componentes, dicionários em `src/i18n/` com `idiomas.json`
como fonte única das línguas; texto legal em `src/content/legal/`) mais `public/`, copiado byte a
byte e fechado em `assets/`, `.well-known/`, `lotto-expert/` e `CNAME`. Imagem exibida sai de
`src/assets/img/` pelo `astro:assets` (ADR-006). **`dist/` é o que vai ao ar**, e a rede é o
`check_site.py` sobre `dist/`. Nav, footer e config mudam só no componente.

---

## Ciclo de trabalho

Um item = um Work Package. Comando: **`/wp WP-NN`** (sem número, propõe o próximo da sequência).

1. pré-voo — status, dependências, decisões em aberto, achados roteados, o que só o navegador prova
2. `site-arquiteto` valida estrutura, URLs contratuais e impacto; ADR se houver decisão nova
3. `site-ux` (DESENHAR) quando o WP toca aparência: estados, componentes, referência no handoff
4. `site-dev` implementa; `site-legal` quando o WP é texto legal
5. `/verify`
6. commit; auditoria **em paralelo** sobre o diff: `site-qa` (AUDITAR) + `site-seo-perf` + `site-ux` (AUDITAR, se tocou tela)
7. `site-docs` atualiza status, `ESTADO.md`, triagem de achados e o "Onde parei" do `handoff.md`

WP `tamanho: S` + `risco: baixo` pula 2–3 — nunca em texto legal, URL contratual ou deploy.
Outros comandos: `/novo-wp <ideia>` (única entrada de trabalho novo) · `/legal <app>` (espelhar
política/termos do repositório do app) · `/decisao <texto>` · `/adr <texto>` · `/release`
(publicar `develop → master`) · `/handoff` (**toda sessão termina com ele**).

- **Escopo é contrato.** Achou problema fora do WP: linha em `achados-novos.md`, não corrige de
  passagem. Todo achado tem destino — `check_plano.py` cobra.
- **Decisão de produto não é do agente** — o que destacar na landing, stack, analytics, design.
  Opções em `decisoes.md`, e para.
- **Verificação que não rodou não passou.** O que só o navegador prova (layout, idioma, link
  de loja, compartilhamento no WhatsApp) vira checklist para o usuário; `visual: true` no WP.
- Commit `WP-NN: …`. Sem merge, push ou PR sem o usuário pedir.
- **Fluxo git `feat → develop → master`** (D5). Branch do WP nasce de `develop`; PR mira
  `develop`. `develop → master` **é deploy** — só pelo usuário, via `/release`. Não há
  `main` (era órfã; apagada em 2026-10-16).

## Comandos

```bash
npm ci && npm run build                                       # Astro → dist/ (Node 22.23.5)
python3 tools/check_site.py                                   # sobre dist/ (= --raiz dist; sem dist/, pede o build): URLs contratuais,
                                                              # links, assets, metadados, datas legais contra src/content/legal/, copy
(cd dist && sha256sum --quiet -c ../tools/contrato.sha256)    # convite, assetlinks, og:image do convite, CNAME e ícones das loterias (D40) iguais ao publicado, menos o mockup até o deploy único (D13, D42)
python3 -B -m unittest tools/test_regras_i18n.py tools/test_regras_apps.py  # regras de i18n (ADR-007) e da lista de apps (D12, D31) sobre tools/fixtures/
npm run test:css                                              # plugin src/styles/sem-polyfill.mjs (ADR-008 §7) sobre tools/fixtures/sem-polyfill/
npm run test:landing                                          # `exigeEspelho` de src/i18n/landing.ts (ADR-007) sobre tools/fixtures/landing/ e as 4 landings
npm run test:convite                                          # o convite de dist/ abre com os tokens de cada versão do app (tools/fixtures/convite/; sem rede)
node tools/test_convite.mjs --producao                        # à mão, com rede: o convite, o assetlinks e os ícones no ar iguais aos de dist/ (não roda no CI)
python3 tools/gen_estado.py && python3 tools/check_plano.py   # backlog: regenerar e verificar
python3 -m http.server 8080 -d dist                           # servir dist/ para inspeção (Claude in Chrome ou usuário)
python3 tools/sync_legal.py --todos --check                    # o site está atrás do app? igual / atrás / à frente-divergente / origem ausente
python3 tools/sync_legal.py <app> [--ref REF]                 # copia o pt de um commit do app (ADR-004; nunca o en); só pelo /legal
npx html-validate 'dist/**/*.html'                            # HTML (versão do lockfile; regras em .htmlvalidate.json)
lychee --offline --no-progress --root-dir "$PWD/dist" 'dist/**/*.html'  # links internos (binário 0.24.2 do release lycheeverse/lychee)
node tools/og/gerar.mjs [--saida <dir>]                       # recompõe as og:image 1200×630 e a imagem 1024×1024 do convite (Chrome do sistema + sharp); saída fora de public/, só se copia depois da aprovação; não roda no CI
node tools/logo/gerar.mjs [--saida <dir>]                     # recompõe ghf-simbolo.png e ghf-logo-v1.png (arte nova = -v2); saída fora de public/; não roda no CI
python3 tools/lighthouse.py                                   # orçamento de bytes e Lighthouse mobile (3 runs, 9 páginas); serve dist/, precisa de Chrome
```

`.github/workflows/pr.yml` roda em todo PR e push para `develop`/`master`, em três jobs: `plano`
(`gen_estado.py --check`, `check_plano.py`), `site` (`npm ci`, `npm run test:css`, `npm run test:landing`, `npm run build`,
`check_site.py --raiz dist`, unittest das regras de i18n e da lista de apps, contrato byte a byte, `npm run test:convite`,
html-validate e lychee sobre `dist/`) e `lighthouse` (build e `tools/lighthouse.py --raiz dist` contra
`tools/orcamento-lighthouse.json`). `.github/workflows/deploy.yml` roda em push para `master` (e à
mão): build, `check_site.py --raiz dist`, contrato byte a byte, `npm run test:convite` e publicação de `dist/` no Pages
(modo "GitHub Actions").

## Referência rápida

| O que preciso | Onde olhar |
|---|---|
| Diagnóstico e direção | `docs/AVALIACAO.md` |
| Texto legal de um app | repositório do app, `docs/PRIVACY_POLICY.md` / `TERMS_OF_SERVICE.md` |
| Copy de produto | `../lotto-expert/docs/ASO_METADATA.md`, `docs/<APP>_README.md` |
| Dicionário i18n de uma página | `src/i18n/` (`ui.ts` nav/footer, `<pagina>.ts`, `legal.ts` hero e `<head>` das legais) |
| Cores e fonte da marca | `src/styles/tokens.css` (`@theme` do Tailwind 4: tokens do handoff, acento por app via `data-app`, papel da legal, Inter; ADR-008) |
| Deep link do bolão | `public/lotto-expert/sweepstake-invite/lottoexpert-invite.html`; formato é do app (ADR-006 lá) |
