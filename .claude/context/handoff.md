# Handoff

> Reescrito do zero a cada sessão por `/handoff` (`site-docs`). Não acumule histórico aqui —
> histórico é o git, `ESTADO.md` e os ADRs.

**Sessão de 2026-11-30: aceite final e fechamento do WP-10.** Branch `feat/wp-10-aceite-final` sobre `a99b021` (merge do PR #77), só `.claude/context` e a nota da `SEQUENCIA`, sem commit nem PR. O PR #37 (integração → `develop`) segue aberto e **não se mescla antes do deploy único** (D13).

## 1. Onde parei

WP-10 `done` (2026-11-30): integrado, não publicado (D13). CI do #37 em `a99b021`, run 46557276029, `success` nos três jobs. Acessibilidade 100 nas 27 páginas; contraste sem falha (menor texto 5,06); navegador A a E aprovado. Achados do WP-10 todos destinados. Primeiros da `SEQUENCIA` agora (usuário, 2026-12-01): **WP-39** (teste do link do convite; D40 decidida: trava o deploy único), depois WP-38 (para no pré-voo: D38 em aberto) e WP-37 (espera o WP-38 e o app 2.08.00 na Play a 100%). Depois deles, o WP-31, que espera o deploy único (`/release` próprio); sem essa espera, o primeiro é o WP-16 (WP-15 `done`; pré-condição: `diff` do pt espelhado contra a origem vazio, WP-16 passo 1).

## 2. Quebrado ou pela metade agora

- Nada quebrado. **WP-40 (`convite.html`, ADR-060 do app) na `SEQUENCIA` antes do WP-23** (D41 decidida: depois do deploy único, `/release` próprio, antes do WP-209 do app na Play; a página antiga recebe só o WP-23, e o WP-24 e o WP-29 miram a nova). WP-18 e WP-24 dependem do WP-10 (agora `done`); o WP-24 ainda espera o WP-23, que espera o deploy único.
- **Arte da prévia do convite (WP-29, D32 (3)) sem dono:** perguntado, sem resposta.
- **Ambiente:** emulador 5580 desligado, demo mode encerrado; `emulator-5582` (`pole-api36`) é de outra sessão. No `lotto-api34` ficaram Premium de debug ligado e `sysui_demo_allowed` 1. Servidor da 8080 parado. `lychee` não está instalado localmente (o CI cobre).
- **Cuidados:** o merge local é barrado pela permissão (agente abre o PR, usuário mescla). PR direto para a integração, sem branches empilhadas (causou o #58). Não rode `npm ci` em worktree com `node_modules` em symlink. Em laço com `pgrep`, use `^python3 tools/lighthouse.py`.

## 3. O que só o navegador prova (pendente)

`python3 -m http.server 8080 -d dist`. Aprovado pelo usuário em 2026-11-30 ("tudo certo", grupos A a E do aceite final: casca, Home, LottoExpert inteira, TopoWalk, Pole Position, EclipseGo e legais, incluindo as novas): não repetir. Pendente:

- **Safari no iPhone e Firefox** (grupo F; `-b 0.0.0.0` para o iPhone): Home, uma landing, uma legal; sem `animation-timeline` o conteúdo continua visível. O usuário deixou para depois do deploy.
- **Não medido pelo `site-ux`** (olho): hover de links e do `summary` a 768, foco além das 70 primeiras paradas das legais, impressão, `prefers-contrast`.
- **Só depois do deploy único (D13):** resultados avançados do Google em `Organization` e `MobileApplication` (WP-35); prévias do WhatsApp, X e LinkedIn (home, uma landing pt, uma en, uma legal; convite inalterado, WP-20); 404 em `/x/y` no Pages; Search Console e cards (WP-11, WP-21); WP-23.
- **Herdado:** seletor com 3+ línguas (WP-16).

## 4. Próxima ação

**Do agente:** abrir o PR desta branch para a integração, se o usuário pedir (nada foi commitado nem enviado). Depois, `/wp WP-39` e a `SEQUENCIA` do `ESTADO.md`.

**Do usuário, em ordem de impacto no prazo:**
1. fazer o roteiro A do WP-39 quando ele chegar lá (trava o deploy único, D40), e dizer quem faz a arte da prévia do convite (WP-29);
2. confirmar que a versão do LottoExpert que libera o deploy único está na produção da Play (a D13 pede a 2.06.00; a D39 (a1), de 2026-12-01, faz o deploy único esperar a **2.08.00 a 100% do rollout até 2026-12-15** e, passada a data, subir sem o WP-37; o código do app está na 2.07.02, nada verificado na Play), e decidir a D38 (nome do plano, WP-38);
3. correções nos apps (achados `nota`): TopoWalk (furos de camada no mapa, nome da exclusão, PDF com título colado, `help_a1`/`help_a15`, termos sem data nova); Pole (Maps legacy http, rótulos mistos, pista aberta, título da análise, política sem data nova, "Hyppolito" sem acento nos termos: rodar `/legal poleposition` de novo);
4. mesclar o PR desta branch (aceite final) e apagar branches já mescladas: remotas `feat/wp-30-revisao-visual`, `feat/wp-26-termos-topowalk`, `feat/wp-27-termos-eclipsego`, `feat/wp-28-termos-poleposition`; locais `feat/wp-10-fatia-9-lottoexpert`, `docs/wp-27-ampliado-wp-29-respostas-fatia-9`.

**Depois do deploy:** cadastrar as URLs dos termos (TopoWalk, EclipseGo, Pole Position) na ficha da Play (pergunta 8 dos WPs 26–28).

## 5. Decisões não registradas

Conferido em `decisoes.md` (nenhuma destas consta lá):
- **q88 fixo no gerador** das imagens do WP-20, em vez da maior qualidade que cabe (a maior dava 249–303 KB, no limite do WhatsApp). Registrado só no WP-20.
- **Capturas do WP-34 no emulador**, não no aparelho. Registrado só no WP-34.
- **`bytes_imagem` medido + 20%** (WP-34). Registrado só no WP-34.
- **Opção B do LottoExpert (bolão) e do EclipseGo (ícone e nome) e o alt da marca:** seção "Aprovação das imagens" do WP-20 (resposta do usuário, não é decisão de produto aberta).
- Ordem WP-10 antes do WP-32 e PR direto para a integração: só na `SEQUENCIA` e nos cuidados acima.
- O usuário prefere decisões em questionário com a recomendação primeiro.

Por quê não foram: são parâmetros e escolhas locais a um WP, com o registro no WP. Se algum virar regra para código futuro, vira D ou ADR.

## 6. Esperando publicação

Registrado em 2026-11-29 (não reconferido nesta sessão): `origin/develop` tem 8 commits à frente de `origin/master`, todos de documentação e merges, e `git log origin/master..origin/develop -- src/content/legal` é vazio. O grosso espera na integração `feat/wp-08-layout-unico` (PR #37, aberto), com o texto legal dos WPs 26 a 28 e o bootstrap das outras legais; o WP-10 entra nela. **Urgência:** os termos de uso ficam fora do ar até o deploy único (prazo do usuário: antes do fim de 2026). Deploy só pelo usuário via `/release` (`lighthouse` obrigatório em `master`, D22; rollback por tag). O que o registro diz que ainda se espera: a versão do LottoExpert na Play (D13 cita a 2.06.00; desde 2026-12-01, pela D39 (a1), também a **2.08.00 a 100% do rollout, até 2026-12-15**; passada a data, o deploy único sobe sem o WP-37, que vai em `/release` próprio; o código do app está na 2.07.02, o scanner livre (WP-225 do app) já tem código na branch dele, `dbce4f2d`/`4871e29a`, sem tag nem publicação e sem tocar no codec do convite, e a Play **não foi verificada**; **observação, a D13 não foi mudada:** o `humano.md` do app (H75, H87) diz que a 2.06.00 não vai à Play e a 2.07.00 vai direto, então a nota da D13 que pede a 2.06.00 se lê como "a 2.06.00 ou posterior", a confirmar com o usuário; desde 2026-12-01 a D40 também faz o deploy único esperar o **WP-39**). O aceite final da 10b, que antes constava aqui, está feito. Grupo F do navegador e itens pós-deploy: §3.

## 7. Escrituração

Triagem de `achados-novos.md` (2026-11-30, fechamento do WP-10): nenhum em `triagem`; nenhum aberto com destino `WP-10`. `resolvido` (15, evidência em cada linha): `SUCCESS-DOIS-VALORES-01`, `LANDINGS-RESIDUO-RODADA-2-01`, `EXPORT-COPY-SEM-ORIGEM-01`, `LANDINGS-URL-E-PLAY-01`, `TAILWIND3-NPM-AUDIT-01`, `TOPO-PT-HTML-DIVERGE-01`, `POLE-PT-HTML-DIVERGE-01`, `TOPO-CONTRASTE-AA-01`, `TOPOWALK-SELO-CONTRASTE-01`, `POLE-EN-ROTULOS-PT-01`, `A11Y-LH-BASELINE-WP12-01`, `POLE-PRINTS-2X-01`, `POLE-MOCKUP-CURSOR-01`, `BOTAO-ATIVO-CONTRASTE-01`, `HERO-ASPECT-RETRATO-01`. `aceito` (usuário): `BORDAS-EDGE-ABAIXO-3-1-01`. `nota` (usuário): `LITERAIS-SEM-TOKEN-LEGAL-01`, `POLE-TRACADO-INTERLAGOS-01`.
