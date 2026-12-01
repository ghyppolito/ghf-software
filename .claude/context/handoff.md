# Handoff

> Reescrito do zero a cada sessão por `/handoff` (`site-docs`). Não acumule histórico aqui —
> histórico é o git, `ESTADO.md` e os ADRs.

**Sessão de 2026-11-29, com a fatia 9 parcial e a 10b técnica de 2026-11-30.** Branch atual `feat/wp-10-fatia-10b-9` (commit `27e8dc8`, sem push nem PR, sobre `4ac5ae7`, o merge do PR #75 da 10b técnica); o handoff base é de `chore/handoff-2026-11-29`. O PR #37 (integração → `develop`) segue aberto e **não se mescla antes do deploy único** (D13).

## 1. Onde parei

WP-20, WP-32 a WP-36 `done` e na integração, nada publicado (D13). WP-36: PR #72 em `80ce65d`, CI do #37 verde nos três jobs (run 46481732497). WP-35 (#70, `83efc7d`) e o WP-20 (imagens aprovadas a 360 px) fecharam em 2026-11-30; D37 decidida (#68).
O usuário aprovou o alt do EclipseGo e deixou o mapa do TopoWalk como está. O WP-20 mesclado (#67) está em `6af1a45`.
Primeiro da sequência: WP-10 (`doing`). Scanner da fatia 9 mesclado (#74); 10b técnica mesclada (#75, `4ac5ae7`; CI do #37 nesse commit, run 46545047457, `success`). **10b-9 entregue em `27e8dc8` e `7e357ae`** (cinco achados fechados, um parcial), auditada, PR aberto pelo agente (merge do usuário). Faltam a prestação de contas da fatia 9 (sorteio de 01/12) e o aceite final da 10b.

## 2. Quebrado ou pela metade agora

- **WP-36** `done`. Os dois achados novos são `nota`.
- **WP-35** `done`. Achados novos: dois no WP-36 (resolvidos), cinco `nota`. O SVG do handoff (D37 a2) é `nota`, sem dono.
- **Arte da prévia do convite (WP-29, D32 (3)) sem dono:** perguntado, sem resposta.
- **WP-10 `doing`, não fecha:** 10b técnica mesclada (#75). 10b-9 em `27e8dc8` e `7e357ae` (PR aberto, merge do usuário): régua de publicidade lê a landing do LottoExpert, §17 (e) cobra cada caixa legal, `test:landing` 64 casos, `/verify` roda os testes do CI. Verde no estado final: gen_estado, check_plano, build, `check_site` (28 páginas, 810 links), contrato, html-validate, unittest, `test:css` 21, `test:landing` 64; `dist/` idêntico. **Lighthouse não repetido** (`dist/` idêntico) e **`lychee` não instalado**; `sync_legal --todos --check` "nada a fazer" nos quatro apps.
  - falta a prestação de contas da fatia 9: emulador `lotto-api34` (porta 5580), bolão #3093 lacrado, sorteio em 01/12. **Ninguém verificou que a tela aparece;** fica em cartão até lá. O #3092 está sorteado sem lacre (`LOTTO-BOLAO-SORTEADO-SEM-LACRE-01`).
  - falta o aceite final da 10b: checklist de navegador completo, tabela de contraste, Lighthouse de acessibilidade ≥ 95 em todas as páginas. Ajuste futuro, sem WP: `POLE-TRACADO-INTERLAGOS-01`.
  - achados em aberto do WP-10: `LOTTO-BYTES-TOTAL-FOLGA-01` (a quarta captura deve estourar o `bytes_total`) e `TAILWIND-CONFIG-CITADO-01` (resíduo: `site-arquiteto.md:22` e `:25`, `site-ux.md:14`, `:18` e `:20`; edição dos agentes não autorizada); `SCANNER-PNG-PESO-REPO-01` é `aceito`.
- **Ambiente:** servidores e emulador 5580 desligados. `emulator-5582` (`pole-api36`) é de outra sessão: não mexer. No `lotto-api34` ficaram Premium de debug ligado e `sysui_demo_allowed` 1. `lychee` não está instalado localmente (o CI cobre). Lighthouse do WP-20 não foi repetido no `271c551` localmente; o CI do #37 o cobriu em `6af1a45`.
- **Cuidados:** o merge local é barrado pela permissão (agente abre o PR, usuário mescla). PR direto para a integração, sem branches empilhadas (causou o #58). Não rode `npm ci` em worktree com `node_modules` em symlink. Em laço com `pgrep`, use `^python3 tools/lighthouse.py`.

## 3. O que só o navegador prova (pendente)

`python3 -m http.server 8080 -d dist`. Reportado pelo usuário e **fechado**: WP-33 ("naveguei o site todo, tudo ok") e WP-34 ("validei a tela do lotto expert e esta ok").

- **WP-35 (só depois do deploy único):** teste de resultados avançados do Google em `Organization` e `MobileApplication` (não verificado). Sem `-v2`: prévia do WhatsApp não se aplica.
- **WP-20:** o usuário viu os rascunhos numa página local, **não as páginas** (as imagens publicadas foram aprovadas a 360 px em 2026-11-30). Prévias no WhatsApp/X/LinkedIn (home, uma landing pt, uma en, uma legal; convite inalterado) só depois do deploy único.
- **WP-30:** foco por Tab nas 4 cores de acento; Ctrl+P de uma legal; hover do sumário das legais; `prefers-reduced-motion`; Safari e Firefox sem `animation-timeline`.
- **Páginas novas (WP-26 a 28):** `/topowalk-terms.html`, `/eclipsego-terms.html`, `/poleposition-terms.html` (pt e `/en/`); `/topowalk-privacy.html` (16 seções); `/en/poleposition-privacy.html` seção 2; landings `/topowalk.html` e `/poleposition.html` a 360, 768 e 1280.
- **Fatia 9 (LottoExpert):** a seção Funcionalidades com o scanner está aprovada ("Está ok", 2026-11-30, `/lottoexpert.html` e `/en/` a 360/768/1280). Não aprovado ainda, a 360/768/1280: recorte do hero, CTA da Play acima da dobra a 1280×720, tabela a 360 rolando com foco, selo 18, FAQ, contraste do violeta.
- **10b técnica (WP-10):** a 404 e o ícone do EclipseGo a 2x estão aprovados ("Está ok", 2026-11-30). Resto do checklist da 10b: ver o WP-10, "Falta para fechar".
- **Fatias 3, 4, 5, 6 e 10a do WP-10:** checklists nos blocos "Estado" de `wps/WP-10-*.md` (legais, 404, FAQ do EclipseGo, Home a 1024, Rich Results Test em `/` e `/eclipsego.html`). Safari pelo iPhone (`-b 0.0.0.0`).
- **Herdados:** seletor com 3+ línguas (WP-16); Search Console e cards no deploy único (WP-11, WP-21); 404 em `/x/y` só no Pages; WP-23 depois do deploy.

## 4. Próxima ação

**Do agente:** depois do sorteio de 01/12, capturar a prestação de contas no `lotto-api34` (#3093) e verificar que a tela aparece; fechar a fatia 9; depois o aceite final da 10b (contraste, a11y ≥ 95, `lychee`, CI, Lighthouse repetido em `f1d3d2c` ou depois). Decidir com o usuário a folga do `bytes_total`. A sequência começa no WP-10, `doing`.

**Do usuário, em ordem de impacto no prazo** (abrir o PR da branch `feat/wp-10-fatia-10b-9` para a integração, ou pedir que o agente abra, é dele; autorizar a edição de `site-arquiteto.md` e `site-ux.md` fecha o `TAILWIND-CONFIG-CITADO-01`):
1. dizer quem faz a arte da prévia do convite (WP-29);
2. confirmar que a versão do LottoExpert que libera o deploy único está na produção da Play (a D13 fala da 2.06.00; o app está na 2.07.02, e isso não foi verificado na Play) e autorizar a folga do `bytes_total` de `/lottoexpert.html` se a quarta captura estourar;
3. correções nos apps (achados `nota`): TopoWalk (furos de camada no mapa, nome da exclusão, PDF com título colado, `help_a1`/`help_a15`, termos sem data nova); Pole (Maps legacy http, rótulos mistos, pista aberta, título da análise, política sem data nova, "Hyppolito" sem acento nos termos: rodar `/legal poleposition` de novo);
4. checklists da seção 3;
5. apagar branches remotas já mescladas: `feat/wp-30-revisao-visual`, `feat/wp-26-termos-topowalk`, `feat/wp-27-termos-eclipsego`, `feat/wp-28-termos-poleposition`; locais: `feat/wp-10-fatia-9-lottoexpert`, `docs/wp-27-ampliado-wp-29-respostas-fatia-9`.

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

`git log --oneline origin/master..origin/develop` (após `git fetch`, 2026-11-29): **8 commits**, 4 deles merges (a saída condensada do `rtk` omite os merges; use `rtk bypass git log`):

```
aac3710 46e6fb7 7018a39 | Merge pull request #44 from ghyppolito/hotfix/legal-poleposition-outubro
46e6fb7 be34eca 04f8639 | Merge pull request #42 from ghyppolito/docs/achados-convite-bolao
04f8639 400d254 | docs: D13 — modernização vai ao ar num único deploy
be34eca 721eb84 400d254 | Merge pull request #41 from ghyppolito/docs/achados-convite-bolao
400d254 721eb84 | docs: achados de risco ao compartilhamento do convite do bolão
721eb84 1e9d7e5 09967ab | Merge pull request #40 from ghyppolito/docs/publicacao-wp-07
09967ab 44e95af | WP-07: indentação da linha do WP-19 na SEQUENCIA
44e95af 1e9d7e5 | WP-07: done — publicado em 2026-10-14 por GitHub Actions
```

Documentação e merges (formato: hash, pais, assunto; o #44 é o merge de volta do hotfix legal do Pole Position); `git log origin/master..origin/develop -- src/content/legal` vazio. O grosso espera na integração `feat/wp-08-layout-unico` (294 commits sobre `origin/develop`), com texto legal: WP-26 (TopoWalk), WP-27 (EclipseGo), WP-28 (Pole Position) e o bootstrap das outras legais. **Urgência:** os termos de uso ficam fora do ar até o deploy único (prazo do usuário: antes do fim de 2026). PR #37 não se mescla. Deploy só pelo usuário via `/release` (`lighthouse` obrigatório em `master`, D22; rollback por tag). Espera: a versão do LottoExpert na Play (não verificada), a fatia 9 e a 10b do WP-10, o WP-20 (fechado, `done`).

## 7. Escrituração

Triagem de `achados-novos.md` (2026-11-30, 10b-9): um em `triagem` (`LANDING-FIXTURE-SEM-META-01`). `resolvido` em `27e8dc8`: `FONTES-PUBLICIDADE-LOTTO-SEM-LANDING-01`, `LANDING-FORMA-MUTACOES-VIVAS-01`, `CHECK-17E-CAIXAS-LEGAIS-SEM-COBRANCA-01`, `LEGALLAYOUT-COMENTARIO-5-PAGINAS-01`, `VERIFY-SEM-TESTES-NOVOS-01`. `TAILWIND-CONFIG-CITADO-01` segue no WP-10 só com o resíduo dos agentes. `nota`: `TEST-LANDING-VITE-TRANSITIVO-01`, `FAVICON-COPIA-SEM-REGRA-01`, `LITERAIS-SEM-TOKEN-HOME-01` (restam 53 literais), `PUBLIC-POLE-ORFAOS-01` (só depois do deploy único). `aceito`: `CSS-BUNDLE-NOME-FOOTER-01`, `PRIV-NOME-ACESSIVEL-ORDEM-01`, `SCANNER-PNG-PESO-REPO-01`. `LOTTO-BYTES-TOTAL-FOLGA-01` → WP-10.
