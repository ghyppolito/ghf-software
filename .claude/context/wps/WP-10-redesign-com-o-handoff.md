---
id: WP-10
titulo: A home e as landings de app seguem o sistema visual do handoff
area: design
status: done
depende_de: [WP-06, WP-08]
adr: [ADR-001, ADR-004, ADR-005, ADR-006, ADR-007, ADR-008, ADR-009]
spec: docs/AVALIACAO.md
decisoes: [D4, D11, D12, D24, D25, D26, D27, D29, D30, D31]
tamanho: L
risco: medio
visual: true
branch: feat/wp-10-fatia-9-prestacao
---

# WP-10 — A home e as landings de app seguem o sistema visual do handoff

**Depende de:** WP-06 (handoff), WP-08 (componentes únicos) · **Achados roteados:** ECLIPSE-ICONE-OFFLINE-01 (ícone do card "offline" do EclipseGo, D21), POLE-PRINTS-2X-01 (do WP-12) · o WP-19 (rodada 3) está `done` e não segura mais as landings

**Estado (2026-11-30):** fatias 7, 8 e 9 entregues. A 9 fechou no que depende de captura: scanner (PR #74) e prestação de contas (`960e408`, branch `feat/wp-10-fatia-9-prestacao`, sem push nem PR; ver "Estado da fatia 9"). A 10b técnica foi mesclada (#75) e a 10b-9 também (#76, `37a5ca2`; CI do #37 nesse commit, run 46547356741, `completed`/`success`). `doing`, não `blocked`. Falta só o aceite final da 10b: checklist de navegador completo (todas as páginas, 360/768/1280, pt e en), tabela de contraste de todas as páginas, Lighthouse de acessibilidade ≥ 95 em todas, `lychee` e o CI. Não há `done`.

**Capturas da fatia 9 (2026-11-29/30, usuário):** scanner e prestação de contas vêm do adkit e do emulador.
- **Scanner (entregue em 2026-11-30):** `../ghf-adkit/apps/lottoexpert/screens/phone/06-scan.png` (commit `2ce307f` do adkit, 2.07.02, tema claro), celular do dono com volante neutro impresso, sem marca da Caixa (nem emulador, nem bilhete real). Recorte A: left 0, top 126, 1080×2214, sem barra de status nem de gestos. O recorte é exceção à D26 ("só redimensiona e converte"), registrada como nota na D26 sem reabri-la. Alt pt aprovado; alt en com "game" em vez de "ticket", como aprovado. Andamento escolhido: "Scanner agora, resto depois".
- **Orçamento:** `bytes_imagem` de `/lottoexpert.html` 159366 → 194534 (medido 162112 + 20 %), autorizado. Lighthouse em `83236c7`: "orçamento cumprido", página 222 KB, img 158 KB, perf 100, LCP 1,80 s. `bytes_total` tem só 15–20 KB de folga (achado novo, abaixo).
- **Navegador:** `/lottoexpert.html` e `/en/lottoexpert.html` a 360, 768 e 1280, seção Funcionalidades: "Está ok". Aprova a seção com o scanner, não o checklist inteiro da fatia 9 (`handoff.md` §3).
- **Prestação de contas (entregue em 2026-11-30, `960e408`):** emulador `lotto-api34` (`emulator-5580`), app 2.07.02 por `dumpsys`, 1080×1920, tema claro, demo mode 10:00, bolão #3092 (sorteado, sem lacre: o app não exige lacre, `SweepstakeViewModel.buildSettlementState` usa só o sorteio do concurso, os jogos e o bolão próprio), participantes fictícios, "Sem prêmio neste concurso", R$ 0,00. Não se esperou o sorteio do #3093. Emulador desligado e demo mode encerrado depois. Resposta do usuário: "Usar esta"; alt pt como proposto, alt en com "sweepstake" no lugar de "pool".

**Ordem adiantada (2026-11-30, usuário):** a parte técnica da 10b andou antes do fim da fatia 9 e está entregue; ver "Plano da 10b (parte técnica)" e "Estado da 10b técnica". O aceite final e o `done` ficam depois da 9 (nota na D29, sem reabri-la).

**Respostas do usuário (2026-11-30, sem motivo atribuído):** `CAPTURAS-BARRA-GESTOS-01` aceito (deixa de ser pendência da fatia 9); `HERO-H1-SEM-PALAVRA-CHAVE-01` aceito, título mantido; `LANDING-TOPO-PLANOS-SEM-TERMOS-01` aceito, "deixar só no rodapé" (fato: o link dos termos já está no rodapé da landing do TopoWalk); `ICONE-ECLIPSE-48PX-01`: derivar de `eclipse-go.png`, sem ampliar, com aprovação visual antes de entrar (10b-6).

**Retomada (2026-11-24):** o WP-30 está `done`. Retomar depois do WP-32: fatias 7 (TopoWalk), 8 (Pole Position), 9 (capturas do scanner e da prestação de contas do LottoExpert) e 10b, já na direção do WP-30 (`design/REVISAO-VISUAL.md` §7). A fatia 9 fica parcial na `feat/wp-10-fatia-9-lottoexpert`. A 10b recebe `LEGAL-VOLTAR-BORDA-CASCA-01` e `ICONE-ECLIPSE-48PX-01`; a 7, `TOPOWALK-SELO-CONTRASTE-01`.

**Objetivo:** tokens do handoff em `src/styles/tokens.css` (`@theme`, ADR-008); home com hierarquia por app (um
toque até o app certo); as 4 landings com a mesma anatomia (hero + CTA → 3–5 funcionalidades
com imagem real → prova → privacidade em uma frase → FAQ → CTA); página legal legível (largura
de leitura, sumário, data no topo).

**Contexto:** `docs/AVALIACAO.md` §2 item 7 e §3.3.

**Ler antes:** `design/README.md` (mapa do handoff) e só os componentes do handoff que a
página usa; `docs/AVALIACAO.md` §3.3.

**Arquivos-alvo:** fatia 1: `package.json`, `package-lock.json`, `astro.config.mjs`,
`postcss.config.mjs` e `tailwind.config.mjs` (removidos), `src/styles/**`,
`tools/orcamento-lighthouse.json`, e as linhas que citam `tailwind.config.mjs` como origem do tema
(`CLAUDE.md:142`, `docs/ARQUITETURA.md:19`). Todas as fatias: `src/components/**`, `src/layouts/**`,
`src/pages/**` (pt e en), `src/assets/img/**` (imagens novas, pelo `astro:assets`; ADR-006 e
`check_site.py` §13 proíbem imagem exibida em `public/`), `src/i18n/**`, `src/styles/tokens.css` e
`tools/fixtures/sem-polyfill/*` (regenerada pelo ADR-008 §7 quando o CSS muda). Fatia 2:
`tools/check_site.py` (§19, o rodapé com as 5 URLs legais). Fatia 3: `tools/check_site.py` §12. Fatia 10a: `tools/check_site.py` (§14 JSON-LD do ADR-009; §20
partição D12 da Home, D31; §21 `atualizadoEm` × tag do app), `tools/regras_apps.py` e
`tools/test_regras_apps.py` (novos), `tools/fixtures/apps/*` (novos), a linha do unittest em
`.github/workflows/pr.yml` (`deploy.yml` não muda), `tools/orcamento-lighthouse.json` (só `/404.html`),
`src/styles/legado.css` (só `.corona-glow` e `@keyframes corona-pulse`), `tools/fixtures/sem-polyfill/*`,
`src/i18n/apps.ts`, `src/i18n/home.ts` (comentário do `atualizado`), `src/assets/icones-apps.ts`,
`src/components/{Footer,Nav,Home,VerTodasApps,ListaApps}.astro`, `src/components/landing/Faq.astro`,
`src/components/paginas/Pagina{Home,EclipseGo,TopoWalk,PolePosition,LottoExpert}.astro` (descrição e
`favicon` do JSON-LD; nada mais nas landings em evolução), `src/pages/404.astro`, e as linhas do
unittest e do `check_site.py` em `CLAUDE.md` (Comandos) e `docs/ARQUITETURA.md`. Fora:
`tools/sync_legal.py` (`PP-ORIGEM-CAMINHO-01` é do WP-28) e `tools/lighthouse.py`. O convite fica de fora (ver "Plano").

**Passos:** por página: `site-ux` DESENHAR (referência no handoff, estados) → `site-dev` →
`/verify` → auditoria (`site-ux` AUDITAR + `site-qa` + `site-seo-perf`). Home depois do template
de landing (fatia 5, com o EclipseGo; D29), sem esperar as outras landings: os cards de TopoWalk,
Pole Position e LottoExpert leem o resumo de cada app da mesma fonte que a landing dele (hoje
`src/i18n/home.ts`), e mudam sozinhos quando as fatias 7 a 9 entrarem (ver "Plano"). Depois da
Home vem a 10a; as landings em evolução (7 a 9) vão para o fim, antes só da 10b (D29, complemento
de 2026-11-22).

**Critérios de aceite:**
- Tokens: nenhuma cor literal (`#…`, `rgb(`) em `src/` fora do arquivo único de tokens
  (`grep -rnE "#[0-9a-fA-F]{3,6}\b|rgb\(" src/ | grep -v src/styles/tokens.css` vazio). O
  critério antigo excluía `tailwind.config.mjs`, que fica fora de `src/`, e reprovaria os valores
  de tema que hoje vivem em `src/styles/global.css`.
- Cada landing tem exatamente as seções da anatomia, na ordem (`site-ux` AUDITAR confere
  contra o handoff e lista desvios com justificativa).
- Contraste AA em todo texto (relato do `site-ux` com os pares cor/fundo medidos).
- `check_site.py` verde; Lighthouse Accessibility ≥ 95 em todas as páginas.

**Nota do WP-09 (2026-10-15, `LOTTO-EN-ESPELHO-AUSENTE-01`):** a página legal do redesign consome
`src/content/legal/` (pt copiado do commit do app por `tools/sync_legal.py`, en traduzido; ADR-004),
não o stub legal do export do Claude Design — o export não é origem de texto legal (D7).

**Só no navegador:** todas as páginas, 360/768/1280, pt e en, contra o handoff.

**Risco:** médio — visual. Sem handoff (WP-06 não feito), D4 (B) muda o WP: a referência passa
a ser `docs/AVALIACAO.md` §3.3 e o `site-ux` decide mais do que deveria — registrar.

## Plano (site-arquiteto, 2026-11-21)

**Branch.** `feat/wp-10-redesign` é a integração do WP-10. Ela nasceu de `feat/wp-08-layout-unico`
e volta para ela. Cada fatia nasce dela (`feat/wp-10-fN-<slug>`), passa no `/verify` e volta por
`git merge --no-ff` com a mensagem `WP-10: fatia N — …`, igual ao WP-08. Assim cada fatia é um
merge revertível (`git revert -m 1`). O CI roda pelo PR rascunho #37 da integração (D13), depois
que a integração recebe o merge de `feat/wp-10-redesign`. Para ter CI a cada fatia, abra um PR
rascunho `feat/wp-10-redesign → develop` com o título `[NÃO FAZER MERGE — D13]`.

**Fora do WP-10: o convite** (`CONVITE-REDESIGN-CONTRATO-01`, agora no WP-24). O WP-10 entra no deploy único, e a
D13 congela os bytes do convite até esse deploy (`tools/contrato.sha256`, conferido no `pr.yml` e
no `deploy.yml`). Um convite redesenhado aqui reprova o próprio deploy. O redesenho é o WP-24
(resposta 6, 2026-11-21), que depende do WP-23 e sai num `/release` próprio depois do deploy único,
com o parse de `?d=` intocado, os `og:*` preservados e o teste com link real.

**Fora do WP-10 também:** o card "em breve" (`GHF Kit v3` §5), porque nenhum app está em breve. E o
sinal visual do link de fallback de língua (`LINK-FALLBACK-IDIOMA-SEM-SINAL-01`), porque hoje toda
página tem pt e en e nenhum link cai na D23. O achado foi para o WP-16, o primeiro que publica uma
língua a mais.

**Regra de copy em todas as fatias (D25, resposta 2).** A copy do export é placeholder. Cada frase vem do
dicionário publicado (`src/i18n/*.ts`), do README/ASO do app ou de uma resposta do usuário. Frase
sem origem fica fora da página. Quando a página e a ficha da Play divergem, vale a ficha (D19 a).
Rótulo de interface (sumário, "ver todas", seletor) vem de `content/i18n.js` do export. O en de
cada frase nova é tradução fiel, na mesma fatia (ADR-007). Uma fatia sem en não fecha.
**Alerta:** o §5 do `check_site.py` (`tools/check_site.py:195`) reprova também a negação. "ele não
aumenta suas chances reais de ganhar" (`../lotto-expert/docs/LottoExpertContent.md:389`) tem origem e
reprova a página se copiado literal; o mesmo vale para "doesn't increase your chances" (`:198`). O
padrão não se afrouxa. Se a única fonte da frase dispara o §5, a redação é pergunta ao usuário.
**Imagens (D26, resposta 3):** uma captura real do app por funcionalidade em destaque, 3 a 5 por
landing, fornecida pelo usuário, em `src/assets/img/<app>/`. Sem mockup e sem ilustração do export.
**768 (D27, resposta 4):** home e landing usam o fluido do export; nav e footer, o ramo `t`. A
prova é o checklist de navegador.

### Fatias

1. **Stack e tokens** — **feita em 2026-11-21** (commits c2e2de8, 837d483, ee0ea3e, eb52fbe; o `/verify` e a auditoria de `site-qa`, `site-seo-perf` e `site-ux` passaram; resta o checklist de navegador, que é do usuário). (D24 A, ADR-008, que substitui o ADR-003). O Tailwind 4 entra pelo
   `@tailwindcss/vite`, e os tokens ficam em `@theme`. Os tokens vêm do `GHF Kit v3` (inclusive
   `--border-strong` #66738D) e da D11 (`--success` e `--success-surface`). Também entram
   `--app-acc`, `--app-acc-edge` e `--app-acc-light` por app e os tokens de papel da legal. Tudo
   fica num arquivo só, `src/styles/tokens.css`. Os temas antigos (`[data-tema=…]` em `global.css`)
   ficam como camada de legado até a fatia 10b, para que as páginas ainda não redesenhadas
   continuem montando. O `cssTarget` vai ao piso novo (Safari 16.4, Chrome 111, Firefox 128) e o
   `orcamento-lighthouse.json` é remedido. A paridade das páginas ainda não redesenhadas não é
   critério (ADR-008 §5); o build, o `check_site.py --raiz dist` e o html-validate são.
   **Achados:** `TAILWIND3-NPM-AUDIT-01` (`npm audit` sem os 7 avisos), `SUCCESS-DOIS-VALORES-01`,
   `HOME-BOTAO-EMERALD-CONTRASTE-01` (o esmeralda sai do sistema, brief §10).
   **Bloqueio:** nenhum. **Copy:** nenhuma.
2. **Casca: `Base`, `Nav`, `Footer`, `SeletorIdioma`, `SugestaoIdioma` e um `Logo.astro` novo.** **Feita em 2026-11-22** (commits 8999f11, 872c0ef, 0ee743c; branch `feat/wp-10-fatia-2`). Auditorias de `site-qa`, `site-seo-perf` e `site-ux`: nenhum achado alto; os médios (ordem do foco no rodapé, WCAG 2.4.3; "Pular" saltando o `<h1>` das legais) foram corrigidos. Medidas: rodapé a 360 de 1432 para 871 px, a 768 de 1108 para 687 px (contato em linha própria e coluna ao lado da marca vazia: `RODAPE-ORDEM-M-T-01`, WP-19); LCP de `/` de 2,56 para 2,33 s (o elemento mudou de `<img>` para `<span>`; remedir na fatia 6); orçamento cumprido sem `--medir`; axe sem nó da casca. `/verify` passou (`lychee` só no CI). **Checklist de navegador das fatias 1 e 2 aprovado pelo usuário em 2026-11-22** ("gostei bastante do resultado, passei pelas telas todas", Chrome, pt e en, 360/768/1280): coluna vazia do rodapé a 768 aceita ("pode ficar"); faixa de idioma conferida em inglês. Safari não testado (Linux).
   Ramos 360, 768 e 1280 de `Site Nav` e `Site Footer`. Seletor segmentado PT/EN. Foco visível e
   alvos de 44 px. O logo fica num componente só. Até existir a arte, ele usa o PNG atual. Pela
   WCAG 1.4.3, logotipo não tem exigência de contraste. A troca da arte depois é um arquivo. O
   rodapé não leva "Este site não usa rastreadores nem cookies" (depende da D3) nem "Como tratamos
   dados" (não há página para esse link).
   **Achados:** `SELETOR-2-LINGUAS-FORA-DO-HANDOFF-01`, `LANG-SWITCH-ALVO-01` (resto),
   `ALVOS-DESKTOP-ABAIXO-44-01`, `FOOTER-HOVER-BOLD-01`, `LOTTO-NAV-CONTATO-CONTRASTE-01`,
   `RODAPE-360-ALTO-01` (revisitar), a parte do rodapé de `LOTTO-CONTRASTE-AA-01` e de
   `A11Y-LH-BASELINE-WP12-01` (o `h4` do rodapé).
   **Bloqueio:** nenhum. O 768 de nav e footer está no checklist do WP-19. Se esse checklist achar
   defeito, ele é corrigido nesta fatia. **Copy:** nenhuma.
   **Respostas do usuário (2026-11-22, "segue o recomendado"): as oito perguntas da especificação do
   `site-ux` (DESENHAR) ficam na opção (A).**
   1. Pílula "Contato" do nav: sai (`GHF Kit v3` "Nav sem CTA: o botão da Play é do hero"). "Contato"
      vira link comum. Fecha `LOTTO-NAV-CONTATO-CONTRASTE-01` por remoção.
   2. Segmento da língua atual: fundo `raised` mais `ring-1 ring-inset ring-border-strong` (3,30:1).
      Só o fundo dá 1,20:1 e reprova o 1.4.11.
   3. Seletor de 2 línguas: segmentado em `<a>` (troca de língua é navegação; funciona sem JS e é o
      que o §9 do `check_site.py` conhece), não `<button aria-pressed>` como no handoff.
   4. Faixa de sugestão de idioma: fica fixa embaixo (desenho do WP-15, CLS 0), com os tokens novos.
      Não vai para o topo em fluxo como no handoff.
   5. Acento sem app: só `--app-acc: var(--color-brand)` no `:root` de `tokens.css`. `-light` e
      `-edge` sem app ficam indefinidos até uma fatia ter consumidor.
   6. Ativo do botão primário: `color-mix(in oklab, acento 88%, black)` em `tokens.css` (4,98 / 5,21 /
      7,16 / 4,80 com texto `--bg`). O Claude Design confirma na próxima rodada. Fecha
      `BOTAO-ATIVO-CONTRASTE-01`.
   7. Rodapé segue o handoff: saem "Desenvolvido com ♥ por especialistas.", as colunas
      "Institucional" e "Transparência & Políticas" (as 5 URLs legais ficam na coluna de cada app) e
      os ícones circulares (redes viram texto com seta). A linha de baixo fica só com o ©.
   8. "Pular para o conteúdo": entra como componente novo (`PularConteudo.astro`, chave `pular`, pt e
      en), para o `<main id="conteudo">` de cada página. Não está no handoff: é candidato a voltar ao
      Claude Design.
   **Fixture do `sem-polyfill` regenerada (ADR-008 §7, 2026-11-22).** As classes da casca mudaram o
   CSS de `src/`; `GHF_SEM_POLYFILL_FIXTURE=tools/fixtures/sem-polyfill npm run build` regravou
   `entrada.css` (95 580 → 101 216 bytes) e `saida.css` (81 494 → 87 440). As três conferências: o
   `npm run test:css` passa (21 de 21); o CSS publicado não tem nenhum dos dois marcadores (§18 do
   `check_site.py` verde); o plugin continua tirando o mesmo tanto (14 086 → 13 776 bytes, 14,7% →
   13,6% da entrada). No diff dos seletores da saída, saem 39 (o Nav, o Footer e o seletor antigos)
   e entram os da casca; nenhum seletor some sem motivo.
   **Correções da auditoria (2026-11-22, sobre 872c0ef).**
   - **Ordem do rodapé em m e t (desvio do `Site Footer`).** O handoff mostra marca → contato →
     apps em m e t, e o DOM único (marca → apps → contato, para os apps virarem colunas em d) só
     reproduzia isso com `order-last`, o que punha o Tab fora da ordem visual (WCAG 2.4.3). O
     `order-last` saiu: a ordem visual é a do DOM em toda largura. Medido em Chrome headless:
     blocos na ordem marca → LottoExpert → TopoWalk → Pole Position → EclipseGo → contato a 360,
     768 e 1280, e o Tab a 360 percorre o rodapé nessa ordem. A 360 a altura não muda (871 px na
     home pt, 829 en, 915 Pole Position, 827 política do LottoExpert); a 768 sobe de 519 para 687
     px, porque o contato deixa a coluna ao lado da marca e vai para uma linha própria. Para o
     Claude Design: `RODAPE-ORDEM-M-T-01`.
   - **Hero legal dentro do `<main id="conteudo">`.** O "Pular para o conteúdo" saltava o `<h1>` e a
     data das 10 legais, e o axe acusava `region`. Só estrutura: o texto visível do `<main>` de cada
     legal é o de antes mais o do hero (comparado nas 10 páginas, pt e en); o `<h1>` está dentro do
     `<main>` nas 10; axe 4 (`region`, `landmark-one-main`, `bypass`, `skip-link`) sem violação a 360
     e 1280.
   - `<main id="conteudo" tabindex="-1">` nas 11 páginas (o Safari só move o foco para destino
     focável), com `focus-visible:outline-none` para o contorno não cobrir a página inteira. Medido:
     Tab + Enter no "Pular" deixa o foco no `<main>`.
   - A prop `prefixoAncora` saiu do `Footer.astro` e das 11 chamadas.
   - Fixture do `sem-polyfill` regenerada de novo (ADR-008 §7): `entrada.css` 101 216 → 101 279 e
     `saida.css` 87 440 → 87 503 bytes (sai `order-last`, entra `focus-visible:outline-none`); o
     `test:css` passa, o §18 fica verde e o plugin tira o mesmo tanto (13 776 bytes, 13,6%).
   - `check_site.py` §19: todo `<footer>` de `dist/` tem link para as 5 URLs legais na língua da
     página. Provado com mutação numa cópia de `dist/` (link do termos tirado de `index.html` e da
     política do EclipseGo tirado de `en/topowalk.html`): ❌ 2 erros, um por página; a cópia foi
     apagada.
   - **LCP de `/`.** Caiu de 2,56 para 2,33 s (mediana do `lighthouse.py`) porque o elemento LCP mudou do `<img>` do logo para o
     `<span>` "GHF Software", não por otimização: o observado sem throttle não melhorou. Remedir na
     fatia 6.
3. **Legal: `LegalLayout`, 10 páginas.** **Feita em 2026-11-22** (commits 1dfe3bf e 6f5bf3e; branch `feat/wp-10-fatia-3`, não enviada; o `risco` do WP segue `medio`, a fatia é alta). Auditorias de `site-qa`, `site-seo-perf` e `site-ux`: nenhum achado alto; os médios foram corrigidos (ênfase restaurada, decisão (A); troca de idioma mantém `#secao-N`; §12 do `check_site.py` confere âncoras e caixas; parágrafo quebrado do item 10 do plano consertado). Medidas: acessibilidade das legais de 96 para 100 (LottoExpert e TopoWalk); LCP das legais +~80 ms (1,73-1,88 para 1,80-1,95 s; o elemento é um `<p>` do corpo); +2 a 5 KB por página (sumário duplicado); CSS 86,7 para 81,9 KB (antes das caixas); `<head>`, `sitemap` e `id` das seções idênticos; `.legal-corpo` idêntico byte a byte nas 10 páginas; `src/content/legal/` intocado; `sync_legal --check` igual ao de antes. `/verify` passou (`lychee` só no CI). Resta o checklist de navegador, que é do usuário. Safari não testado.
   Papel claro, largura de leitura, sumário (recolhível
   abaixo de 1024 px, lateral a partir de 1024 px) e data no topo. A troca de idioma mantém
   `#secao-N`. O texto vem de `src/content/legal/` e não é tocado. A prova é `sync_legal.py
   --todos --check` igual antes e depois, mais o texto extraído do corpo de cada página legal em
   `dist/` igual antes e depois. A fatia tem `risco: alto`, porque toca 5 URLs contratuais e texto
   legal, e o `site-legal` participa.
   **Achados:** `LEGAL-TABELA-MONO-01`, `TW-CONTRASTE-01`, `LEGAL-LINK-CONTRASTE-01`,
   `LEGAL-LE-SLOGAN-CONTRASTE-01`, `TABELA-LEGAL-ANEL-DISCRETO-01` (revisitar) e a parte legal de
   `A11Y-LH-BASELINE-WP12-01`.
   **Bloqueio:** nenhum. **Copy:** nenhuma. Os rótulos de interface vêm de `content/i18n.js`.
   **Respostas do usuário (2026-11-22, "pode seguir com as recomendações"): as perguntas da
   especificação do `site-ux` (DESENHAR) ficam na opção (A).**
   1. Selo "Documento Legal" do hero: sai (o handoff não o tem; o título e o app já dizem que é
      legal). A chave `selo` sai de `legal.ts`.
   2. Aviso "em divergência, prevalece a versão em português" no en: omitido. A cláusula nasce no
      repositório do app (D8 b1): `PREVALENCIA-PT-EN-MD-01`.
   3. Seletor pt/en no hero: omitido; o do Nav (fatia 2) basta.
   4. Sumário estático, sem JS (sem realce da seção atual).
   5. Sumário sempre visível, a mesma anatomia nas 5 páginas (inclusive o EclipseGo, com 8 seções).
   6. Nenhum acento por app no corpo nem no hero, como o handoff; o `data-app` dá o acento da casca.
   7. Impressão: CSS mínimo — sem Nav, Footer, sumário e voltar; fundo branco; sem a faixa de URL.
   8. Literais: `--color-paper-chip` (#ECEBE7) e `--color-paper-raised` (#FFFFFF) entram em
      `tokens.css`; raio `--radius-ctl` (8) no lugar de 10 px, `h2` em `text-h2` (24/32) no lugar
      de 26/34, tabela em `text-small` (14/22) no lugar de 15/23. O Claude Design confirma na
      próxima rodada (`LITERAIS-SEM-TOKEN-LEGAL-01`).
   A edição do §12 do `check_site.py` (o corpo legal termina em `data-legal-voltar`, não mais no
   `<div class="max-w-4xl …">` que saiu) foi autorizada nesta fatia, sem afrouxar a regra.
   **Fixture do `sem-polyfill` regenerada (ADR-008 §7, 2026-11-22).** O bloco "Texto legal por tema"
   e os temas `[data-tema='*-privacy']`/`lottoexpert-terms` saíram do CSS; `entrada.css` 101 279 →
   94 648 e `saida.css` 87 503 → 82 424 bytes. O `npm run test:css` passa (21 de 21), o §18 fica
   verde, e o plugin tira 12 224 bytes (12,9%) em vez de 13 776 (13,6%): saem com os temas as
   reservas de opacidade (`bg-gray-800/50`, `bg-lime-900/10`, `hover:bg-gray-800/50`) que só as
   legais usavam. No diff dos seletores da saída, saem 59 (os temas e o texto legal antigos) e entram
   67 (o layout novo e o `.legal-corpo` de papel); nenhum seletor de outra página sai.
   **Correções da auditoria (2026-11-22, sobre 1dfe3bf).** Nenhum achado alto.
   - Ênfase restaurada (opção (A) do usuário), só por CSS e com tokens de papel: o `.legal-corpo`
     leva `data-doc` (do caminho da página), e o bloco "Texto legal" de `global.css` põe caixa
     (`bg-paper-chip`, barra `border-paper-link`) nas 3 notas de §2 e no "Dado local" de §9.2 (sem
     barra) da privacidade do LottoExpert, e no item do CVV 188 de §3 dos termos. O §12 do
     `check_site.py` ganhou `CAIXAS_LEGAIS`: cada alvo tem de começar por "Nota sobre"/"Note on" ou
     "Dado local"/"Local data", e o de §3 conter "188". Provado com mutação numa cópia de `dist/`
     (nota trocada, 188 tirado, `data-doc` tirado, parágrafo a mais): ❌ um erro por mutação. A
     caixa não tem referência no handoff: `LEGAL-CALLOUT-SEM-HANDOFF-01` (WP-20).
   - A troca de idioma mantém `#secao-N` (`Legal LottoExpert.dc.html:151`): o script da faixa de
     idioma copia o `location.hash` para o link `data-troca-idioma` no clique. Sem JS, vai ao topo.
   - §12: todo `href="#x"` da página legal tem `id="x"` nela (provado com um `id` tirado: ❌).
   - Espaço entre o rótulo e a data no chip (o texto extraído saía "atualização:13").
   - A sombra do "Pular para o conteúdo" só com o foco: fora da tela, ela vazava no canto de cima,
     visível sobre o papel.
   - Fixture do `sem-polyfill` regenerada de novo (ADR-008 §7): `entrada.css` 94 648 → 96 042 e
     `saida.css` 82 424 → 83 818 bytes; entram os 3 seletores das caixas e o `focus:shadow-pop`, nada
     sai; o plugin tira o mesmo tanto (12 224 bytes); `test:css` 21 de 21.
4. **404.** `404.dc.html`, só pt, com o texto atual. **Feita em 2026-11-22** (commits 1f6c207 e 27700db; branch `feat/wp-10-fatia-4`, não enviada). `404.astro` segue `404.dc.html` da rodada 3: duas colunas a partir de 1024; lista dos 4 apps com ícone por `astro:assets`, quadradinho `bg-app-*`, link da landing e link "Privacidade" com `sr-only` do nome. Tokens no lugar de `brand.*`. A copy atual fica; o eyebrow, o h1 e os parágrafos do export ficam fora (D25). `tema="ghf"` segue porque o `Base` ainda exige a prop. Desvios do export aceitos pelo `site-ux`: `anel-foco-interno` em vez de offset +2 (a `ul` tem `overflow-hidden`), sem `scale(1.06)` no ícone, colunas em `lg` em vez de `auto-fit minmax(420px)`, `first:border-t-0` (o export tem linha dupla no topo), `loading="eager"`. Auditorias de `site-qa`, `site-ux` e `site-seo-perf`: nenhum achado alto nem médio. Medidas na 404 (Lighthouse mobile, mediana de 3): Performance 99, Acessibilidade 100, Boas práticas 100, LCP 1,80 s, CLS 0, 148 KB no total e 14 KB de imagem (os ícones somam 3,1 KB no 1x e 6,4 KB no 2x). Orçamento cumprido em todas as páginas. Fixture do sem-polyfill regenerada. `/verify` passou (`lychee` só no CI). Resta o checklist de navegador, que é do usuário.
   **Achados:** `APPS-LISTA-DUPLICADA-01`, `ORCAMENTO-404-FROUXO-01` (ambos na fatia 10a). **Bloqueio:** nenhum. **Copy:** nenhuma.
5. **Template de landing e EclipseGo** (D29: o template nasce no EclipseGo, não no LottoExpert). **Feita em 2026-11-22** (commits f59a8c7, e8bad59 e db8f931; branch `feat/wp-10-fatia-5-eclipsego`, não enviada). Nenhuma auditoria trouxe achado alto.
   Os componentes `src/components/landing/*` são os de `Landing App.dc.html` (rodada 3, `?app=eclipse`):
   hero, funcionalidades, "ver todas" (D12), prova, planos, privacidade, FAQ e CTA. O conteúdo de cada
   app tem um formato só, em `src/i18n/<app>.ts`. O link da Play vem de `src/i18n/apps.ts`. O formato e
   os componentes admitem blocos opcionais (o aviso de jogo responsável e os blocos da D1), mas esses
   blocos só entram na fatia 9; aqui nenhum app os consome. Seção sem conteúdo com origem (D25) não
   aparece, sem placeholder. `EclipseGo.astro` e `PaginaEclipseGo.astro` passam a montar o template.
   **Achados:** `ECLIPSE-ICONE-OFFLINE-01` e `ECLIPSE-ICONE-WIFI-SLASH-01` (o ícone
   de `Landing App?app=eclipse`; ícone de fora do FA entra com a licença ao lado),
   `ECLIPSE-EN-ROTULOS-PT-01`, a parte EclipseGo de `EXPORT-COPY-SEM-ORIGEM-01` ("Sem backend" e
   "Nenhuma chamada de rede" só entram se o README do app disser), a parte EclipseGo de
   `LANDINGS-URL-E-PLAY-01`, `BOTAO-ATIVO-CONTRASTE-01` (medir o 88% no navegador).
   **Topo:** recalcular o topo e recolocar o CTA da Play acima da dobra a 1280×720; com o nav em
   fluxo desde a fatia 2, o CTA do EclipseGo sai da dobra.
   **URL e deploy:** nenhuma URL contratual muda. `/eclipsego.html` não é contratual;
   `/eclipsego-privacy.html` é, e a fatia não toca nela nem no `LegalLayout`. Sem mudança de deploy
   nem de stack. **Copy:** a publicada em `src/i18n/eclipsego.ts`, o `docs/ECLIPSE_GO_README.md` e o
   `../eclipse-go/README.md` (o app não tem ASO); frase sem origem fica fora (D25).
   **Imagens (D26):** `src/assets/img/eclipsego_screenshot.png` é a imagem do hero e
   `src/assets/img/eclipsego_phone_screen.png` é a captura de funcionalidade (resposta do usuário em
   2026-11-22: "servem pois o eclipse go não teve nem tem mudança prevista, as telas são as mesmas";
   D29).
   **Entregue (2026-11-22).**
   - **Template:** `src/components/landing/*` (Landing, Secao, CtaPlay, Hero, Funcionalidades,
     VerTodas, Prova, Planos, PlanosNiveis, PlanosGratisPro, NotaPlanos, Privacidade, Faq, CtaFinal,
     Aviso). **Formato único:** `ConteudoApp` em `src/i18n/landing.ts`, com `exigeEspelho` (pt é a
     base) e `itensNav`.
   - **EclipseGo:** `eclipsego.ts` migrou para o formato. O `resumo` é cópia de `home.ts` até a
     fatia 6. Saíram "Como funciona" e a stack.
   - **Copy (D25 e respostas do usuário na D29):** 3 destaques, só o primeiro com captura
     (`eclipsego_phone_screen.png`); o `eclipsego_screenshot.png` fica só no hero. A `meta` é "100%
     offline · Android 8.0 ou superior · Grátis". O FAQ tem 4 perguntas (anos de 2017 a 2047; 139
     eclipses em `eclipses.json`).
   - **Achados resolvidos:** `ECLIPSE-ICONE-OFFLINE-01` e `ECLIPSE-ICONE-WIFI-SLASH-01` (o template
     não tem card com ícone: saem por remoção); `ECLIPSE-EN-ROTULOS-PT-01` (os `alt` estão em inglês
     e avisam que a interface é em português); as partes EclipseGo de `EXPORT-COPY-SEM-ORIGEM-01` e
     de `LANDINGS-URL-E-PLAY-01`; `BOTAO-ATIVO-CONTRASTE-01` no EclipseGo (o ativo dá 4,80:1, medido
     no Chrome headless pelo `site-ux`; os outros apps medem nas fatias 7 a 9).
   - **Desvios aceitos pelo `site-ux`:** `Landing` recebe `Record<Idioma, ConteudoApp>`;
     `exigeEspelho` tem um 3º parâmetro; `nav_planos` e `nav_gratis_pro` existem em `ui.ts`; a
     tabela de planos fica em `<section tabindex=0 aria-label>`, exigência do html-validate;
     `NotaPlanos` foi criado e a `Secao` ganhou props; o hero usa `wrap-break-word`, widths
     360/560/720/1024 e `mx-auto` com `max-w-[560px]`.
   - **Desvio de escopo (autorizado pelo usuário nesta sessão):** `tools/orcamento-lighthouse.json`
     foi remedido para `/eclipsego.html`: 248 687 B no total e 59 262 B de imagem (o medido + 20%,
     regra do WP-12). O arquivo está fora dos alvos da fatia, mas a doc do `lighthouse.py` manda o
     novo número entrar no mesmo PR.
   - **Medidas em `/eclipsego.html`:** perf 99, a11y 100, bp 100, seo 100, LCP 2,10 s, CLS 0; 202 KB
     no total, 48 KB de imagem. A 1280x720 o CTA do hero termina em y=591 (pt) e y=576 (en) e a
     faixa de idioma começa em 634: o CTA fica acima da dobra.
   - **Verificação:** o `/verify` passou, menos o `lychee` (não instalado; o CI roda). A fixture do
     sem-polyfill foi regenerada.
   - **Achados novos:** `LANDING-ESPELHO-SEM-TESTE-01` (fatia 7), `CORONA-GLOW-ORFAO-01` (fatia 10a),
     `HERO-ASPECT-RETRATO-01` (fatias 7 e 8), `FUNC-SEM-IMAGEM-METADE-VAZIA-01` e
     `ECLIPSE-OG-IMAGE-442-01` (WP-20), `FAQ-SINAL-ABERTO-01` e `LANDING-JSONLD-CAMPOS-01` (fatia
     10a), `HERO-H1-SEM-PALAVRA-CHAVE-01` (fatia 10b; decisão de copy do usuário).
   **Checklist de navegador (usuário):** ver `handoff.md`, seção 3.
   **Bloqueio:** nenhum. O EclipseGo é o único app estável; os outros três estão em evolução.
6. **Home.** **Feita em 2026-11-22** (commits 20649c6, a4d30b4 e 1f69780; branch `feat/wp-10-fatia-6-home`, não enviada). Nenhuma auditoria trouxe achado alto. Os cards seguem a ordem do brief §10 e a regra da D12. A lista "ver todas" fica vazia
   enquanto os 4 apps forem destaque. Cada app em `apps.ts` ganha um campo de data da última
   atualização, com comentário de origem (tag de release no repositório do app).
   **Fonte do card (D29, complemento de 2026-11-22):** o card do EclipseGo lê o `resumo` de
   `src/i18n/eclipsego.ts` (`ConteudoApp`), e as chaves do EclipseGo saem de `home.ts`; os cards de
   TopoWalk, Pole Position e LottoExpert leem `src/i18n/home.ts` até a landing de cada um migrar
   para `ConteudoApp` (fatias 7 a 9), que move o texto do card para o `resumo` do app.
   **Achados:** `INDEX-LOTTO-DESC-DIVERGE-01`, `HOME-ALT-DESCREVE-FUNCIONALIDADE-01`,
   `HOME-STACK-SELOS-CONTRASTE-01`, `DESTAQUE-LIMIARES-INVENTADOS-01`.
   **Bloqueio:** o texto do card do LottoExpert, se a fonte não tiver (D25). O 768 está decidido
   (D27). Quem desbloqueia: o usuário. O WP-19 não bloqueia a home.
   **Entregue (2026-11-22; copy pela D30).**
   - **Home:** `Home.astro` reescrita contra `Home.dc.html`: hero só com texto, grade `#portfolio` com
     4 cards na ordem do brief §10, e as seções Sobre e Privacidade. `VerTodasApps.astro` (sem desenho
     no handoff; não aparece hoje) e `src/assets/icones-apps.ts`. `home.ts` tipado, com os textos dos
     cards em `resumos.<app>`; a lista das chaves removidas está no commit a4d30b4.
   - **`apps.ts`:** campos `pagina`, `privacidade`, `atualizadoEm` (tag de release de cada app:
     LottoExpert v2.05.03 2026-10-12, TopoWalk v4.4.0 2026-10-29, Pole Position v2.2.0 2026-10-16 em
     `../pole-position-app`, EclipseGo v1.0.1 2026-07-26) e `indisponivel?`. Mais `ORDEM_APPS`,
     `particionarApps(hoje)` (D12 no build), `hojeDoBuild()` (`GHF_HOJE`, só para teste: validado e
     barrado com `CI`/`GITHUB_ACTIONS`) e `dataCurta` (locale do `idiomas.json`).
   - **Tag no app:** a v1.0.1 do EclipseGo é leve. O agente a criou e enviou em 2026-11-22, com
     autorização do usuário, sobre `f5c1d6b` (ponta da main, sem mudança de código desde o
     `versionName` 1.0.1).
   - **Desvios de escopo (autorizados):** `tools/test_sem_polyfill.mjs`, teste 6: a régua "saída <
     90% da entrada", que dependia do CSS do site, virou "a entrada tem os dois polyfills e a saída é
     menor" (decisão do usuário; o `site-qa` confirmou que não é mais fraca: plugin no-op derruba 3
     testes). `tools/orcamento-lighthouse.json`: o teto de `"/"` só baixou, para o medido + 20% (184
     844 / 18 234 B).
   - **Medidas em `/`:** perf 99, a11y 100, bp 100, seo 100, LCP 1,80 s (elemento `<h1>`; era 2,33 s
     no logo), CLS 0, 150 KB (15 KB de imagem). CSS publicado 87,7 -> 73,2 KB. Pelo `site-ux` em Chrome
     headless: grade 1/2/2/4 colunas (360/768/1024/1280), sem card órfão, h1 em 2 linhas, alvos >= 44
     px, menor contraste 5,97. Regra D12 exercitada com `GHF_HOJE`.
   - **Achados resolvidos:** `HOME-ALT-DESCREVE-FUNCIONALIDADE-01` (capturas saíram),
     `ALVOS-DESKTOP-ABAIXO-44-01` (o Play tem 44 px), `HOME-BOTAO-EMERALD-CONTRASTE-01`,
     `HOME-STACK-SELOS-CONTRASTE-01` (por remoção, D30 (2)), `DESTAQUE-LIMIARES-INVENTADOS-01`
     (regra D12 implementada), a parte da home de `A11Y-LH-BASELINE-WP12-01` e
     `INDEX-LOTTO-DESC-DIVERGE-01` na home (D30 (3)); o texto longo do LottoExpert fica para a fatia 9.
   - **Achados novos:** `LITERAIS-SEM-TOKEN-HOME-01`, `HOME-VER-TODAS-SEM-DESENHO-01`,
     `HOME-GRADE-3-CARDS-01`, `PRIV-NOME-ACESSIVEL-ORDEM-01`, `HOME-OG-IMAGE-677-01` (WP-20);
     `APPS-ATUALIZADO-EM-SEM-CHECK-01`, `HOME-ORDEM-SEM-CHECK-01`, `ICONES-APPS-DUPLICADOS-01`,
     `BUILD-RELOGIO-NAO-REPRODUTIVEL-01`, `SOBRE-REGIAO-ENGLOBA-PRIVACIDADE-01`,
     `ROTULO-DATA-DUAS-FONTES-01`, `ORGANIZATION-JSONLD-MINIMO-01` (fatia 10a);
     `HOME-ICONES-ORFAOS-01`, `CSS-BUNDLE-NOME-FOOTER-01`, `HOME-VOCABULARIO-TECNICO-01` (fatia 10b);
     `HOME-X-DEFAULT-EN-01` (WP-18); `CLAUDE-MD-POLE-CAMINHO-01` (WP-28).
   **Checklist de navegador (usuário):** ver `handoff.md`, seção 3.
7. **TopoWalk** (pt e en; as outras línguas são do WP-18). **Achados:** `TOPO-PT-HTML-DIVERGE-01`,
   `TOPO-CONTRASTE-AA-01`, a parte TopoWalk de `LANDINGS-URL-E-PLAY-01`. **Topo:** recalcular o
   topo e recolocar o CTA da Play acima da dobra a 1280×720 (nav em fluxo desde a fatia 2).
   **Bloqueio:** as 4 capturas (D26; o app está em evolução). Quem desbloqueia: o usuário.
   **Feita em 2026-11-25** (commits `fa20ee7`, `66612f7`), na direção do WP-30, com base na `master` do app
   (TopoWalk v4.4.0, `cfbff63`) e capturas reais do emulador (`topowalk-api34`, no Ibirapuera).
   Decisões do usuário: RTK em "todas" como Beta; Pro sem preço; laudo na p1; frase de privacidade
   da política; FAQ com "sequencialmente" e locação "(Pro)"; hero = painel; card da Home como imagem
   escura. Achados de app: `TOPO-APP-*` (notas). Falta o checklist de navegador.
8. **Pole Position.** **Achados:** `POLE-PT-HTML-DIVERGE-01` (vale o que a política do app diz
   sobre o Firebase), `POLE-EN-ROTULOS-PT-01`, `POLE-PRINTS-2X-01`, `POLE-MOCKUP-CURSOR-01`.
   **Topo:** recalcular o topo e recolocar o CTA da Play acima da dobra a 1280×720 (nav em fluxo
   desde a fatia 2).
   **Bloqueio:** 2 capturas (D26; o app está em evolução) e as capturas em 2× para `POLE-PRINTS-2X-01`. Quem desbloqueia:
   o usuário. O preço e a faixa etária vêm da ficha pública da Play, lidos como na D17, e não
   bloqueiam.
   **Feita em 2026-11-25** (commits `8afc42b`, `46a7f56`), na direção do WP-30, com base na `master` do app
   (Pole v2.2.0, `0f65baa`) e capturas reais no emulador Google Play novo `pole-play34`, com circuito
   fictício no Anhembi. Decisões do usuário: sem offline, 10 Hz, Bluetooth nem tabela; hero = painel;
   destaque "Painel ao vivo" / "Live dashboard"; resumo da Home pela ficha da Play. Ajuste futuro:
   traçado com o contorno de Interlagos (`POLE-TRACADO-INTERLAGOS-01`). Falta o checklist de navegador.
9. **LottoExpert** (D29: consome o template da fatia 5). Entram os blocos opcionais do template: o
   aviso de jogo responsável e os blocos da D1 (Teimosinha e prestação de contas do bolão).
   **Achados:** `FEATURES-SELO-PREMIUM-01`, `TEIMOSINHA-FORA-DA-TABELA-01` (o limite vem de
   `FreemiumConfig.kt`), `LOTTO-CONTRASTE-AA-01` (violeta), `LOTTO-EN-ROTULOS-PT-01`,
   `LOTTO-COPY-VANTAGEM-01`, `LOTTO-PT-HTML-DIVERGE-01`, `LANDINGS-RESIDUO-RODADA-2-01`, a parte
   LottoExpert de `EXPORT-COPY-SEM-ORIGEM-01` e de `LANDINGS-URL-E-PLAY-01`.
   **Topo:** recalcular o topo e recolocar o CTA da Play acima da dobra a 1280×720. Com o nav em
   fluxo desde a fatia 2, o CTA do LottoExpert sai da dobra.
   **Bloqueio para fechar (não para começar):** a copy que falte na fonte (D25) e as capturas
   das funcionalidades destacadas (D26). O repositório só tem o mockup do hero e os logos das loterias.
   Quem desbloqueia: o usuário.
   **Respostas do usuário (2026-11-24, versão 2.06.00 fechada, em teste interno):**
   - **Destaques (4, teto do template):** scanner, fechamento com garantia, bolão e prestação de
     contas. Teimosinha, Meu Desempenho, conferência, resultados e backup vão para `todas`, sem imagem.
   - **Capturas (D26):** o agente captura no emulador (`../lotto-expert/scripts/emulador.sh`,
     `emulator-5580`, build debug 2.06.00, Pro pelo toggle de debug), com dados de exemplo sem dado
     pessoal. Feitas: Home (hero), fechamento da Lotofácil, bolão "Turma do Trabalho" lacrado. Faltam:
     **scanner** (resolvido em 2026-11-30 com a captura do adkit, ver "Capturas da fatia 9"); **prestação de contas**
     (resolvido em 2026-11-30 no bolão #3092, sem esperar sorteio; ver "Capturas da fatia 9"). Telas da 2.06.00
     valem mesmo antes da Play; se a versão mudar, recapturar.
   - **`/en/`:** mesmas capturas em pt (o app só tem pt), com `alt` em inglês, como no EclipseGo.
   - **Topo:** título e descrição da ficha da Play (`LottoExpert: Loterias e Bolão`, D19 b), sem o
     selo "Vantagem Competitiva" — fecha `LOTTO-COPY-VANTAGEM-01`. Imagem do hero: a Home com as
     estimativas de prêmio; o `alt` descreve a tela sem falar em ganho.
   - **Meta do hero:** "Grátis, com assinatura Pro opcional · Android 8.0 ou superior" (texto do usuário).
   - **Fechamento:** 8 modalidades, como a ficha da Play (D19 a); `lottoexpert.ts:40` muda.
   - **Prestação de contas:** grátis, sem etiqueta Pro.
   **Respostas adicionais do usuário (2026-11-24):**
   - **Lead:** a descrição curta (ASO:20) mais a frase de ASO:31. "Pro", e não "Premium", na landing.
   - **Recorte do hero:** a prop opcional é autorizada; valor `50% 17%` (nome inteiro, borda dos cards
     Quina/Lotomania cortada), escolhido contra `20%`.
   - **Estrutura:** a grade de 9 logos sai; a seção "Como o app trabalha" entra. Meta: "Grátis, com plano
     Pro opcional · Android 8.0 ou superior". O scanner diz "na Lotofácil e na Mega-Sena". Linha da tabela:
     "Gerador para todas as loterias". O resumo da Home fica.
   - **Deploy único só depois da 2.06.00 na produção da Play** (nota na D13).
   **Entregue parcial (2026-11-24; commits 662e9ad e dc1dc7d, branch `feat/wp-10-fatia-9-lottoexpert`, não enviada; não fecha):**
   - `src/i18n/lottoexpert.ts` no formato `ConteudoApp`; `LottoExpert.astro` vira invólucro de `PaginaLottoExpert` (tema `ghf`).
   - `Hero.astro` ganha a prop opcional `posicao` e o `Landing` a `heroPosicao` (desvio do template, documentado). `PlanosNiveis`: espaço antes do período quando não começa com "/".
   - A Home lê o resumo de `lottoexpert.ts`; `home.ts` perde `resumos.lottoexpert`.
   - Capturas `hero`, `fechamento` e `bolao` 1080x1920 da 2.06.00 em demo mode. Removidos: mockup, `lottoexpert.png` e os 9 logos.
   - Orçamento Lighthouse de `/lottoexpert.html` (325778 / 144680) autorizado. Medido: perf 98, a11y 100, bp 100, seo 100, LCP 2,25 s.
   - Prova: build, `check_site.py` (raiz e `dist`), contrato, html-validate, unittest 42 OK, `test:css` 21 pass. `lychee` não rodou localmente (CI cobre).
   **Fatia 9 fechada no que depende de captura (2026-11-30):** scanner e prestação de contas entraram; `apps.ts` está em `v2.07.00` (WP-33, `APPS-LOTTO-2060-TAG-01` resolvido). Nada de captura falta. Resta o checklist de navegador da página inteira (recorte do hero, CTA da Play acima da dobra a 1280×720, tabela a 360, selo 18, FAQ, contraste do violeta), que entra no aceite final da 10b.
10. A fatia 10 se divide em 10a e 10b (D29, complemento de 2026-11-22). As duas ficam numa
    posição diferente da ordem: a 10a vem logo depois da 6, a 10b é a última.

    **10a. Aceite parcial** (logo depois da 6, antes das landings em evolução). Só o que não depende
    das fatias 7 a 9. **Feita em 2026-11-22** (commits 4a93d81, 4b32fd9 e 7d98a3c, mais a0b56c9 da D31; branch
    `feat/wp-10-fatia-10a-aceite-parcial`, empilhada sobre `feat/wp-10-fatia-6-home` (PR #52), não enviada). Nenhuma
    auditoria trouxe achado alto; os médios foram corrigidos em 7d98a3c (`foundingDate` e `image` estritos, parse de
    comentários em `apps.ts`, testes do §14).
    **Achados:** `ORCAMENTO-404-FROUXO-01` (reapertar o teto da 404), `APPS-LISTA-DUPLICADA-01`
    (fonte única da lista de apps em `src/i18n/apps.ts`, consumida pela 404 e pelo `Footer`),
    `FAQ-SINAL-ABERTO-01`, `LANDING-JSONLD-CAMPOS-01` e `CORONA-GLOW-ORFAO-01` (apaga só o
    `.corona-glow` de `legado.css`; a camada de legado fica até a 10b).
    Da fatia 6: `BUILD-RELOGIO-NAO-REPRODUTIVEL-01` (decisão do usuário), `APPS-ATUALIZADO-EM-SEM-CHECK-01`,
    `HOME-ORDEM-SEM-CHECK-01`, `ICONES-APPS-DUPLICADOS-01` e `ROTULO-DATA-DUAS-FONTES-01` (junto de
    `APPS-LISTA-DUPLICADA-01`), `SOBRE-REGIAO-ENGLOBA-PRIVACIDADE-01`, `ORGANIZATION-JSONLD-MINIMO-01`
    (junto de `LANDING-JSONLD-CAMPOS-01`).
    **Aceite parcial:** a tabela de contraste do `site-ux` (pares cor/fundo medidos) e o Lighthouse de
    acessibilidade ≥ 95 nas páginas já redesenhadas: as 10 legais, a 404, a Home e o EclipseGo, pt e
    en. As landings de TopoWalk, Pole Position e LottoExpert ficam de fora, porque ainda não
    migraram; entram na 10b.
    **Veredito do `site-arquiteto` (2026-11-22): aprovado, risco médio.** Nenhuma URL contratual,
    nem deploy, nem stack. O JSON-LD amplia o conjunto fechado do ADR-005 §6: entra pelo ADR-009 (só
    campo derivado de dado já publicado na página; `inLanguage` fora; `foundingDate` entra depois da resposta do usuário em 2026-11-22: "Desde 2004" é o ano de fundação). As regras D31
    e `atualizadoEm` apertam o `check_site.py` e não pedem ADR.
    **Desenho:**
    - (A) A fonte única da lista de apps é `apps.ts`. Ele ganha `termos?`, `COR_APP` (classes literais)
      e `REDES_GHF`. Footer, 404, Nav, Home e VerTodasApps leem `ORDEM_APPS`, `apps`, `iconesApps`
      e `COR_APP`. A lista da 404 e o `VerTodasApps` passam a usar um `ListaApps.astro` só.
    - (A, prova) A saída de `dist/` fica igual byte a byte (`diff -r` antes e depois).
    - (B) `ROTULO-DATA-DUAS-FONTES-01`: os dois rótulos ficam. Os fins são diferentes: o
      `rotuloData` é lido pelo parse da data legal (§4).
    - (C) O Python lê `apps.ts` por parse fechado contra falha, sem JSON gerado. O código fica em
      `tools/regras_apps.py`.
    - (C, §20) Recalcula a D12 com a data de hoje. `GHF_HOJE` vale só fora do CI. Confere os
      `<article>` de `/` e `/en/`: a ordem, a Play, o `<time>` e o resto em "Todos os apps".
      Na meia-noite UTC é aviso. A 30 dias do corte, avisa.
    - (C, §21) A `tag` vira campo de `apps.ts`. O repositório sai de `ORIGENS`. Repositório
      ausente dá aviso. Tag inexistente ou data diferente dá erro. Tag mais nova dá aviso. O Pole
      Position fica em aviso até o WP-28.
    - (D) Os testes ficam em `tools/test_regras_apps.py` e entram no `pr.yml`. A opção (c) da D31
      fica fora: pediria afrouxar a guarda do `GHF_HOJE` no CI. O `VerTodasApps` é exercitado no
      `/verify` com `GHF_HOJE`.
    - (E) JSON-LD pela mesma função nas 8 landings. É seguro nas landings em evolução, porque
      todo valor é estável ou é a `meta description` da própria página.
    - (F) Apaga `.corona-glow`.
    - (G) FAQ e Sobre/Privacidade cabem, com desenho do `site-ux`.
    - (H) A 404 fica com o medido + 20%.
    **Prova do aceite parcial:**
    - A tabela de contraste do `site-ux` em Chrome headless.
    - O Lighthouse de acessibilidade avulso, pelo `npx lighthouse` do lockfile, uma run por URL nas
      15 URLs (10 legais, a 404, `/`, `/en/` e o EclipseGo em pt e en). Nota ≥ 95 e nenhuma
      auditoria reprovada. O `tools/lighthouse.py` não muda: a régua de 95 em todas as páginas é da 10b.
    O plano completo do `site-dev` sai do arquiteto, com comandos e as mutações que têm de dar ❌.
    **Bloqueio:** nenhum. **Copy:** nenhuma.
    **Entregue (2026-11-22).**
    - **`apps.ts` fonte única** (`icone`, `tag`, `termos?`, `COR_APP`, `REDES_GHF`). Footer, Nav, 404, Home e
      `VerTodasApps` leem dali. `ListaApps.astro` é compartilhado pela 404 e pela Home, com a prop `variante`. O
      `diff -r` do `dist/` saiu vazio na refatoração, também com `GHF_HOJE`.
    - **`check_site.py`:** §20 (D31) recalcula a partição e confere os `<article>` em `/` e `/en/`, e avisa a 30
      dias ou menos do corte; §21 confere `atualizadoEm` contra a tag do repositório do app (aviso se o
      repositório não existe; erro se a tag não existe ou a data diverge); §14 confere os campos do ADR-009.
    - **`tools/regras_apps.py` e `tools/test_regras_apps.py`:** 34 testes de apps (42 com os de i18n), sobre
      `tools/fixtures/apps/`. O teste entrou em `pr.yml`, no `CLAUDE.md` e no `docs/ARQUITETURA.md`, só nas linhas
      do unittest e da verificação, com autorização do usuário.
    - **JSON-LD (ADR-009):** `MobileApplication` ganhou `url`, `description`, `image` e `offers.availability`;
      `Organization` ganhou `description`, `sameAs` e `foundingDate` "2004" (confirmado pelo usuário em
      2026-11-22; ver D30).
    - **FAQ:** o "+" vira "−" quando abre, só por CSS. Desvio documentado do export, que não troca o sinal.
    - **Home:** Sobre e Privacidade viraram duas regiões dentro de `div#sobre`. `.corona-glow` removido. Teto da
      404 de 193712 / 33006 para 170175 / 17522 B (medido + 20%). Fixture do sem-polyfill regenerada.
    - **Aceite parcial:** acessibilidade 100 nas 15 URLs já redesenhadas (10 legais, a 404, `/`, `/en/` e o
      EclipseGo em pt e en), pelo Lighthouse avulso; nenhum par de contraste abaixo de AA (tabela no apêndice
      deste WP; o menor par de texto é 5,97 e o botão ativo do EclipseGo dá 4,80); `lighthouse.py` com o
      orçamento cumprido.
    - **Achados resolvidos:** `ORCAMENTO-404-FROUXO-01`, `APPS-LISTA-DUPLICADA-01`, `ICONES-APPS-DUPLICADOS-01`,
      `FAQ-SINAL-ABERTO-01`, `LANDING-JSONLD-CAMPOS-01`, `ORGANIZATION-JSONLD-MINIMO-01`, `CORONA-GLOW-ORFAO-01`,
      `BUILD-RELOGIO-NAO-REPRODUTIVEL-01`, `APPS-ATUALIZADO-EM-SEM-CHECK-01`, `HOME-ORDEM-SEM-CHECK-01`,
      `SOBRE-REGIAO-ENGLOBA-PRIVACIDADE-01`; `ROTULO-DATA-DUAS-FONTES-01` fecha como "mantém duas fontes" (os
      rótulos medem coisas diferentes: a data da release no card e a revisão do texto legal que o §4 lê;
      comentário em `home.ts`).
    - **Achados novos:** `LISTAAPPS-VARIANTES-01` e `FAVICON-LITERAL-LEGAIS-01` (fatia 10b);
      `JSONLD-IMAGE-FAVICON-PEQUENO-01` (WP-20 ou 10b); `ORG-LOGO-NAO-QUADRADO-01` e
      `OG-IMAGE-QUADRADA-LANDINGS-01` (WP-20); `SOFTWAREAPP-SEM-RATING-01` (nota);
      `SYNC-LEGAL-DOCSTRING-GIT-01` (WP-28).
    **Checklist de navegador (usuário):** ver `handoff.md`, seção 3.

    **10b. Limpeza e aceite final** (a última fatia, depois da 9). Saem a camada de legado
    (`src/styles/legado.css`, os nomes `brand.*` e os temas `[data-tema]`). O grep de tokens fica
    vazio. A tabela de contraste e o Lighthouse de acessibilidade ≥ 95 passam a valer para todas as
    páginas. Entra o checklist de navegador completo (todas as páginas, 360/768/1280, pt e en).
    **Achados:** `CSS-ORCAMENTO-BYTES-01` (teto de CSS medido depois de sair o legado),
    `HOME-ICONES-ORFAOS-01`, `CSS-BUNDLE-NOME-FOOTER-01`, `HOME-VOCABULARIO-TECNICO-01` (decisão de copy do usuário),
    `HERO-H1-SEM-PALAVRA-CHAVE-01` (decisão de copy do usuário; sem ela o h1 fica como está) e
    `FUNC-SEM-IMAGEM-METADE-VAZIA-01` se o WP-20 não o cobrir.
    **Revisão final no site real (do WP-19, decisão do usuário em 2026-11-22):** TopoWalk em russo a 360 (se a língua existir no site até lá); home, landing e legal a 768; faixa de sugestão de idioma (fecha e não volta na sessão); foco visível em "Ver todas" e nos sociais do rodapé; selo "Publicado" distinto do verde do Pole Position.

#### Plano da 10b (parte técnica) — `site-arquiteto`, 2026-11-30

**Veredito: aprovado**, risco médio. Não toca URL contratual, deploy, stack nem texto legal. Nenhum ADR novo: aplica
o ADR-008 §5. Base medida: `5eef850`, em cópias fora do repositório (`diff` do CSS, 27 páginas, Chrome headless).

**Inventário.**
- `data-tema`: só `Base.astro` (prop `tema`, atributo no `<html>`) e 7 chamadas `tema="ghf"` (`404.astro`,
  `LegalLayout.astro` e `Pagina{Home,TopoWalk,PolePosition,EclipseGo,LottoExpert}.astro`). Nenhuma página usa outro tema.
- `brand-*`, `amber-*`, `shadow-glow*`, `glass-panel`, `text-gradient*`, `bg-grid-pattern`, `bg-tech-grid`,
  `mockup-frame`, `#navbar.scrolled`: nenhum consumidor. O `brand-*` que sobra em `src/` é comentário
  (`PaginaTopoWalk`, `PaginaEclipseGo`, `PaginaPolePosition`, `Base`, `home.ts`, `sem-polyfill.mjs`). O comentário
  de `sem-polyfill.mjs` gera a classe morta `.bg-brand-primary\/20`, porque o Tailwind varre `src/`.
- `global.css`: sem consumidor `.animate-float|fade-in-down|fade-in-up|spin-slow`, os 4 `@keyframes`, `.reveal.active`
  e `#navbar`. Continuam `.icone`, `revela`, `orn-entra`, o movimento reduzido e o texto legal.
- `check_site.py`: o §15 e o §22 não dependem de nome do legado. A regra (e) do §17 (linhas 1761-1776) procura
  `[data-tema='<página>'] [id='secao-…']` em `global.css`, onde o seletor é `[data-doc='…']` desde a fatia 3: a regra
  não casa com nada. A 10b-1 a faz ler `data-doc`.
- CSS: 59,7 KB → 55,97 KB (gzip -9: 12 036 → 10 998 B) sem o legado e sem o CSS morto.

**Efeito visual da saída do legado** (antes e depois, 12 páginas pt e en × 360, 768 e 1280, movimento reduzido, `details`
abertos): captura idêntica em 35 de 36. A que diferiu (`/` a 1280) é ruído: a repetição deu igual, e o mesmo `dist/`
contra si mesmo também diferiu numa das repetições. Estilo computado:
- muda `cursor` dos botões (`pointer` → `default`): a captura não mostra; a regra vai para `global.css` (10b-1);
- muda a cor de borda do `<hr>` legal, que tem `hidden`; nenhum elemento visível tem borda sem cor;
- `body`: as classes do `Base` já dão fundo e texto.
Cor da seta do FAQ (`path`) difere por transição no momento da leitura, não por regra.

**Subfatias** (um commit cada, nesta ordem; PRs para `feat/wp-08-layout-unico`). Fora de todas: `public/`,
`tools/contrato.sha256`, `deploy.yml`, `src/content/legal/`, copy. **Critério comum:** `npm run build`,
`check_site.py` (dist), contrato byte a byte, unittests, `npm run test:css`, html-validate e `lighthouse.py` verdes.
**Prova visual comum** (onde o `dist/` não é idêntico): `node` com `puppeteer-core` (já no lockfile pelo Lighthouse),
script fora do repositório, as 26 rotas pt e en a 360, 768 e 1280 com movimento reduzido; captura que diferir repete
3 vezes contra si mesma antes de contar como mudança; mais o `cursor` e as bordas computados.

- **10b-1. Sai a camada de legado.** Arquivos: `src/styles/legado.css` (apagado), `global.css` (`@import`, comentários e
  o bloco `@layer base` com `button:not(:disabled), [role='button']:not(:disabled) { cursor: pointer }`), `tokens.css`
  (comentário), `Base.astro` (prop `tema`, `data-tema`, comentários), `LegalLayout.astro`, `404.astro`, as 5 `Pagina*`
  (linha `tema=`, comentários `brand-*`), `home.ts` (comentário), `sem-polyfill.mjs` (só comentários),
  `tools/fixtures/sem-polyfill/*` (regenerada), `tools/check_site.py` (§17 (e)), `docs/ARQUITETURA.md:20-21`.
  Absorve `LEGADO-TEMA-LOTTOEXPERT-ORFAO-01`.
  Critérios: `grep -rnE "data-tema|legado|brand-(base|surface|primary|secondary|accent)|glass-panel|text-gradient" src/ | grep -v src/content/legal`
  vazio (a palavra "legado" aparece em texto legal copiado do app: "Migração do Pro legado" em `topowalk-privacy.pt.md`); `grep -c data-tema` zero em `dist/`; o grep de cor literal do WP vazio (inclui os comentários de
  `sem-polyfill.mjs:12,15`, que hoje casam); mutação: `[id='secao-9-2']` → `[id='secao-99']` em `global.css` reprova no
  §17. Prova visual comum, sem diferença além do `<hr>` oculto; `cursor: pointer` nos 2 tipos de botão.
- **10b-2. Ícones e CSS órfãos** (`HOME-ICONES-ORFAOS-01`). Arquivos: `src/icons/fa/**`, `Icon.astro`, `global.css`,
  `tools/fixtures/sem-polyfill/*`, o aviso de licença se citar `brands/`. Saem **64** de `solid/` (não 62: o grep sem
  tirar comentário conta nome citado em comentário) e os **14** de `brands/`, `camera.svg` incluso. Ficam 11: `arrow-left`,
  `calendar-days`, `check` (só `SeletorIdioma`, ramo não renderizado hoje), `chevron-down`, `cloud`, `gauge-high`,
  `location-crosshairs`, `microchip` (em uso em `iconesAreas`; o achado o dava como órfão), `mobile-screen-button`,
  `receipt`, `shield-halved`. Sem `brands/`, a prop `conjunto` sai; `titulo` sai se seguir sem consumidor. Sai o CSS morto
  do inventário. `LICENSE.txt` fica.
  Critérios: build passa (nome ausente falha o build); `dist/` igual ao da 10b-1, fora o CSS e o hash dele no HTML
  (`diff -r` depois de normalizar o nome); `grep -E "animate-(float|fade-in|spin-slow)|\.reveal|#navbar"` vazio em `src/`.
- **10b-3. Fonte única e guarda de copy.** `FAVICON-LITERAL-LEGAIS-01` (`favicon={apps.<app>.icone}` nas 8
  `Pagina*{Privacy,Terms}.astro`), `FONTES-LOTTO-SEM-LANDING-01` (`PaginaLottoExpert.astro` e
  `src/components/landing/*.astro` em `FONTES_LOTTO`, `check_site.py:389`, por glob que falha se vazio) e
  `README-TERMOS-TOPO-ECLIPSE-01` (`README.md`: termos de TopoWalk, EclipseGo e também Pole Position).
  Critérios: `dist/` **igual byte a byte** (`diff -r`); `grep -rn 'favicon="/assets' src/components` vazio; mutação:
  "maximize" num comentário de `landing/Hero.astro` reprova e reverte; as 8 URLs legais do README existem em `dist/`.
- **10b-4. Teste do espelho das landings** (`LANDING-ESPELHO-SEM-TESTE-01`). Arquivos: `tools/test_landing.mjs` e
  `tools/fixtures/landing/*` (novos), `src/i18n/landing.ts` (acusar chave de `imagens` sem consumidor e item com `icone`
  e `imagem`), `package.json` (`test:landing`), `.github/workflows/pr.yml` (uma linha, job `site`). Carrega o `.ts` com
  `runnerImport` do `vite` 8.3.6 (transitiva do Astro, provado; sem dependência nova).
  Critérios: um caso válido passa e cada inválido falha **pela mensagem dele** (pergunta a menos no en, imagem sem
  `alt`, `pro` divergente, texto vazio, 5 destaques, imagem sem consumidor, `icone`+`imagem`); as 4 landings passam;
  `dist/` igual byte a byte. Landing que hoje tenha `icone`+`imagem` para a subfatia e vai ao usuário.
- **10b-5. Borda do "voltar" no papel** (`LEGAL-VOLTAR-BORDA-CASCA-01`). Arquivos: `tokens.css`
  (`--color-paper-border-strong: var(--color-border-strong)`, mesmo valor, 4,45:1), `LegalLayout.astro:169`,
  `tools/fixtures/sem-polyfill/*`. Critério: cor computada idêntica nas 16 legais; prova visual sem diferença. Outra cor
  é decisão de design e fica fora.
- **10b-6. Ícone do EclipseGo** (`ICONE-ECLIPSE-48PX-01`). **Só depois da aprovação visual do usuário.**
  - Asset: `src/assets/img/eclipse-go-icone.png`, 442×442, cópia byte a byte de `public/assets/eclipse-go.png` (`cmp`).
    A redução é do `astro:assets`, numa passada só; nada é ampliado (o maior uso é 112 px, Home 56 px 2x). O enquadramento
    não muda: reduzir o 442 a 48 dá o favicon atual pixel a pixel (diferença zero).
  - `icones-apps.ts`: o EclipseGo importa o arquivo novo. `LegalLayout.astro` troca o `import.meta.glob` por
    `iconesApps[app]` e `densidades` fixa `[1, 2]`; `favicon` segue só para o `Base`.
  - `apps.ts` não muda: `icone` (favicon de 48 px, `getImage` do `Base`) e `imagem` (JSON-LD, D37 d1) ficam.
  - Nome diferente de propósito: o glob do `Base` procura o favicon por nome, e o WP-36 proíbe
    `src/assets/img/eclipse-go.png`. A exigência do WP-35 de cópia de mesmo nome é do favicon (`ghf-logo-v1.png`) e não
    se aplica. O §22 fica verde porque o ícone tem consumidor; se o perder, o original vai a `_astro/` e reprova.
  - Arquivos: os três acima mais `docs/ARQUITETURA.md` se citar o glob; teto do orçamento só com autorização do usuário.
  Critérios: em `_astro/` só os `.webp` de `eclipse-go-icone` e o `.png` de 48 px do favicon, este com o mesmo nome e
  bytes; JSON-LD igual; mutação: `icones-apps.ts` de volta ao favicon, com o arquivo novo em `src/`, reprova no §22. Medido
  em cópia: §22 e contrato verdes; 48 px 964 B, 96 px 2420 B (eram 974 B, só 1x), 112 px 3176 B; `bytes_imagem` de
  `/eclipsego-privacy.html` fica perto do teto (10 393). Aprovação: antes e depois em 2x, `/`, `/404.html`,
  `/eclipsego.html` e `/eclipsego-privacy.html`, 360, 768 e 1280, pt e en.
- **10b-7. Lista de apps única** (`LISTAAPPS-VARIANTES-01`). Usuário decidiu em 2026-11-30: o quadrado de cor da 404 sai. Arquivos:
  `ListaApps.astro`, `VerTodasApps.astro`, `404.astro`. Separador ` — ` (é `sr-only`), `bg-raised` no ícone,
  `aria-labelledby`, prop `acimaDaDobra`. Muda a aparência da 404 (fundo do ícone do TopoWalk, que tem canto
  transparente); a Home só com `GHF_HOJE`. Prova: captura antes e depois, pt e en, mais aprovação do usuário.
- **10b-8. Teto de CSS** (`CSS-ORCAMENTO-BYTES-01`). Depois da última subfatia que muda CSS. Arquivos:
  `tools/lighthouse.py` e `tools/orcamento-lighthouse.json` (`bytes_css`, soma do `transferSize` de
  `resourceType == "Stylesheet"`, medido + 20 %, por página). Mutação: teto abaixo do medido reprova.

- **10b-9. Achados da auditoria da 10b** (usuário, 2026-11-30; PR próprio, antes do aceite final):
  `FONTES-PUBLICIDADE-LOTTO-SEM-LANDING-01`, `LANDING-FORMA-MUTACOES-VIVAS-01`, `CHECK-17E-CAIXAS-LEGAIS-SEM-COBRANCA-01`,
  `LEGALLAYOUT-COMENTARIO-5-PAGINAS-01`, `VERIFY-SEM-TESTES-NOVOS-01` e `TAILWIND-CONFIG-CITADO-01` (o README e as
  linhas falsas de `.claude/agents/site-dev.md`, `site-ux.md` e `site-seo-perf.md`, com autorização do usuário).

**Ficam fora da 10b técnica:**
- `CSS-BUNDLE-NOME-FOOTER-01`: nada depende do nome, e o `assetFileNames` mexeria no nome de todo arquivo de
  `_astro/`. Proposta: `aceito`.
- `LITERAIS-SEM-TOKEN-HOME-01`: os `clamp` do h1 e do h2 já viraram `--text-hero` e `--text-section` (WP-30). Restam 53
  `text-[Npx]` (11 a 22 px) em componentes; virar token é decisão de design sem referência no handoff. Proposta: reduzir o
  achado ao resto e deixar `nota`.
- `PRIV-NOME-ACESSIVEL-ORDEM-01`: os dois cumprem WCAG 2.5.3; igualar muda o texto visível. Proposta: `aceito`.
- `PUBLIC-POLE-ORFAOS-01`: confirmado, só depois do deploy único, junto de `PUBLIC-OG-ANTIGAS-ORFAS-01`. Sem
  consumidor em `src/` e `tools/`, mas `poleposition.html` de `origin/master` (`15fca2f`) exibe as duas imagens. Proposta: `nota`.
- O checklist do navegador, a tabela de contraste e a acessibilidade ≥ 95 em todas as páginas: depois da fatia 9.

**Decisões do usuário (2026-11-30, questionário, sem motivos):** adiantar a 10b técnica; ícone do EclipseGo aprovado; quadrado de cor da 404 sai; `CLAUDE.md` editável (linha das cores e comando `test:landing`); destinos: `CSS-BUNDLE-NOME-FOOTER-01` e `PRIV-NOME-ACESSIVEL-ORDEM-01` `aceito`, `LITERAIS-SEM-TOKEN-HOME-01` (restam 53 literais) e `PUBLIC-POLE-ORFAOS-01` (só depois do deploy único) `nota`; teto `bytes_css` medido + 20 % (11334 → 13601); navegador da 404 e do ícone: "Está ok". As subfatias 10b-1 a 10b-5 não
dependem de nenhuma delas.

**Ordem** (replanejada pela D29 e pelo complemento dela de 2026-11-22): 1 → 2 → 3 → 4 → 5 → **6 →
10a → 7 → 8 → 9 → 10b**; em 2026-11-30 a parte técnica da 10b foi adiantada para antes do fim da 9 (usuário), e o aceite
final continua depois dela. As fatias 1 a 5 estão feitas. A 6 (Home) não tem bloqueio de captura: os
cards de TopoWalk, Pole Position e LottoExpert leem `home.ts` e mudam quando as landings deles
migrarem; o bloqueio dela continua sendo o texto do card do LottoExpert, se a fonte não tiver (D25).
A 10a vem logo depois da 6 e fecha o que não depende das landings em evolução. As fatias 7 a 9 usam
o template e cada uma entra quando as capturas dela chegarem (D26; os apps estão em evolução); a 9
(LottoExpert) é a última landing, porque depende também de copy (D25) e leva os blocos opcionais. A
10b é a última fatia. O WP-10 só fica `done` com a 10b, e o deploy único (D13) espera o WP-10. Logo,
o que segura o deploy único são as capturas e a copy que o usuário fornece. A numeração fica: a D29
trocou a 5 e a 9 de lugar e dividiu a 10 em 10a e 10b, para as referências a "fatia 6", "7" e "8"
continuarem válidas; referência antiga a "fatia 10" (ADR-008 §5, `CLAUDE.md`, `docs/ARQUITETURA.md`,
WP-19, WP-26 a WP-28) vale como 10b.

**Logo** (resposta 5 do usuário, 2026-11-21; decisão de execução, sem linha D). O PNG atual
(`GHFSoftware.png`) fica no `Logo.astro` da fatia 2; o agente não faz arte nova. A arte nova clara e escura, com "desde 2004", vai para a sessão do usuário no Claude Design
do WP-20 (D16); `LOGO-ANO-E-FUNDO-ESCURO-01` foi para o WP-20 e não bloqueia o WP-10.

**Respostas do usuário (2026-11-21, "Segue o recomendado").** As seis perguntas do veredito ficam na
opção (A): 1 D24, 2 D25, 3 D26, 4 D27, 5 logo (acima), 6 convite no WP-24.

#### Estado da 10b técnica (2026-11-30) — `site-docs`

Branch `feat/wp-10-fatia-10b-limpeza`, nove commits, sem push nem PR. Entregue; **não é o aceite final** da 10b.

| Subfatia | Commit | Estado |
|---|---|---|
| 10b-1 sai a camada de legado | `be1be05` | entregue; `legado.css`, `data-tema` e `brand.*` fora; §17 (e) volta a acusar |
| 10b-2 ícones e CSS órfãos | `f7840a3` | entregue; 78 SVG fora (ficam 11), animações e `#navbar` mortos |
| 10b-3 favicon das legais, `FONTES_LOTTO`, README | `688ef70` | entregue; `dist/` idêntico |
| 10b-4 teste do espelho das landings | `21463f1` | entregue; `npm run test:landing` no job `site` |
| 10b-5 borda do voltar em token de papel | `13047ff` | entregue |
| 10b-6 ícone do EclipseGo | `8770e37` | entregue; aprovado pelo usuário |
| 10b-7 lista de apps única | `7ef83e3` | entregue; sai o quadrado de cor da 404 |
| 10b-8 teto de CSS | `9c968a9` | entregue; `bytes_css` 13601 |
| correções da auditoria | `f1d3d2c` | entregue; `test:landing` com 16 casos novos, §17 (e) não emudece com aspas, documento inexistente ou zero seletores, `FONTES_LANDING` recursivo |

**Provas.**
- Capturas (pt e en, 360/768/1280, movimento reduzido): 81 de 81 estáveis nas 10b-1, 10b-2 e 10b-5; 27 diferenças, todas só no ícone, na 10b-6; só a 404 na 10b-7.
- CSS publicado 59684 → 56097 bytes.
- Lighthouse verde do `site-dev` em `9c968a9`, com 3 runs. **Não foi repetido depois de `f1d3d2c`**; segundo o `site-dev`, o `dist/` ficou idêntico.
- Agente principal, no estado final `f1d3d2c`: `gen_estado.py`, `check_plano.py`, `npm ci`, build, `check_site.py` (28 páginas, 810 links), contrato byte a byte, html-validate, unittest, `test:css` (21) e `test:landing` (40), todos verdes.
- **Não rodaram:** `lychee` (não instalado localmente) e o CI da branch (sem push).
- Navegador (usuário, "Está ok"): a 404 e o ícone do EclipseGo.

**Auditorias** sobre o diff: `site-seo-perf` nenhum achado; `site-ux` nada nos pontos não cobertos pelas capturas (menu móvel, hover e foco, cursor, `prefers-reduced-motion`, impressão); `site-qa` uma média e doze baixas, as da fatia corrigidas em `f1d3d2c`; o resto com destino na 10b-9, salvo o `vite` transitivo, `nota` (`FONTES-PUBLICIDADE-LOTTO-SEM-LANDING-01`, `LANDING-FORMA-MUTACOES-VIVAS-01`, `CHECK-17E-CAIXAS-LEGAIS-SEM-COBRANCA-01`, `LEGALLAYOUT-COMENTARIO-5-PAGINAS-01`, `VERIFY-SEM-TESTES-NOVOS-01`, `TEST-LANDING-VITE-TRANSITIVO-01`; ampliados `TAILWIND-CONFIG-CITADO-01` e `FAVICON-COPIA-SEM-REGRA-01`).

**Achados fechados (`resolvido`, com commit):** `LEGADO-TEMA-LOTTOEXPERT-ORFAO-01`, `HOME-ICONES-ORFAOS-01`, `FAVICON-LITERAL-LEGAIS-01`, `FONTES-LOTTO-SEM-LANDING-01`, `README-TERMOS-TOPO-ECLIPSE-01`, `LANDING-ESPELHO-SEM-TESTE-01`, `LEGAL-VOLTAR-BORDA-CASCA-01`, `ICONE-ECLIPSE-48PX-01`, `LISTAAPPS-VARIANTES-01`, `CSS-ORCAMENTO-BYTES-01`. Destinos: `CSS-BUNDLE-NOME-FOOTER-01` e `PRIV-NOME-ACESSIVEL-ORDEM-01` `aceito`; `LITERAIS-SEM-TOKEN-HOME-01` e `PUBLIC-POLE-ORFAOS-01` `nota`.

**Falta para fechar a 10b e o WP:** checklist de navegador completo (todas as páginas, 360/768/1280, pt e en), tabela de contraste de todas as páginas, Lighthouse de acessibilidade ≥ 95 em todas, `lychee` e o CI. `HOME-VOCABULARIO-TECNICO-01` e `FUNC-SEM-IMAGEM-METADE-VAZIA-01`, citados na 10b, já estão `resolvido` (WP-30).

#### Estado da fatia 9, prestação de contas (2026-11-30) — `site-docs`

Branch `feat/wp-10-fatia-9-prestacao`, commit `960e408` sobre `37a5ca2` (merge do #76, 10b-9); sem push nem PR. Mais uma correção **não commitada** em `.claude/agents/site-ux.md:14` (D33 (a): o handoff prevalece sobre o HTML, salvo onde `design/REVISAO-VISUAL.md` §7 diverge).

**Entregue:** `src/assets/img/lottoexpert/prestacao.png` (175453 B) no lugar do ícone `receipt.svg` (removido, sem consumidor); `LottoExpert.astro` e `src/i18n/lottoexpert.ts` com a imagem e o alt (pt e en); caso "hero.meta traduzido, válido" em `tools/fixtures/landing/casos.json`; linhas velhas de `site-arquiteto.md` e `site-ux.md` corrigidas (autorizadas).

**Provas (agente principal, em `960e408`):** `gen_estado`, `check_plano`, `npm ci`, `test:css` 21, `test:landing` 65, build, `check_site` (28 páginas, 812 links), unittest, contrato byte a byte, html-validate e Lighthouse "orçamento cumprido" (`/lottoexpert.html` 221 KB, imagens 158 KB, perf 100, LCP 1,80 s; a imagem é `lazy` e não entra no carregamento medido, `bytes_imagem` 162112 inalterado e teto inalterado). **Não rodaram:** `lychee` (não instalado) e o CI da branch (sem push). CI do #37 em `37a5ca2` (merge do #76): run 46547356741, `completed`, `success`.

**Navegador (usuário, 2026-11-30):** pt e en, 360/768/1280: "Está ok". Aprova a captura, o alt e a página nessas larguras; não é o checklist final da 10b.

**Auditorias:** `site-qa` e `site-ux` sem achado alto nem bloqueante. Baixos, sem destino novo: a captura está rolada no meio (a fatia "Jogos premiados 0" aparece cortada), aprovada pelo usuário com a página; o alt omite o "Jogo 01".

**Achados fechados (`resolvido`):** `LOTTO-CAPTURAS-PENDENTES-TEMA-CLARO-01`, `LOTTO-BOLAO-SORTEADO-SEM-LACRE-01`, `TAILWIND-CONFIG-CITADO-01` (conferido por `grep`), `LANDING-FIXTURE-SEM-META-01`, `LOTTO-BYTES-TOTAL-FOLGA-01` (não estourou) e `APPS-LOTTO-2060-TAG-01`. Nenhum achado em `triagem`.

#### Estado da 10b-9 (2026-11-30) — `site-docs`

Branch `feat/wp-10-fatia-10b-9`, commits `27e8dc8` e `7e357ae` (correções da auditoria); PR aberto pelo agente, merge do usuário. Sobre `4ac5ae7` (PR #75, a 10b técnica, mesclado). **Auditoria do `site-qa` sobre `27e8dc8`:** nada alto nem médio; A1 a A4 e F2 corrigidos em `7e357ae` (seletor exato, corpo não vazio e tabela nos dois sentidos no §17 (e); textos do `site-seo-perf.md` e do README; quatro mutações acusam), A5 e A6 informativos, F1 em `LANDING-FIXTURE-SEM-META-01`. Não é o aceite final da 10b.

**Entregue** (conferido no código):
- `FONTES-PUBLICIDADE-LOTTO-SEM-LANDING-01`: `FONTES_PUBLICIDADE_LOTTO` lê `PaginaLottoExpert.astro` e `FONTES_LANDING`.
- `LANDING-FORMA-MUTACOES-VIVAS-01`: `tools/fixtures/landing/casos.json` com casos novos; `test:landing` de 40 para 64.
- `CHECK-17E-CAIXAS-LEGAIS-SEM-COBRANCA-01`: §17 (e) cobra o seletor de cada alvo de `CAIXAS_LEGAIS` (`seletores_caixas`).
- `LEGALLAYOUT-COMENTARIO-5-PAGINAS-01`: comentário sem a contagem. São 8 documentos, 16 páginas (pt e en), não "10 legais".
- `VERIFY-SEM-TESTES-NOVOS-01`: `verify.md` roda `test:css`, `test:landing` e o unittest das regras.
- `TAILWIND-CONFIG-CITADO-01`, **parte**: README, `site-dev.md`, `site-ux.md:10-12`, `site-seo-perf.md:20-23` e a lista `fontes` do `check_site.py` (sem `tailwind.config.mjs` e `postcss.config.mjs`). **Resíduo (fechado na fatia 9, `960e408`):** `.claude/agents/site-arquiteto.md:22` e `:25` (citam `tailwind.config.mjs`; edição não autorizada) e `.claude/agents/site-ux.md:14`, `:18` ("quando o handoff existir", e ele existe) e `:20` ("`index.html` (tokens inline)").

**Provas.**
- `dist/` idêntico ao da integração (`diff -rq` vazio).
- 122 mutações da regra do espelho, 6 sobreviventes, todos equivalentes (relato do `site-dev`, não reexecutado).
- Mutações da régua de publicidade: 18 de 18 acusadas. Mutações das caixas legais acusadas.
- Agente principal, em `27e8dc8` e de novo em `7e357ae`: `gen_estado`, `check_plano`, `npm ci`, `test:css` (21), `test:landing` (64), build, `check_site` (28 páginas, 810 links), unittest e contrato byte a byte, html-validate, todos verdes. `sync_legal.py --todos --check`: "nada a fazer" nos quatro apps.
- **Não rodaram:** Lighthouse (`dist/` idêntico) e `lychee` (não instalado).
- CI do #37 (run 46545047457): `status` `completed`, `conclusion` `success`, `headSha` `4ac5ae7`, ou seja, o merge do #75, não este commit.

## Aceite final, 2026-11-30

Código `a99b021` (merge do PR #77 em `feat/wp-08-layout-unico`). Nenhuma verificação nova mudou código; `done` ainda não, ver "Falta".

- **CI do #37**, run 46557276029 (`gh run view`): `success` nos três jobs: `plano` (5 s), `site` (16 s, com `lychee`) e `lighthouse` (5 min 26 s).
- **Lighthouse acessibilidade mobile**, 1 rodada por página, local (agente principal): **100 nas 27 páginas geradas**. O convite (`lottoexpert-invite.html`) dá 94 (`landmark-one-main`): fora do Astro, congelado pela D13, tratado no WP-23.
- **Contraste** (`site-ux`, Chrome 157 + axe 4.14, 10 548 medições, 27 rotas, 360 e 1280, pt e en): nenhum texto abaixo de AA, nenhum controle ou foco abaixo de 3:1; menor texto 5,06 (`th` "Pro" do LottoExpert sobre a faixa tingida, 1280). Tabela nova no apêndice. **Não medidos:** 768 px, hover de links e do `summary`, foco além das 70 primeiras paradas por página, impressão, `prefers-contrast`, texto sobre imagem; a tabela de planos do LottoExpert a 360 saiu por cálculo de camadas, não por pixel.
- **Checklist de navegador** (grupos A a F, enviado ao usuário): resposta "tudo certo"; perguntado sobre o F, "Só A a E; F depois do deploy". Aprovados A a E: casca, Home, LottoExpert, TopoWalk, Pole Position e EclipseGo, legais. **F não verificado** (Safari no iPhone e Firefox), junto dos itens pós-deploy em `handoff.md` §3.
- **Achados com destino `WP-10`:** 15 `resolvido` com evidência (`achados-novos.md`; `HERO-ASPECT-RETRATO-01` incluído: só o tipo `foto`, do EclipseGo, usa `aspect-square`, as capturas saem inteiras no `Aparelho` desde o WP-30); `BORDAS-EDGE-ABAIXO-3-1-01` `aceito`; `LITERAIS-SEM-TOKEN-LEGAL-01` e `POLE-TRACADO-INTERLAGOS-01` `nota` (respostas do usuário, 2026-11-30).

**Fechado em 2026-11-30.** Critérios conferidos: tokens (o `grep` de literais só acha o `#3092` de um comentário em `LottoExpert.astro:8`, número do bolão, não cor); anatomia por fatia, com `site-ux` AUDITAR; contraste AA (tabela no apêndice); `check_site.py` verde (28 páginas, 812 links); acessibilidade 100 nas 27 páginas geradas (o convite, 94, é congelado pela D13 e fica no WP-23); navegador A a E aprovado. O grupo F (Safari e Firefox) e os itens pós-deploy **não foram verificados**, por decisão do usuário, e seguem em `handoff.md` §3. Integrado em `feat/wp-08-layout-unico` (PR #37), **não publicado** (D13).

## Apêndice — tabela de contraste da fatia 10a (`site-ux`, Chrome headless, 2026-11-22)

Escopo: 10 legais (`LegalLayout`, papel), 404, Home, EclipseGo (template `landing/*`), pt e en
(mesmos tokens nas duas línguas; en não altera cor). Fundos: `bg` #0b1120, `surface` #111827,
`raised` #1a2335, `footer` #0e1524; papel `paper` #f7f7f5, `paper-chip` #ecebe7,
`paper-raised` #ffffff. Mínimo: 4,5 texto; 3 texto grande (≥24 px ou ≥18,66 px negrito),
componente de UI e foco.

### Tabela 1: Texto e controle sobre o tema escuro

| Par (token sobre token) | bg | surface | raised | Onde aparece |
|---|---|---|---|---|
| `text` #f3f4f6 | 17,11 | 16,12 | 14,29 | corpo, títulos, links (`text-text`), Nav, Home, landing |
| `text-2` #c3c9d3 | 11,31 | 10,66 | 9,44 | texto secundário, resposta do FAQ, etiqueta "Grátis" (11 px), seta do seletor |
| `text-muted` #97a0b0 | 7,15 | 6,73 | 5,97 | legendas, "Atualizado em" (12 px), tag do app, h3 "Todos os apps" (13 px), 404 "Page not found", rodapé* |
| `brand` #3cc8d0 (texto) | 9,29 | 8,76 | 7,76 | kicker "GHF Software · desde 2004", `✓` do check do seletor, links ativos |
| `success` #c5e86c (`✓`) | 13,57 | 12,78 | 11,33 | selo "Publicado" nos cartões da Home e em "Todos os apps" |
| `success` sobre `success-tint` #1e2710 | — | — | — | 11,19 (selo, se usado com tinta) |
| `text-2` / `text-muted` sobre `footer` #0e1524 | — | — | — | 10,96 / 6,92 (rodapé, 13 px); `text` 16,57 |

\* Footer: `text-muted` sobre `border-t` é divisória, não texto; o texto é sobre `footer`/`bg`.

### Tabela 2: Acento por app (texto e primário)

Texto de acento (`text-app-acc`: kicker, título de Prova, "Pro", cabeçalho de planos; e
`text-app-*` nas setas →, 14 px negrito):

| App | `app-acc` | sobre bg | sobre surface | sobre raised | `bg` sobre `acc` (texto do botão) |
|---|---|---|---|---|---|
| LottoExpert | #a78bfa | 6,92 | 6,52 | 5,78 | 6,92 |
| TopoWalk | #e38a57 | 7,21 | 6,79 | 6,02 | 7,21 |
| Pole Position | #5fd47e | 10,05 | 9,47 | 8,39 | 10,05 |
| EclipseGo | #ee737d | 6,62 | 6,24 | 5,53 | 6,62 |
| sem app (teal GHF) | #3cc8d0 | 9,29 | 8,76 | 7,76 | 9,29 |

Estados do botão primário (`CtaPlay`: texto `bg` sobre o fundo do botão):

| App | repouso | hover (`color-mix` 80% + branco) | ativo (88% + preto) |
|---|---|---|---|
| LottoExpert | 6,92 | #b7a3fd → 8,67 | #8c74d3 → 4,98 |
| TopoWalk | 7,21 | #eba27a → 8,95 | #bf7448 → 5,21 |
| Pole Position | 10,05 | #85dd98 → 11,47 | #4fb369 → 7,16 |
| EclipseGo | 6,62 | #f59096 → 8,35 | #c96068 → 4,80 |
| teal (sem app) | 9,29 | #72d3d9 → 10,79 | #31a8af → 6,59 |

O mínimo é 4,80 (EclipseGo ativo): passa AA com 0,30 de folga; é o par mais apertado do site.

Acento como controle/borda (3:1): `border-app-acc` do selo "Pro" em Funcionalidades = valores da
tabela "sobre bg/surface" acima (≥ 5,78): passa. Faixa colorida dos cartões da Home (`bg-app-*`,
decorativa) também.

Contorno `app-*-edge` sobre bg: lotto 3,31 · topo 2,99 · pole 2,98 · eclipse 2,48. Abaixo de 3:1
**mas decorativo por decisão documentada** (`tokens.css:17-19`; sempre com texto ao lado).
Verificar que nenhum componente o use sozinho: `grep` não achou uso de `app-*-edge` em classe
(só via `app-acc-edge`, sem consumidor) — nada a marcar.

### Tabela 3: Limites, hover, ativo e foco

| Par | Razão | Onde / observação |
|---|---|---|
| `border-strong` #66738d sobre bg / surface / raised | 3,95 / 3,72 / 3,30 | contorno de selo "Grátis", botões de contorno, seta do seletor: ≥ 3 passa |
| `border` #243046 sobre bg / surface / raised | 1,42 / 1,34 / 1,19 | divisórias (`border-t`, cartões): **decorativo**, sem informação |
| foco `brand` #3cc8d0 (anel 2 px, offset 3) sobre bg / surface / raised / footer | 9,29 / 8,76 / 7,76 / ~8,9 | `anel-foco`, `anel-foco-interno`; FAQ summary 3 px interno sobre raised: 7,76 |
| hover `bg-raised` com `text` / `text-2` / `text-muted` | 14,29 / 9,44 / 5,97 | summary do FAQ, itens do menu, cartões |
| link sublinhado `decoration-brand` (2→ hover 2 px) sobre bg | 9,29 | links de privacidade (≥ 3 para o traço) |
| `active:text-brand` sobre bg | 9,29 | links de Privacidade e Nota de planos |
| seleção: `bg` sobre `brand` (`selection:`) | 9,29 | todas as páginas escuras |
| `text-bg` sobre `app-acc` | ver 3.2 | botão Play |

### Tabela 4: Papel (10 páginas legais, `LegalLayout`)

| Par | paper | paper-chip | paper-raised | Onde |
|---|---|---|---|---|
| `paper-ink` #15181c | 16,60 | 14,93 | 17,81 | corpo, títulos, hover do sumário |
| `paper-text-2` #4a5059 | 7,58 | 6,82 | 8,13 | data, números do sumário, rótulo "Nesta página", itens |
| `paper-link` #0a6e75 (link e foco) | 5,59 | 5,03 | 6,00 | links, anel de foco (3:1 exigido; passa) |
| `paper-link-hover` #07565c | 7,85 | 7,06 | 8,42 | hover de link |
| `paper` sobre `paper-link` (`selection:`) | 5,59 | — | — | seleção de texto |
| `paper-link` / `paper-ink` sobre `paper-chip` | — | 5,03 / 14,93 | — | chip da data, `code`, cabeçalho de tabela, hover do sumário |
| `paper-border` #d9d7d1 sobre paper | 1,34 | — | — | divisória decorativa |
| `brand` #3cc8d0 sobre paper | 1,89 | — | — | **não usado no papel** (por desenho; ver tokens.css:18) |
| acento `-light` por app sobre paper | lotto 6,62 · topo 5,65 · pole 5,13 · eclipse 5,73 | — | — | só se a legal usar o acento do app; hoje o consumidor é o link do papel |

Impressão: `print:bg-paper-raised` (branco): `paper-ink` 17,81.

### Pares abaixo de AA

**nenhum** para texto (mínimo medido: `text-muted` sobre `raised` 5,97; `paper-link` sobre
`paper-chip` 5,03; botão EclipseGo ativo 4,80) nem para controle/foco (≥ 3,30).

Fora do critério por decisão documentada (não é texto nem controle): `border` 1,19–1,42,
`app-*-edge` 2,48–3,31 e `paper-border` 1,34, todos decorativos; `brand` sobre `paper` 1,89 não
é usado.


Fora da tabela (não redesenhadas, entram na 10b): `TopoWalk.astro`, `LottoExpert.astro` e `PolePosition.astro` ainda usavam `brand-accent`/`brand-primary` (legado, que saiu na 10b-1); o contraste delas é medido na fatia de cada landing.

## Apêndice — tabela de contraste do aceite final (`site-ux`, Chrome 157 + axe 4.14, 2026-11-30)

Código `a99b021`, `dist/` servido por cópia. 10 548 medições (cor composta de texto e fundo por `getComputedStyle`, com gradientes amostrados por pixel), 27 rotas, 360 e 1280 px, pt e en, `prefers-reduced-motion: reduce`, `details` abertos; o convite congelado fica fora. `axe color-contrast`: 0 violações nas 54 cargas. **Falhas: nenhuma.** Os tokens não mudaram desde a 10a, então as tabelas 1, 3 e 4 acima valem; o que segue é o que passou a ser medido.

Acento por app (texto `app-acc`, `→`, eyebrow, "Pro") e botão primário:

| App | sobre bg | sobre surface | sobre raised | `bg` sobre `acc` (repouso) | hover | ativo |
|---|---|---|---|---|---|---|
| LottoExpert | 6,92 | 6,52 | 5,78 | 6,92 | 8,67 | 4,98 |
| TopoWalk | 7,21 | 6,79 | 6,02 | 7,21 | 8,95 | 5,21 |
| Pole Position | 10,05 | 9,47 | 8,39 | 10,05 | 11,47 | 7,16 |
| EclipseGo | 6,62 | 6,24 | 5,53 | 6,62 | 8,35 | 4,80 |
| teal GHF (Home) | 9,29 | 8,76 | 7,76 | 9,29 | 10,79 | 6,59 |

Tabela de planos do LottoExpert: "Pro" sobre a faixa tingida 5,06 a 5,13 (1280, por pixel) e 5,10 a 5,82 (360, por camadas); `text` >= 6,93; `text-2` >= 7,95.

Papel das legais, acento `-light`: `lotto-light` 6,62 sobre paper (5,96 chip, 7,10 raised); `topo-light` 5,65 (6,06); `pole-light` 5,13 (5,51); `eclipse-light` 5,73 (6,15). Borda do "voltar" `paper-border-strong` sobre paper 4,45.

Foco por Tab real (971 paradas em 31 páginas): anel 2 px (3 px na tabela rolável a 360 e no `summary`) com 7,76 a 9,29 no tema escuro e 5,13 a 6,62 no papel; todo elemento focável mostrou anel.

Menor razão de texto por família de página (360 / 1280): `/` 6,24; `/404.html` 6,92; EclipseGo 6,24; LottoExpert 5,42 / 5,06; TopoWalk 5,60; Pole Position 6,73; legais 5,13 a 6,62. Exceções decorativas: texto em gradiente do h1 da Home (>= 9,29 nas pontas), "2004" (`aria-hidden`), bordas `border`, `paper-border` e `app-*-edge` (1,19 a 3,31, sempre acompanhando texto).

Publicado em 2026-12-05 (PR #96, `develop → master`).
