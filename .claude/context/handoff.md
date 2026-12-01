# Handoff

> Reescrito do zero a cada sessão por `/handoff` (`site-docs`). Não acumule histórico aqui —
> histórico é o git, `ESTADO.md` e os ADRs.

**Sessão de 2026-11-30 a 2026-12-01.** Branch `chore/handoff-2026-12-01` sobre `72cf7e7` (integração, PR #80 mesclado), só `.claude/context`, sem commit; escrituração do WP-38 feita em `feat/wp-38-nome-do-plano-lottoexpert`, sem commit. O PR #37 (integração → `develop`) segue aberto e **não se mescla antes do deploy único** (D13).

## 1. Onde parei

**WP-37 `doing`**: captura e página aprovadas pelo usuário; auditoria (QA, UX, SEO/perf) sem bloqueador; falta o PR para a integração e o CI do #37 (lychee não rodou local). **WP-39 `blocked`**, só no roteiro A do usuário. **WP-41 `todo`**: não trava; adiantá-lo ao WP-39 foi sugerido, não decidido.
**Ponto novo, do usuário, antes do deploy único:** o espelho legal do LottoExpert está atrás da tag 2.08.00 (`LEGAL-LOTTO-ESPELHO-ATRASADO-01`, §4.8 do bolão); decidir `/legal lottoexpert` e a FAQ (`LOTTO-FAQ-SERVIDORES-BOLAO-01`). `sync_legal.py --check` dá falso verde (ref local atrasada).

## 2. Quebrado ou pela metade agora

- Nada quebrado no site. Pendências de ordem:
  - WP-37 `doing` (D45): entra na integração antes de a 2.08.00 estar em produção; `hero.png` (captura nova da Home) é alvo. WP-41 depende do WP-39 e do roteiro A **antes** dele. WP-40 vem depois do deploy único e antes do WP-209 do app.
  - WP-16/17/18 (línguas) esperam a cláusula de prevalência do pt nos apps (`PREVALENCIA-PT-NOS-APPS-01`); uma busca simples nas políticas dos checkouts locais não a achou. **Lacuna:** nenhum WP traduz os termos de uso de TopoWalk e Pole Position nas outras línguas; dita ao usuário, sem resposta.
- **Sem resposta do usuário:** (1) a D13 "2.06.00" vale como "2.06.00 ou posterior"? (a D44 amarra o deploy à 2.08.00, mas não responde isto); (2) o WP-24 segue fora da `SEQUENCIA`?; (3) quem faz a arte da prévia do convite (WP-29, D32 (3)), agora só para `convite.html`; (4) termos nas outras línguas; (5) `CONVITE-LINK-PRE-TAG-404-01`: algum build anterior à v1.14.15 circulou?; (6) os dois links do roteiro A (bolão v1 e v2 do passo 1). Respondida: a antiga (5), `verify.md` e `release.md` rodarem o `test_convite.mjs`, está na branch `chore/verify-e-release-convite`.
- **Ambiente:** servidor da 8080 parado. O emulador 5580 aparece ligado (outra sessão: não mexer). No `lotto-api34` ficaram Premium de debug e `sysui_demo_allowed` 1. `lychee` não está instalado localmente (o CI cobre). Node local 22.23.4 (projeto 22.23.5). O worktree `../lotto-expert-wp225` é de outra sessão.
- **Cuidados:** merge só do usuário, no GitHub; PR direto para a integração, sem branches empilhadas; o hook `rtk` reescreve comandos e o modo automático pode recusar lote com Agent e Bash juntos (mandar o Agent sozinho). Decisões ao usuário em questionário, recomendação primeiro.

## 3. O que só o navegador prova (pendente)

`npm run build && python3 -m http.server 8080 -d dist`. Aceite A a E do WP-10 aprovado em 2026-11-30: não repetir. Pendente, nada visto:

- **WP-39, roteiro A (antes do `/release` e antes do WP-41), depois o B:** link real do convite, v1 e v2, no aparelho. O passo 5 (`--producao` contra o site atual) é do usuário; o que os agentes rodaram não o substitui.
- **Grupo F:** Safari no iPhone e Firefox (abrir pelo IP da máquina e parar o servidor depois): Home, uma landing, uma legal; sem `animation-timeline` o conteúdo continua visível.
- **Seletor com 3+ línguas** (WP-16).
- **Não medido no aceite final do WP-10:** contraste a 768, hover de links e do `summary` a 768, foco além das 70 primeiras paradas das legais, impressão, `prefers-contrast`.
- **Só depois do deploy único (D13):** resultados avançados do Google (`Organization`, `MobileApplication`); prévias do WhatsApp, X e LinkedIn; 404 em subcaminho no Pages; Search Console e cards (WP-11, WP-21); URLs dos termos na ficha da Play (WP-26 a 28).

## 4. Próxima ação

**Do agente:** terminar o WP-37 (D45; a aprovação de `hero.png` é do usuário). Depois do roteiro A: `"aparelho": "presente"` em `vetores.json`, fechar o WP-39, então o WP-41.

**Do usuário, em ordem de impacto no prazo:**
1. roteiro A do WP-39 (dois links do app): libera o WP-39 e o WP-41;
2. avisar quando a 2.08.00 for à produção da Play (D44: o deploy único sobe junto, sem data-limite);
3. responder as perguntas da §2;
4. correções nos apps (achados `nota`) e apagar branches remotas já mescladas (cerca de 33 em `git branch -r --merged`; apagar é dele).

## 5. Decisões não registradas

Conferido em `decisoes.md`: nenhuma decisão nova desta sessão ficou sem registro (D37 a D41 constam). Ficam só nos WPs, por serem parâmetros locais: q88 fixo no gerador das imagens (WP-20), `bytes_css` medido + 20% e o recorte A (orçamento e WPs). Se virarem regra para código futuro, viram D ou ADR.

## 6. Esperando publicação

`origin/master..origin/develop`: 8 commits (`aac3710` #44, `46e6fb7` #42, `04f8639`, `be34eca` #41, `400d254`, `721eb84` #40, `09967ab`, `44e95af`), todos documentação e merges; `src/content/legal` vazio nesse intervalo. A integração `feat/wp-08-layout-unico` tem 339 commits (com merges) sobre `origin/develop`, com o texto legal dos WPs 26 a 28 e o bootstrap das outras legais. **Urgência:** os termos de uso ficam fora do ar até o deploy único (prazo do usuário: antes do fim de 2026). Deploy só pelo usuário via `/release` (`lighthouse` obrigatório em `master`, D22; rollback por tag). O deploy único espera: **WP-39 pronto** (D40) e a **2.08.00 na produção da Play** (D44, sem data-limite; a de 2026-12-15 da D39 foi revogada). **Pendência (D45):** com o WP-37 na integração, o `/release` precisa exigir do usuário a confirmação da 2.08.00 a 100% do rollout; `release.md` ainda não pede isso e o `done` do WP não avisa. Sem a confirmação: não sobe, ou reverte-se o merge do WP-37. Depois do deploy, o usuário confere no aparelho (2.08.00 da Play, plano grátis) o que a landing promete. Observação: a D13 pede a 2.06.00, que o app diz não ir à Play; leitura "ou posterior" a confirmar (§2, pergunta 1).

## 7. Escrituração

Triagem de `achados-novos.md` (2026-12-01): 1 em `triagem` (`CONVITE-LINK-PRE-TAG-404-01`, aguarda o usuário); os novos da sessão (WP-38 e WP-39, escrita) já têm destino. Nada a tachar.
