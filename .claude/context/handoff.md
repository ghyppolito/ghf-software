# Handoff

> Reescrito do zero a cada sessão por `/handoff` (`site-docs`). Não acumule histórico aqui —
> histórico é o git, `ESTADO.md` e os ADRs.

**Sessão de 2026-12-10/11.** Branch `chore/handoff-2026-12-11` (de `develop`, `ba03674`, merge do PR #98): um commit local de docs, sem push e sem PR.

## 1. Onde parei

WP-43 (landing do TopoWalk na 4.6.1) está implementado e mesclado em `develop` pelo usuário (PR #98). **Não está concluído**: segue `doing` de propósito. Faltam o relato do navegador (`visual: true`) e a pré-condição da D50 b1 (4.6.1 a 100% na produção da Play, a confirmar pelo usuário). Commits: `4246709` (copy de UTM, Perímetro e FAQ; `apps.ts` v4.6.1), `89b9d6c` e `343925e` (capturas do emulador, emenda da D50), escriturações `a884baa`, `31ec82b`, `bce3188`.
PR #99 `develop → master` está aberto como **rascunho** (release preparada). **A publicação não aconteceu.** Em `ba03674`: build ok, `check_site` "site consistente" (28 páginas, 812 links), `check_plano` ok, contrato ok, `test:convite` 0 falhas, html-validate ok, sem diff em `src/content/legal`. Lighthouse de `/topowalk.html` 100/100/100/100, 180 KB (medido na branch do WP).
Ambiente: emulador `topowalk-api34` desligado (`wm size` e modo demo restaurados; app 4.6.1 debug com levantamentos "Gleba 3" e camada "Talhão exemplo"); servidor 8080 desligado.

## 2. Quebrado ou pela metade agora

- Nada quebrado no site. Rollback: `gh workflow run deploy.yml --ref pre-modernizacao` (run de ensaio 47480390216).
- **WP-43 `doing`** (ver seção 1).
- **Roteiro B do WP-39 incompleto.** O WP segue `done` porque o roteiro B não segura o `done`. Faltam o link aberto sem o app e no PC, e o passo 8 (instalação nova com `pm get-app-links`).
- `lychee` não está instalado localmente (o CI cobre).
- `git merge` do agente é negado; o usuário atualiza branches com `!`. Não contornar.
- **Sem resposta do usuário, ainda valem:**
  - `OVERFLOW-LANDING-1PX` (hoje `nota`; vira WP só se o usuário vir rolagem horizontal);
  - trocar `unshare -rn` por `bwrap`;
  - WP-24 fora da `SEQUENCIA` de `tools/gen_estado.py`;
  - arte do WP-29;
  - termos de TopoWalk e Pole Position nas outras línguas (nenhum WP cobre);
  - apagar a branch `feat/wp-08-layout-unico` (local e remota; decisão do usuário).
- Fora do site, no repositório do app: `LOTTO-ONBOARDING-ESCONDE-CONVITE-01`, `LOTTO-VERSAO-ANTIGA-CONVITE-01` (D49), `TOPO-APP-STRINGS-BACKUP-ICONE-01`, `TOPO-CONTENT-PROXIMA-VERSAO-01` e a T-104 (ver seção 6).

## 3. O que só o navegador prova (pendente)

- **WP-43:** relato do navegador, com o checklist no corpo do PR #99 e no WP. Pendentes do usuário no mesmo WP:
  - 4 baixos de copy: (a) "Perímetro do Polígono" em Title Case contra `metric_perimeter`; (b) UTM sem "um fuso por levantamento" e "sem conversão de referencial"; (c) descrição da UTM longa, "E e N", "your choice and free"; (d) grupos 3/5/2 desequilibrados a 1280;
  - "Perfil 2D" na landing contra "Perfil" no app 4.6.1 (R4; a D50 manteve);
  - aceitos visuais do ux, a confirmar com os olhos: barra de ações fixa nas capturas, laudo com 2/3 em branco, "CREA-SP 0000000", camadas lilás.
- **WP-39, roteiro B:** o usuário relatou "testei o bolão e funcionou" e a prévia do WhatsApp atualizou após limpar o cache. Não relatado: link sem o app, link no PC, passo 8.
- Grupo F (Safari no iPhone), seletor com 3+ línguas (WP-16), itens não medidos do WP-10 (contraste a 768, hover, impressão, `prefers-contrast`): seguem sem relato.

## 4. Próxima ação

**Do usuário:**
1. Relatar o que viu no navegador do WP-43 e decidir os 4 baixos de copy.
2. Confirmar a 4.6.1 a 100% na Play. Só então mesclar o PR #99 (hoje rascunho).
3. Fechar o roteiro B do WP-39 e responder os itens "sem resposta" da seção 2.

**Do agente:** depois do merge do #99 pelo usuário, conferir no ar (`curl -sI`, `node tools/test_convite.mjs --producao` com `dist/` de `master`), registrar "Publicado em" no WP-43 e preencher a seção 6. Sem número, `/wp` propõe o próximo (candidatos: WP-11, WP-21, WP-26 a 28, grupo F).

## 5. Decisões não registradas

Nenhuma. A emenda da D50 (capturas do emulador) está em `decisoes.md`. A base da branch, a versão-alvo v4.6.1, as fotos `trilha.jpg` e `arvore.jpg` livres (`bce3188`) e a escolha do hero estão no WP-43.

## 6. Esperando publicação

Nada de código. **Publicado em 2026-12-12:** PR #99 `develop → master` (merge `63178db` do usuário, run `Deploy` 48934890196 verde), com o WP-43 (agora `done`). Conferido no ar com `curl -sI` (200) e `node tools/test_convite.mjs --producao` ("tudo igual a dist/").

Esperam o próximo `/release` só os commits de docs desta branch (`chore/handoff-2026-12-11`), que ainda não chegaram a `develop`.

Texto legal: `sync_legal.py --todos --check` diz "nada a fazer" nos 8 documentos (2026-12-12). O risco da T-104 do TopoWalk continua: se o app publicar a política nova, rodar `/legal topowalk` (achado `TOPO-POLITICA-PERMISSOES-T104-01`).
