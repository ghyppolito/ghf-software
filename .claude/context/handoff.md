# Handoff

> Reescrito do zero a cada sessão por `/handoff` (`site-docs`). Não acumule histórico aqui —
> histórico é o git, `ESTADO.md` e os ADRs.

**Sessão de 2026-12-05.** Branch `chore/handoff-2026-12-05` (de `origin/develop`, `dc1e39b`): um commit local de docs, sem push e sem PR.

## 1. Onde parei

O deploy único (D13) está no ar desde 2026-12-05: PR #37 (integração → `develop`) e PR #96 (`develop → master`), `master` em `d66e0ce`, `deploy.yml` verde no run 47481683474. No ar: as 16 páginas conferidas respondem 200, `node tools/test_convite.mjs --producao` deu "tudo igual a dist/" e as datas legais batem. `lighthouse` é check obrigatório de `master`. Antes do deploy, na mesma sessão: 2.08.00 do LottoExpert a 100% (D45), roteiro A do WP-39 no emulador (WP-39 `done`, PRs #92 a #94), `apps.ts` em LottoExpert v2.08.01 e TopoWalk v4.5.0 (PR #95), tag `pre-modernizacao` (`15fca2f`) e rollback ensaiado. A escrituração do pós-deploy entrou pelo PR #97. 33 de 42 WPs `done`; nenhum `blocked`.

## 2. Quebrado ou pela metade agora

- Nada quebrado no site. Rollback: `gh workflow run deploy.yml --ref pre-modernizacao` (run de ensaio 47480390216).
- **Roteiro B do WP-39 incompleto.** O WP segue `done` porque o roteiro B não segura o `done`. Faltam o link aberto sem o app e no PC, e o passo 8 (instalação nova com `pm get-app-links`).
- O emulador `pole-play34` está desligado. O AVD guarda a conta Google do usuário e os dois bolões de teste.
- `lychee` não está instalado localmente (o CI cobre).
- **Sem resposta do usuário, ainda valem:**
  - `CONVITE-LINK-PRE-TAG-404-01`, único achado em `triagem` (builds do app anteriores a 2026-04-20 emitem link que dá 404; o destino depende de saber se algum circulou fora de teste);
  - `OVERFLOW-LANDING-1PX` (hoje `nota`; vira WP só se o usuário vir rolagem horizontal);
  - trocar `unshare -rn` por `bwrap`;
  - WP-24 fora da `SEQUENCIA` de `tools/gen_estado.py`;
  - arte do WP-29;
  - termos de TopoWalk e Pole Position nas outras línguas (nenhum WP cobre).
- Fora do site, no repositório do app: `LOTTO-ONBOARDING-ESCONDE-CONVITE-01` e `LOTTO-VERSAO-ANTIGA-CONVITE-01` (D49).
- `git merge` do agente é negado; o usuário atualiza branches com `!`. Não contornar.

## 3. O que só o navegador prova (pendente)

- **WP-39, roteiro B:** o usuário relatou "testei o bolão e funcionou". A prévia do WhatsApp saiu embaçada por cache do WhatsApp de quem envia (guarda pela URL da imagem); depois de limpar o cache, "atualizou". **Não relatado:** link sem o app, link no PC, passo 8.
- Grupo F (Safari no iPhone), seletor com 3+ línguas (WP-16), itens não medidos do WP-10 (contraste a 768, hover, impressão, `prefers-contrast`): seguem sem relato.
- Já relatado, ok: Firefox, WP-37, WP-41 (360 px e desktop), WP-42.

## 4. Próxima ação

**Do usuário, sem pressa:**
1. Fechar o roteiro B (itens da seção 3). Pode ser no emulador: desinstalar, reinstalar pela Play, rodar `pm get-app-links`.
2. Decidir se apaga a branch `feat/wp-08-layout-unico` (local e remota); cumpriu seu papel.
3. Responder os itens "sem resposta" da seção 2.

**Do agente:** `/wp` sem número propõe o próximo. Candidatos, agora que o deploy saiu: resultados avançados do Google, prévias de WhatsApp, X e LinkedIn, 404 em subcaminho, Search Console (WP-11, WP-21), URLs dos termos na Play (WP-26 a 28) e grupo F. Depois, `/release` próprio para WP-23 e WP-29.

**Sugestão para o WP-29 (não é decisão):** quem recebeu convite antes do deploy vê a prévia antiga até o cache expirar. Um caminho novo de imagem no `og:image` resolve, e troca bytes do convite, então pede `/release` próprio.

## 5. Decisões não registradas

Nenhuma. D48 e D49 já estão em `decisoes.md`, e a D13 tem a nota de cumprida.

## 6. Esperando publicação

`git log --oneline origin/master..origin/develop` lista 3 commits, todos de docs: `3fec89a`, `ef212d6`, `6302c7d`. O merge do PR #97 (`dc1e39b`) é o quarto da cadeia de `develop` e traz os mesmos três; o `git log` não o mostra. Sobem no próximo `/release`.

Texto legal: nenhum arquivo de `src/content/legal/` mudou entre `master` e `develop`. Os dois `.md` com "legal" no nome do diff são WPs (`WP-09`, `WP-42`) que ganharam a linha "Publicado em 2026-12-05". Os 8 documentos pt e en no ar seguem com a política e os termos do LottoExpert de 24/11/2026 (2.08.00).
