# Handoff

> Reescrito do zero a cada sessão por `/handoff` (`site-docs`). Não acumule histórico aqui —
> histórico é o git, `ESTADO.md` e os ADRs.

**Sessão de 2026-11-30 a 2026-12-01.** Branch `chore/handoff-2026-12-01` sobre `72cf7e7` (integração, PR #80 mesclado), só `.claude/context`, sem commit. O PR #37 (integração → `develop`) segue aberto e **não se mescla antes do deploy único** (D13).

## 1. Onde parei

**Em curso: WP-39 `doing`** na branch `feat/wp-39-teste-do-convite` (commits `022d500` e `fcd5122`, sem push): teste do convite com 132 vetores, 173 casos verdes sem rede, 14 linhas no contrato, passo no `deploy.yml`. Estado completo na emenda "Estado da implementação (2026-12-01)" do WP. **Faltam:** roteiro A do usuário, `"aparelho": "presente"` em `vetores.json` e o CI do #37 (o `pr.yml` só dispara em PR/push `develop`/`master`). Decididas nesta sessão: **D42** (trocar só os bytes do mockup do convite antigo, no deploy único), **D43** (WP-41: o agente compõe a arte, o usuário aprova) e **D44** (o deploy único sobe com tudo quando a 2.08.00 for à produção, sem data-limite; revoga 2026-12-15). Backlog novo: **WP-41** (imagem da prévia do convite atual), depende do WP-39 e do roteiro A **antes** dele. CI do #37: `02b4353` `success`; `72cf7e7` não li o fim.

## 2. Quebrado ou pela metade agora

- Nada quebrado no site. Pendências de ordem:
  - WP-38 para no pré-voo (D38: Premium ou Pro; o usuário vai analisar no código do app). WP-37 espera o WP-38 e a 2.08.00 na produção da Play (D44). WP-40 vem depois do deploy único e antes do WP-209 do app.
  - WP-16/17/18 (línguas) esperam a cláusula de prevalência do pt nos apps (`PREVALENCIA-PT-NOS-APPS-01`); uma busca simples nas políticas dos checkouts locais não a achou. **Lacuna:** nenhum WP traduz os termos de uso de TopoWalk e Pole Position nas outras línguas; dita ao usuário, sem resposta.
- **Sem resposta do usuário:** (1) a D13 "2.06.00" vale como "2.06.00 ou posterior"? (H75/H87 do app: a 2.06.00 não vai à Play; a D44 amarra o deploy à 2.08.00, mas não responde isto); (2) o WP-24 segue fora da `SEQUENCIA`?; (3) quem faz a arte da prévia do convite (WP-29, D32 (3)), agora só para `convite.html`; (4) termos nas outras línguas; (5) `verify.md` e `release.md` devem rodar o `test_convite.mjs` (pedido do arquiteto, aguarda o usuário); (6) `CONVITE-LINK-PRE-TAG-404-01`: algum build anterior à v1.14.15 circulou?; (7) os dois links do roteiro A (bolão v1 e v2 do passo 1).
- **Ambiente:** servidor da 8080 parado. O emulador 5580 foi desligado por mim em 30/11 e aparece ligado (outra sessão: não mexer; o 5582 sumiu). No `lotto-api34` ficaram Premium de debug e `sysui_demo_allowed` 1. `lychee` não está instalado localmente (o CI cobre). Node local 22.23.4 (projeto 22.23.5; `package.json` `^22.23.4`). O worktree `../lotto-expert-wp225` é de outra sessão.
- **Cuidados:** merge só do usuário, no GitHub; PR direto para a integração, sem branches empilhadas; o hook `rtk` reescreve comandos e o modo automático pode recusar lote com Agent e Bash juntos (mandar o Agent sozinho). Decisões ao usuário em questionário, recomendação primeiro.

## 3. O que só o navegador prova (pendente)

`python3 -m http.server 8080 -d dist`. Aceite A a E do WP-10 aprovado em 2026-11-30: não repetir. Pendente, nada visto:

- **Grupo F:** Safari no iPhone e Firefox (o `http.server` já escuta em toda a rede local: abrir pelo IP da máquina e parar depois): Home, uma landing, uma legal; sem `animation-timeline` o conteúdo continua visível.
- **WP-39, roteiro A (antes do `/release` e antes do WP-41), depois o B:** link real do convite, v1 e v2, no aparelho. O passo 5 (`--producao` contra o site atual) é do usuário; o que os agentes rodaram não o substitui.
- **Seletor com 3+ línguas** (WP-16).
- **Não medido no aceite final do WP-10:** contraste a 768, hover de links e do `summary` a 768, foco além das 70 primeiras paradas das legais, impressão, `prefers-contrast`.
- **Só depois do deploy único (D13):** resultados avançados do Google (`Organization`, `MobileApplication`); prévias do WhatsApp, X e LinkedIn; 404 em subcaminho no Pages; Search Console e cards (WP-11, WP-21); URLs dos termos na ficha da Play (WP-26 a 28).

## 4. Próxima ação

**Do agente:** nada que dependa só dele no WP-39; o PR da branch só se o usuário pedir. Depois do roteiro A: `"aparelho": "presente"`, CI do #37 e fechar o WP-39; então o WP-41.

**Do usuário, em ordem de impacto no prazo:**
1. decidir a D38, para o scanner livre (WP-37) ir no deploy único;
2. avisar quando a 2.08.00 for à produção da Play (D44: o deploy único sobe junto, sem data-limite; a versão na Play não foi verificada);
3. responder as quatro perguntas da §2;
4. fazer o roteiro A do WP-39 (dois links do passo 1) e responder as perguntas (5) e (6) da §2;
5. correções nos apps (achados `nota`) e apagar branches remotas já mescladas (cerca de 33 em `git branch -r --merged`; apagar é dele).

## 5. Decisões não registradas

Conferido em `decisoes.md`: nenhuma decisão nova desta sessão ficou sem registro (D37 a D41 constam). Ficam só nos WPs, por serem parâmetros locais: q88 fixo no gerador das imagens (WP-20), `bytes_css` medido + 20% e o recorte A (orçamento e WPs). Se virarem regra para código futuro, viram D ou ADR.

## 6. Esperando publicação

`origin/master..origin/develop`: 8 commits (`aac3710` #44, `46e6fb7` #42, `04f8639`, `be34eca` #41, `400d254`, `721eb84` #40, `09967ab`, `44e95af`), todos documentação e merges; `src/content/legal` vazio nesse intervalo. A integração `feat/wp-08-layout-unico` tem 339 commits (com merges) sobre `origin/develop`, com o texto legal dos WPs 26 a 28 e o bootstrap das outras legais. **Urgência:** os termos de uso ficam fora do ar até o deploy único (prazo do usuário: antes do fim de 2026). Deploy só pelo usuário via `/release` (`lighthouse` obrigatório em `master`, D22; rollback por tag). O deploy único espera: **WP-39 pronto** (D40) e a **2.08.00 na produção da Play** (D44, sem data-limite; a de 2026-12-15 da D39 foi revogada). Observação: a D13 pede a 2.06.00, que o app diz não ir à Play; leitura "ou posterior" a confirmar (§2, pergunta 1).

## 7. Escrituração

Triagem de `achados-novos.md` (2026-12-01): 1 em `triagem` (`CONVITE-LINK-PRE-TAG-404-01`, aguarda o usuário); os novos da sessão (WP-38 e WP-39, escrita) já têm destino. Nada a tachar. `check_plano.py` avisa só que WP-37/38 citam a D38, em aberto, o que é esperado.
