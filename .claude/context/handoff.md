# Handoff

> Reescrito do zero a cada sessão por `/handoff` (`site-docs`). Não acumule histórico aqui —
> histórico é o git, `ESTADO.md` e os ADRs.

**Sessão de 2026-11-30 a 2026-12-01.** Branch `chore/handoff-2026-12-01` sobre `72cf7e7` (integração, PR #80 mesclado), só `.claude/context`, sem commit. O PR #37 (integração → `develop`) segue aberto e **não se mescla antes do deploy único** (D13).

## 1. Onde parei

Fora do ciclo de um WP: fechamento de sessão, sem WP aberto. Mesclados na integração nesta sessão: WP-20 (#69), WP-35 (#70/#71), WP-36 (#72/#73) e o WP-10 inteiro (#74 a #78), todos `done`; backlog novo WP-37/38 (#79) e WP-39/40 (#80), com D37, D39, D40 e D41 decididas e **D38 em aberto**. CI do #37: `02b4353` `success` (run 46565669707); `72cf7e7` (run 46568210841), na última leitura, `plano` e `site` `success` e `lighthouse` ainda rodando (não li o fim). Primeiro da `SEQUENCIA`: **WP-39** (livre para `/wp`; trava o deploy único, D40; branch `feat/wp-39-teste-do-convite` da integração).

## 2. Quebrado ou pela metade agora

- Nada quebrado no site. Pendências de ordem:
  - WP-38 para no pré-voo (D38: Premium ou Pro; o usuário vai analisar no código do app). WP-37 espera o WP-38 e a 2.08.00 a 100% na Play. WP-40 vem depois do deploy único e antes do WP-209 do app.
  - WP-16/17/18 (línguas) esperam a cláusula de prevalência do pt nos apps (`PREVALENCIA-PT-NOS-APPS-01`); uma busca simples nas políticas dos checkouts locais não a achou. **Lacuna:** nenhum WP traduz os termos de uso de TopoWalk e Pole Position nas outras línguas; dita ao usuário, sem resposta.
- **Sem resposta do usuário:** (1) a D13 "2.06.00" vale como "2.06.00 ou posterior"? (H75/H87 do app: a 2.06.00 não vai à Play); (2) o WP-24 segue fora da `SEQUENCIA`?; (3) quem faz a arte da prévia do convite (WP-29, D32 (3)), agora só para `convite.html`; (4) termos nas outras línguas.
- **Ambiente:** servidor da 8080 parado. O emulador 5580 foi desligado por mim em 30/11 e aparece ligado (outra sessão: não mexer; o 5582 sumiu). No `lotto-api34` ficaram Premium de debug e `sysui_demo_allowed` 1. `lychee` não está instalado localmente (o CI cobre). Node local 22.23.4 (projeto 22.23.5; `package.json` `^22.23.4`). O worktree `../lotto-expert-wp225` é de outra sessão.
- **Cuidados:** merge só do usuário, no GitHub; PR direto para a integração, sem branches empilhadas; o hook `rtk` reescreve comandos e o modo automático pode recusar lote com Agent e Bash juntos (mandar o Agent sozinho). Decisões ao usuário em questionário, recomendação primeiro.

## 3. O que só o navegador prova (pendente)

`python3 -m http.server 8080 -d dist`. Aceite A a E do WP-10 aprovado em 2026-11-30: não repetir. Pendente, nada visto:

- **Grupo F:** Safari no iPhone e Firefox (o `http.server` já escuta em toda a rede local: abrir pelo IP da máquina e parar depois): Home, uma landing, uma legal; sem `animation-timeline` o conteúdo continua visível.
- **WP-39, roteiros A e B:** link real do convite, v1 e v2, no aparelho.
- **Seletor com 3+ línguas** (WP-16).
- **Não medido no aceite final do WP-10:** contraste a 768, hover de links e do `summary` a 768, foco além das 70 primeiras paradas das legais, impressão, `prefers-contrast`.
- **Só depois do deploy único (D13):** resultados avançados do Google (`Organization`, `MobileApplication`); prévias do WhatsApp, X e LinkedIn; 404 em subcaminho no Pages; Search Console e cards (WP-11, WP-21); URLs dos termos na ficha da Play (WP-26 a 28).

## 4. Próxima ação

**Do agente:** `/wp WP-39`. O PR desta branch só se o usuário pedir.

**Do usuário, em ordem de impacto no prazo:**
1. decidir a D38 antes de **2026-12-15**, para o scanner livre (WP-37) ir no deploy único;
2. verificar na Play a 2.08.00 e o rollout (D39: o deploy único espera 2.08.00 a 100% até 2026-12-15, senão sobe sem o WP-37; a versão na Play não foi verificada);
3. responder as quatro perguntas da §2;
4. fazer o roteiro A do WP-39 quando chegar lá;
5. correções nos apps (achados `nota`) e apagar branches remotas já mescladas (cerca de 33 em `git branch -r --merged`; apagar é dele).

## 5. Decisões não registradas

Conferido em `decisoes.md`: nenhuma decisão nova desta sessão ficou sem registro (D37 a D41 constam). Ficam só nos WPs, por serem parâmetros locais: q88 fixo no gerador das imagens (WP-20), `bytes_css` medido + 20% e o recorte A (orçamento e WPs). Se virarem regra para código futuro, viram D ou ADR.

## 6. Esperando publicação

`origin/master..origin/develop`: 8 commits (`aac3710` #44, `46e6fb7` #42, `04f8639`, `be34eca` #41, `400d254`, `721eb84` #40, `09967ab`, `44e95af`), todos documentação e merges; `src/content/legal` vazio nesse intervalo. A integração `feat/wp-08-layout-unico` tem 339 commits (com merges) sobre `origin/develop`, com o texto legal dos WPs 26 a 28 e o bootstrap das outras legais. **Urgência:** os termos de uso ficam fora do ar até o deploy único (prazo do usuário: antes do fim de 2026). Deploy só pelo usuário via `/release` (`lighthouse` obrigatório em `master`, D22; rollback por tag). O deploy único espera: **WP-39 pronto** (D40) e a **2.08.00 a 100% na Play até 2026-12-15** (D39), senão sobe sem o WP-37. Observação: a D13 pede a 2.06.00, que o app diz não ir à Play; leitura "ou posterior" a confirmar (§2, pergunta 1).

## 7. Escrituração

Triagem de `achados-novos.md` (2026-12-01): nenhum em `triagem`; os novos da sessão (WP-38 e WP-39, escrita) já têm destino. Nada a tachar. `check_plano.py` avisa só que WP-37/38 citam a D38, em aberto, o que é esperado.
