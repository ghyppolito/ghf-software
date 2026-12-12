# Handoff

> Reescrito do zero a cada sessão por `/handoff` (`site-docs`). Não acumule histórico aqui —
> histórico é o git, `ESTADO.md` e os ADRs.

**Sessão de 2026-12-12.** Branch `chore/handoff-2026-12-11` (de `develop`, `ba03674`): só commits de docs, todos locais, sem push e sem PR.

## 1. Onde parei

Fiz o `/release` do PR #99 `develop → master`. O usuário mesclou (merge `63178db`, 2026-12-12T05:11:52Z) e o run `Deploy` 48934890196 saiu verde. O WP-43 (landing do TopoWalk na 4.6.1) está `done`, com "Publicado em 2026-12-12".
Antes do merge, em `origin/develop` `ba03674`: build ok, `check_site` "site consistente", `check_plano` ok, contrato sha256 ok, `test:convite` 0 falhas, html-validate ok, sem diff em `src/content/legal`. O lychee não rodou localmente; o CI cobre.
O usuário confirmou a 4.6.1 a 100% na Play (pré-condição D50 b1) e relatou "navegador ok" para o checklist do WP-43.
Conferido no ar: `/`, `/en/`, `/topowalk.html`, `/en/topowalk.html`, `/topowalk-privacy.html`, `/lottoexpert-privacy.html` e `/.well-known/assetlinks.json` dão 200; "Perímetro do Polígono" em `/topowalk.html`; `node tools/test_convite.mjs --producao` com `dist/` de `master`: "tudo igual a dist/".
Ambiente: servidor 8080 desligado, worktree temporária removida.

## 2. Quebrado ou pela metade agora

- Nada quebrado no site. Rollback: `gh workflow run deploy.yml --ref pre-modernizacao` (run de ensaio 47480390216).
- **Roteiro B do WP-39 incompleto.** O WP segue `done` porque o roteiro B não segura o `done`. Faltam o link aberto sem o app, o link no PC e o passo 8 (instalação nova com `pm get-app-links`).
- **Resíduos do WP-43 não decididos.** O "navegador ok" do usuário não decidiu nada sobre eles, e o agente não mudou nada. Ficaram como estão: os 4 baixos de copy, o "Perfil 2D" (R4; a D50 manteve) e os aceitos visuais do ux.
- `lychee` não está instalado localmente (o CI cobre).
- `git merge` do agente é negado; o usuário atualiza branches com `!`. Não contornar.
- **Sem resposta do usuário, ainda valem:**
  - `OVERFLOW-LANDING-1PX` (hoje `nota`; vira WP só se o usuário vir rolagem horizontal);
  - trocar `unshare -rn` por `bwrap`;
  - WP-24 fora da `SEQUENCIA` de `tools/gen_estado.py`;
  - arte do WP-29;
  - termos de TopoWalk e Pole Position nas outras línguas (nenhum WP cobre);
  - apagar a branch `feat/wp-08-layout-unico` (local e remota; decisão do usuário).
- Fora do site, no repositório do app: `LOTTO-ONBOARDING-ESCONDE-CONVITE-01`, `LOTTO-VERSAO-ANTIGA-CONVITE-01` (D49), `TOPO-APP-STRINGS-BACKUP-ICONE-01`, `TOPO-CONTENT-PROXIMA-VERSAO-01` e a T-104 (`TOPO-POLITICA-PERMISSOES-T104-01`, ver seção 6).

## 3. O que só o navegador prova (pendente)

- **WP-39, roteiro B:** o usuário relatou "testei o bolão e funcionou" e a prévia do WhatsApp atualizou após limpar o cache. Não relatado: link sem o app, link no PC, passo 8.
- **WP-43:** o usuário relatou "navegador ok" em geral. Os 4 baixos de copy (Title Case de "Perímetro do Polígono", UTM sem "um fuso por levantamento", descrição longa da UTM, grupos 3/5/2 a 1280), o "Perfil 2D" e os aceitos visuais do ux (barra de ações fixa nas capturas, laudo com 2/3 em branco, "CREA-SP 0000000", camadas lilás) não foram decididos um a um.
- Grupo F (Safari no iPhone), seletor com 3+ línguas (WP-16), itens não medidos do WP-10 (contraste a 768, hover, impressão, `prefers-contrast`): seguem sem relato.

## 4. Próxima ação

**Do usuário:**
1. Abrir e mesclar o PR desta branch de docs para `develop` (o agente abre quando ele pedir).
2. Fechar o roteiro B do WP-39.
3. Responder os itens "sem resposta" da seção 2 e, se quiser, decidir os baixos do WP-43.

**Do agente:** `/wp` sem número propõe o próximo da sequência (candidatos: WP-11, WP-21, WP-26 a 28, grupo F).

## 5. Decisões não registradas

Nenhuma nova. A emenda da D50 (capturas do emulador) está em `decisoes.md`; o resto do WP-43 está no próprio WP.

## 6. Esperando publicação

Nada de código. `git log --oneline origin/master..origin/develop` está vazio: `develop` não tem nada que `master` não tenha.
Os commits de docs desta branch (`d83f1fb`, `8a816e5`, `dfeebd6` e o deste handoff) esperam um PR para `develop`; não chegaram a `develop` nem a `master`.
Texto legal: `sync_legal.py --todos --check` diz "nada a fazer" nos 8 documentos (2026-12-12; lotto-expert@520d047, topo-walk@c584d19, pole-position-app@192e624, eclipse-go@8a12c0a). O risco da T-104 do TopoWalk continua: se o app publicar a política nova, rodar `/legal topowalk`.
