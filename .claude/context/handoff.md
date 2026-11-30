# Handoff

> Reescrito do zero a cada sessão por `/handoff` (`site-docs`). Não acumule histórico aqui —
> histórico é o git, `ESTADO.md` e os ADRs.

**Sessão de 2026-11-29, com a fatia 9 parcial de 2026-11-30.** Branch atual `feat/wp-10-fatia-9-scanner` (commits locais `83236c7` e `35cc95e`, sem push nem PR); o handoff base é de `chore/handoff-2026-11-29`. O PR #37 (integração → `develop`) segue aberto e **não se mescla antes do deploy único** (D13).

## 1. Onde parei

WP-20, WP-32 a WP-36 `done` e na integração, nada publicado (D13). WP-36: PR #72 em `80ce65d`, CI do #37 verde nos três jobs (run 46481732497). WP-35 (#70, `83efc7d`) e o WP-20 (imagens aprovadas a 360 px) fecharam em 2026-11-30; D37 decidida (#68).
O usuário aprovou o alt do EclipseGo e deixou o mapa do TopoWalk como está. O WP-20 mesclado (#67) está em `6af1a45`.
Primeiro da sequência: WP-10 (`doing`; scanner da fatia 9 entregue em 2026-11-30, falta a prestação de contas; ver seção 2).

## 2. Quebrado ou pela metade agora

- **WP-36** `done`. Os dois achados novos são `nota`.
- **WP-35** `done`. Achados novos: dois no WP-36 (resolvidos), cinco `nota`. O SVG do handoff (D37 a2) é `nota`, sem dono.
- **Arte da prévia do convite (WP-29, D32 (3)) sem dono:** perguntado, sem resposta.
- **WP-10 `doing`, fatia 9 parcial (não fecha):** scanner entregue em `83236c7`/`35cc95e` (recorte A do adkit `06-scan.png`, 1080×2214, exceção à D26 anotada; `bytes_imagem` 194534 autorizado; navegador "Está ok" na seção Funcionalidades a 360/768/1280). Verde no estado final: gen_estado, check_plano, build, `check_site` (28 páginas, 810 links), contrato, html-validate, unittest; `test:css` e Lighthouse em `83236c7`. **`lychee` e o CI não rodaram.**
  - falta a prestação de contas: emulador `lotto-api34` (porta 5580), bolão #3093 lacrado, sorteio em 01/12. **Ninguém verificou que a tela aparece;** fica em cartão até lá. O #3092 está sorteado sem lacre (`LOTTO-BOLAO-SORTEADO-SEM-LACRE-01`).
  - falta `CAPTURAS-BARRA-GESTOS-01`; o `apps.ts` já está em `v2.07.00` (WP-33). Depois, a 10b. Ajuste futuro, sem WP: `POLE-TRACADO-INTERLAGOS-01`.
  - achados novos: `LOTTO-BYTES-TOTAL-FOLGA-01` (a quarta captura deve estourar o `bytes_total`; WP-10) e `SCANNER-PNG-PESO-REPO-01` (aceito).
- **Ambiente:** servidores e emulador 5580 desligados. `emulator-5582` (`pole-api36`) é de outra sessão: não mexer. No `lotto-api34` ficaram Premium de debug ligado e `sysui_demo_allowed` 1. `lychee` não está instalado localmente (o CI cobre). Lighthouse do WP-20 não foi repetido no `271c551` localmente; o CI do #37 o cobriu em `6af1a45`.
- **Cuidados:** o merge local é barrado pela permissão (agente abre o PR, usuário mescla). PR direto para a integração, sem branches empilhadas (causou o #58). Não rode `npm ci` em worktree com `node_modules` em symlink. Em laço com `pgrep`, use `^python3 tools/lighthouse.py`.

## 3. O que só o navegador prova (pendente)

`python3 -m http.server 8080 -d dist`. Reportado pelo usuário e **fechado**: WP-33 ("naveguei o site todo, tudo ok") e WP-34 ("validei a tela do lotto expert e esta ok").

- **WP-35 (só depois do deploy único):** teste de resultados avançados do Google em `Organization` e `MobileApplication` (não verificado). Sem `-v2`: prévia do WhatsApp não se aplica.
- **WP-20:** o usuário viu os rascunhos numa página local, **não as páginas** (as imagens publicadas foram aprovadas a 360 px em 2026-11-30). Prévias no WhatsApp/X/LinkedIn (home, uma landing pt, uma en, uma legal; convite inalterado) só depois do deploy único.
- **WP-30:** foco por Tab nas 4 cores de acento; Ctrl+P de uma legal; hover do sumário das legais; `prefers-reduced-motion`; Safari e Firefox sem `animation-timeline`.
- **Páginas novas (WP-26 a 28):** `/topowalk-terms.html`, `/eclipsego-terms.html`, `/poleposition-terms.html` (pt e `/en/`); `/topowalk-privacy.html` (16 seções); `/en/poleposition-privacy.html` seção 2; landings `/topowalk.html` e `/poleposition.html` a 360, 768 e 1280.
- **Fatia 9 (LottoExpert):** a seção Funcionalidades com o scanner está aprovada ("Está ok", 2026-11-30, `/lottoexpert.html` e `/en/` a 360/768/1280). Não aprovado ainda, a 360/768/1280: recorte do hero, CTA da Play acima da dobra a 1280×720, tabela a 360 rolando com foco, selo 18, FAQ, contraste do violeta.
- **Fatias 3, 4, 5, 6 e 10a do WP-10:** checklists nos blocos "Estado" de `wps/WP-10-*.md` (legais, 404, FAQ do EclipseGo, Home a 1024, Rich Results Test em `/` e `/eclipsego.html`). Safari pelo iPhone (`-b 0.0.0.0`).
- **Herdados:** seletor com 3+ línguas (WP-16); Search Console e cards no deploy único (WP-11, WP-21); 404 em `/x/y` só no Pages; WP-23 depois do deploy.

## 4. Próxima ação

**Do agente:** depois do sorteio de 01/12, capturar a prestação de contas no `lotto-api34` (#3093) e verificar que a tela aparece; `CAPTURAS-BARRA-GESTOS-01`; fechar a fatia 9; depois a 10b. Decidir com o usuário a folga do `bytes_total`. A sequência começa no WP-10, `doing`.

**Do usuário, em ordem de impacto no prazo:**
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

Triagem de `achados-novos.md`: nenhum em `triagem`; `LOTTO-BYTES-TOTAL-FOLGA-01` → WP-10 e `SCANNER-PNG-PESO-REPO-01` → `aceito` (usuário, 2026-11-30); `camera` entrou em `HOME-ICONES-ORFAOS-01` e `LANDING-ESPELHO-SEM-TESTE-01` foi ampliado (chave de `imagens` sem consumidor, `icone` com `imagem`); os dois novos do WP-36 são `nota` (symlink quebrado e basename na §22; `.css` não UTF-8 em `_astro/`); os sete do WP-35 têm destino (dois WP-36, já `resolvido`, cinco `nota`). O `WP-20` registra o merge, o CI e o fechamento.
