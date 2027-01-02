# Handoff

> Reescrito do zero a cada sessão por `/handoff` (`site-docs`). Não acumule histórico aqui —
> histórico é o git, `ESTADO.md` e os ADRs.

**Sessão de 2027-01-01.** Branch `feat/wp-45-landing-lottoexpert-preco`: empilhada sobre `feat/wp-46-legal-lottoexpert-2-09-01`; um PR para cada, os dois para `develop`. WP-44 mesclado em `develop` pelo PR #101 (`181c326`).

## 1. Onde parei

WP-46 (política e termos da 2.09.01) e WP-45 (landing sem preço fixo, versão 2.09.01) prontos; `blocked` só por passos do usuário. Verificação e auditoria verdes, sem `lychee` local.
WP-44 em `develop` (PR #101), `blocked`: faltam o relato do navegador e o `/release`.
O PR do WP-45 contém o do WP-46: é a versão completa. Ordem na seção 4.

## 2. Quebrado ou pela metade agora

- Nada quebrado no site. Rollback: `gh workflow run deploy.yml --ref pre-modernizacao` (run de ensaio 47480390216).
- **O site no ar está atrás do app:** os termos e a política do LottoExpert ainda são os de 24 de novembro, e a política não cita o RTDN, que já recebe eventos reais. Fecha com o `/release` do WP-44 e do WP-46.
- **`sync_legal.py` sem `--ref` engana no LottoExpert:** a `master` local do app está atrasada. Usar `--ref v2.09.01`, nunca `--forca` (`SYNC-LEGAL-REF-LOCAL-01`).
- **Roteiro B do WP-39 incompleto.** O WP segue `done` porque o roteiro B não segura o `done`. Faltam o link aberto sem o app, o link no PC e o passo 8 (instalação nova com `pm get-app-links`).
- **Resíduos do WP-43 não decididos:** os 4 baixos de copy, o "Perfil 2D" (R4; a D50 manteve) e os aceitos visuais do ux.
- `lychee` não está instalado localmente (o CI cobre).
- **Residuais do WP-45, para decisão do usuário:** destaque discreto do Anual (o ux recomenda manter) e `LANDING-PLANOS-HEADING-01`.
- `git merge` do agente é negado; o usuário atualiza branches com `!`. Não contornar.
- **Sem resposta do usuário, ainda valem:**
  - `OVERFLOW-LANDING-1PX` (hoje `nota`, agora visto também nas legais; vira WP só se o usuário vir rolagem horizontal);
  - trocar `unshare -rn` por `bwrap`;
  - WP-24 fora da `SEQUENCIA` de `tools/gen_estado.py`;
  - arte do WP-29;
  - termos de TopoWalk e Pole Position nas outras línguas (nenhum WP cobre);
  - apagar a branch `feat/wp-08-layout-unico` (local e remota; decisão do usuário).
- Fora do site, nos repositórios dos apps: `LOTTO-TERMOS-RENOVACAO-PRECO-01` (preço na renovação; resolver antes da primeira troca de preço), `LOTTO-POLITICA-PSEUDONIMIZACAO-DIVERGE-01`, `LOTTO-ONBOARDING-ESCONDE-CONVITE-01`, `LOTTO-VERSAO-ANTIGA-CONVITE-01` (D49), `TOPO-APP-STRINGS-BACKUP-ICONE-01`, `TOPO-CONTENT-PROXIMA-VERSAO-01` e a T-104 (`TOPO-POLITICA-PERMISSOES-T104-01`).
- TopoWalk está na tag v4.6.3 e `apps.ts` na v4.6.1, sem mudança de texto legal (`TOPO-TAG-4-6-3-01`, sem WP).

## 3. O que só o navegador prova (pendente)

- **WP-46, que cobre o WP-44** (360 e 1280, pt e en):
  - `/lottoexpert-terms.html` e `/en/lottoexpert-terms.html`: data de 1º de janeiro de 2027; §4 com a tabela de duas colunas, sem valor em R$ e sem a página rolar de lado.
  - `/lottoexpert-privacy.html` e `/en/lottoexpert-privacy.html`: mesma data; §4.10 com a contestação de cobrança; tabela do §9.1 sem a página rolar de lado (há 1 a 4 px já conhecidos); trocar de idioma mantém a seção.
- **WP-45:** `/lottoexpert.html` e `/en/lottoexpert.html`, seção de planos, a 360, 768 e 1280: os três cartões sem valor não parecem vazios e o Anual segue em destaque. Na Home, a data do LottoExpert.
- **WP-39, roteiro B:** o usuário relatou "testei o bolão e funcionou" e a prévia do WhatsApp atualizou após limpar o cache. Não relatado: link sem o app, link no PC, passo 8.
- **WP-43:** o usuário relatou "navegador ok" em geral. Os 4 baixos de copy (Title Case de "Perímetro do Polígono", UTM sem "um fuso por levantamento", descrição longa da UTM, grupos 3/5/2 a 1280), o "Perfil 2D" e os aceitos visuais do ux (barra de ações fixa nas capturas, laudo com 2/3 em branco, "CREA-SP 0000000", camadas lilás) não foram decididos um a um.
- Grupo F (Safari no iPhone), seletor com 3+ línguas (WP-16), itens não medidos do WP-10 (contraste a 768, hover, impressão, `prefers-contrast`): seguem sem relato.

## 4. Próxima ação

**Do usuário, nesta ordem:**
1. Roteiro do navegador do WP-46 e do WP-45 (seção 3) e reportar.
2. Com a 2.09.01 em produção na Play: mesclar o PR do WP-45, que leva tudo, e `/release`. Se a Play demorar, mesclar só o PR do WP-46 e fazer o `/release` antes.
3. Só então trocar o preço na loja, com a maioria na 2.09.01 e `LOTTO-TERMOS-RENOVACAO-PRECO-01` decidido.

Quando puder: fechar o roteiro B do WP-39 e responder os itens "sem resposta" da seção 2.

## 5. Decisões não registradas

Nenhuma. A D51 está em `decisoes.md`.

## 6. Esperando publicação

- **WP-44:** em `develop` (PR #101, `181c326`), não em `master`.
- **WP-46 e WP-45:** em PR para `develop`.
- **Texto legal:** só o LottoExpert foi conferido hoje, contra a `v2.09.01`. Os outros apps foram conferidos em 2026-12-12 ("nada a fazer"). O risco da T-104 do TopoWalk continua: se o app publicar a política nova, rodar `/legal topowalk`.
