# Handoff

> Reescrito do zero a cada sessão por `/handoff` (`site-docs`). Não acumule histórico aqui —
> histórico é o git, `ESTADO.md` e os ADRs.

**Sessão de 2026-12-05.** Branch `chore/pos-deploy-unico` (de `origin/master`, `d66e0ce`; `origin/develop` está um merge atrás de `master`, sem diferença de conteúdo): um commit local de docs, sem push, precisa de PR.

## 1. Onde parei

O deploy único (D13) foi ao ar em 2026-12-05: PR #37 (integração → `develop`) e PR #96 (`develop → master`) mesclados pelo usuário; `deploy.yml` verde no run 47481683474. No ar: as 16 páginas conferidas respondem 200, as datas legais batem com `src/content/legal/` e `node tools/test_convite.mjs --producao` deu "tudo igual a dist/", mockup incluído. `lighthouse` é check obrigatório de `master` (`plano`, `site`, `lighthouse`). 25 WPs `done` ganharam "Publicado em 2026-12-05". 33 de 42 WPs `done`; nenhum `blocked`. Os portões do deploy único saíram do `/release`.

## 2. Quebrado ou pela metade agora

- Nada quebrado no site. Rollback disponível: `gh workflow run deploy.yml --ref pre-modernizacao` (tag em `15fca2f`, na política do ambiente `github-pages`; ensaiado no run 47480390216).
- O emulador `pole-play34` foi desligado no fim da sessão. O AVD guarda a conta Google do usuário e os dois bolões de teste. `lychee` não está instalado localmente (o CI cobre).
- **Sem resposta do usuário:** `OVERFLOW-LANDING-1PX` (nota ou WP); `CONVITE-LINK-PRE-TAG-404-01`; trocar `unshare -rn` por `bwrap`; WP-24 fora da `SEQUENCIA`; arte do WP-29; termos de TopoWalk e Pole Position nas outras línguas (nenhum WP cobre).
- Onboarding do app escondeu o convite recebido na 1ª abertura: `LOTTO-ONBOARDING-ESCONDE-CONVITE-01`; versão antiga do convite: `LOTTO-VERSAO-ANTIGA-CONVITE-01` (os dois no repositório do app).
- Cuidado: `git merge` do agente foi negado; o usuário atualiza a branch com `!`. Não contornar.

## 3. O que só o navegador prova (pendente)

- **WP-39, roteiro B:** o agente fez o passo 6 (`--producao` verde). O usuário relatou em 2026-12-05: "testei o bolão e funcionou". A prévia do WhatsApp veio primeiro embaçada, por causa do cache do WhatsApp de quem envia, que guarda a imagem pela URL. A imagem servida é a nova (PNG 1024×1024, igual a `dist/`). Depois de limpar o cache do WhatsApp, a prévia "atualizou". Não foram relatados um a um: o link aberto sem o app e no PC, e o passo 8 (instalação nova com `pm get-app-links`).
- **Nota para o WP-29:** quem já recebeu um convite antes do deploy vê a prévia antiga até o cache do WhatsApp expirar. Um caminho novo de imagem no `og:image` resolve isso. Esse caminho novo troca bytes do convite e precisa de `/release` próprio.
- Grupo F (Safari no iPhone, Firefox), seletor com 3+ línguas (WP-16), itens não medidos do WP-10 (contraste a 768, hover, impressão, `prefers-contrast`): seguem pendentes.
- Feitos e relatados antes do deploy: card do convite no Firefox, WP-37, WP-41 (360 px e desktop), WP-42.

## 4. Próxima ação

**Do usuário:**
1. Decidir o push e o PR desta branch (`chore/pos-deploy-unico`) para `develop`. Na sessão de 2026-12-05 isso ficou sem resposta.
2. O que falta do roteiro B do WP-39: o link aberto sem o app e no PC, e a instalação nova com `pm get-app-links` em `verified`. Pode ser feito no emulador `pole-play34`: desinstalar, reinstalar pela Play e rodar `pm get-app-links`.

**Próximo trabalho, que só dá depois do deploy:** resultados avançados do Google; prévias de WhatsApp, X e LinkedIn; 404 em subcaminho; Search Console (WP-11, WP-21); URLs dos termos na Play (WP-26 a 28); grupo F (Safari no iPhone). Depois, `/release` próprio para WP-23 e WP-29 (convite sem terceiros e prévia nova), e WP-31 (D13). Proposta, sem executar: a branch `feat/wp-08-layout-unico` cumpriu seu papel; apagá-la (local e remota) é decisão do usuário.

## 5. Decisões não registradas

Nenhuma. A D13 ganhou a nota de cumprimento em `decisoes.md`.

## 6. Esperando publicação

`master` = `develop` = integração em conteúdo (`git diff origin/develop origin/master` vazio). Contagens contra a origem:
- `origin/develop..origin/master`: 1 commit, o merge do PR #96. Não há `develop` local.
- `origin/master..origin/develop`: 0.
- `origin/develop..origin/feat/wp-08-layout-unico`: 0 (a integração toda está em `develop`).
- O deploy levou 393 commits (321 sem merges) sobre o `master` anterior (`15fca2f`).

Texto legal: nada espera. Os 8 documentos pt e en estão no ar, com a política e os termos do LottoExpert de 24/11/2026 (2.08.00).
