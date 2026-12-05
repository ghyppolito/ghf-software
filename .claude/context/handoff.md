# Handoff

> Reescrito do zero a cada sessão por `/handoff` (`site-docs`). Não acumule histórico aqui —
> histórico é o git, `ESTADO.md` e os ADRs.

**Sessão de 2026-12-05.** Branch `chore/fecha-wp-39` (de `origin/feat/wp-08-layout-unico`, `9b344cc`): um commit local de docs, sem push, precisa de PR para a integração. O PR #37 (integração → `develop`) **nunca se mescla antes do deploy único** (D13).

## 1. Onde parei

WP-39 `done` (PR #92, CI do #37 verde, run 47477349969). 33 de 42 WPs `done`. Nada na rota do deploy único bloqueia além do `/release` do usuário: a 2.08.00 está a 100% (D45, confirmada em 2026-12-05). Decisões D48 e D49 em `decisoes.md`. Achado novo: `LOTTO-VERSAO-ANTIGA-CONVITE-01` (repositório do app).

## 2. Quebrado ou pela metade agora

- Nada quebrado no site. `test_convite.mjs --producao` acusa só o mockup até o deploy (esperado).
- Emulador `pole-play34` (porta 5600) ligado, com a conta Google do usuário e os dois bolões de teste. `lychee` não está instalado localmente (o CI cobre).
- **Sem resposta do usuário:** `OVERFLOW-LANDING-1PX` (nota ou WP); `CONVITE-LINK-PRE-TAG-404-01`; trocar `unshare -rn` por `bwrap`; D13 "2.06.00" valer como "ou posterior"; WP-24 fora da `SEQUENCIA`; arte do WP-29; termos de TopoWalk e Pole Position nas outras línguas (nenhum WP cobre).
- Onboarding do app escondeu o convite recebido na 1ª abertura: `LOTTO-ONBOARDING-ESCONDE-CONVITE-01` (repositório do app).
- Cuidado: `git merge` do agente foi negado; o usuário atualiza a branch com `!`. Não contornar.

## 3. O que só o navegador prova (pendente)

- **WP-39, roteiro B, depois do `/release`:** `--producao` verde; os dois links pelo WhatsApp (app abre direto; sem app e no PC, a página com card e botão; prévia com o mockup novo); convite novo da versão da Play e instalação nova com `pm get-app-links` em `verified`.
- **WP-37:** landing no aparelho com a 2.08.00 grátis.
- **Card do convite no Firefox:** não provado (print saiu transparente, provável animação; HTML igual ao `master`). **360 px do card** e os viewports não detalhados nos avais do usuário: não provados.
- Grupo F (Safari no iPhone, Firefox), seletor com 3+ línguas (WP-16), itens não medidos do WP-10 (contraste a 768, hover, impressão, `prefers-contrast`): seguem pendentes.
- **Só depois do deploy único:** resultados avançados do Google, prévias do WhatsApp/X/LinkedIn, 404 em subcaminho, Search Console (WP-11, WP-21), URLs dos termos na Play (WP-26 a 28).

## 4. Próxima ação

**Do agente:** nada pendente na rota do deploy. Depois do `/release`, ajudar no roteiro B do WP-39.

**Do usuário, para o deploy único (nada além do `/release` o bloqueia):**
1. `git -C ../lotto-expert fetch origin master:master` (zera os 2 avisos do `check_site.py`);
2. `/release` com os portões de `release.md`: tag `pre-modernizacao`, política de tag do ambiente, ensaio do rollback, checklist de navegador (D13);
3. logo depois, roteiro B do WP-39, passos 6 a 8;
4. responder a §2. Recusado por ele: WP-31 antes do deploy.

## 5. Decisões não registradas

Nenhuma. D42 a D47 estão em `decisoes.md`. Fica só no WP o que é parâmetro local.

## 6. Esperando publicação

Não há `develop` local. Contagens contra a origem:
- `origin/master..origin/develop`: **8 commits**, só docs; sem texto legal.
- `origin/master..origin/feat/wp-08-layout-unico`: contagem da sessão anterior era 377 commits (com merges); não refeita.

**Texto legal na integração:** o diff de `src/content/legal` contra `origin/master` traz 16 arquivos (8 documentos em pt e en: política e termos de LottoExpert, TopoWalk, Pole Position e EclipseGo). `lastUpdated` pt: eclipsego-privacy 2026-07-13; eclipsego-terms 2026-11-24; lottoexpert-privacy 2026-11-24; lottoexpert-terms 2026-11-24; poleposition-privacy 2026-10; poleposition-terms 2026-11; topowalk-privacy 2026-11; topowalk-terms 2026-11. **Política e termos do LottoExpert de 24/11/2026 esperam o deploy por descreverem a 2.08.00.** Conferido com o diff, não com `sync_legal.py --check`.

Deploy só pelo usuário, via `/release`. WP-39 `done` (D40) e 2.08.00 a 100% (D44): nada mais espera.
