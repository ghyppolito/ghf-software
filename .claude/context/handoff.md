# Handoff

> Reescrito do zero a cada sessão por `/handoff` (`site-docs`). Não acumule histórico aqui —
> histórico é o git, `ESTADO.md` e os ADRs.

**Sessão de 2026-11-29.** Branch `chore/handoff-2026-11-29`, saída de `feat/wp-08-layout-unico` em `6af1a45`. As escriturações da sessão já foram mescladas; aqui só este handoff está por commitar. O PR #37 (integração → `develop`) segue aberto e **não se mescla antes do deploy único** (D13).

## 1. Onde parei

Fechei WP-32 (#62), WP-33 (#63, #64) e WP-34 (#65, #66) e mesclei o WP-20 (#67, `6af1a45`). Em 2026-11-30 o usuário aprovou o alt do EclipseGo e deixou o mapa do TopoWalk como está; D37 decidida (#68); CI do `2e42c98` verde (run 46438103563). Também em 2026-11-30 o usuário aprovou as 5 imagens a 360 px ("ok aprovado"): **WP-20 `done`**. Em 2026-11-30, WP-35 (logo da GHF) `done`: PR #70 mesclado em `83efc7d` (`9687a0a`, `bfa91f0`, `1bf7bc7`), arte e navegador aprovados pelo usuário; CI do #37 nesse commit verde nos três jobs (run 46477072474). WP-36 (`dist/_astro` sem consumidor) `doing`: implementado em `31c539f` e `01d1cd0`, auditorias feitas, PR para a integração aberto pelo agente (merge do usuário); falta lychee e Lighthouse no CI do #37 depois do merge. Nada visual.

## 2. Quebrado ou pela metade agora

- **WP-36** `doing`: espera o PR e o CI do #37. Dois achados `nota` em `achados-novos.md` (symlink quebrado, basename, `.css` não UTF-8 em `_astro/`).
- **WP-35** `done`. Achados novos: dois no WP-36 (resolvidos), cinco `nota`. O SVG do handoff (D37 a2) é `nota`, sem dono.
- **Arte da prévia do convite (WP-29, D32 (3)) sem dono:** perguntado, sem resposta.
- **WP-10 `blocked`:** fatia 9 sem duas capturas.
  - scanner: existe no adkit (`../ghf-adkit/apps/lottoexpert/screens/phone/06-scan.png`, 2.07.02, tema claro, 1080×2400); falta decidir o enquadramento.
  - prestação de contas: emulador `lotto-api34` (porta 5580), bolão #3093 lacrado, que sorteia em 01/12. **Não se verificou que a prestação de contas aparece.** O #3092 está sorteado sem lacre (`LOTTO-BOLAO-SORTEADO-SEM-LACRE-01`). O usuário disse que dá para usar o emulador.
  - Falta também a 10b. O `apps.ts` do LottoExpert já está em `v2.07.00` (WP-33); o WP-10 ainda cita a 2.06.00 e precisa de releitura no pré-voo. Ajuste futuro, sem WP: `POLE-TRACADO-INTERLAGOS-01`.
- **Ambiente:** servidores e emulador 5580 desligados. `emulator-5582` (`pole-api36`) é de outra sessão: não mexer. No `lotto-api34` ficaram Premium de debug ligado e `sysui_demo_allowed` 1. `lychee` não está instalado localmente (o CI cobre). Lighthouse do WP-20 não foi repetido no `271c551` localmente; o CI do #37 o cobriu em `6af1a45`.
- **Cuidados:** o merge local é barrado pela permissão (agente abre o PR, usuário mescla). PR direto para a integração, sem branches empilhadas (causou o #58). Não rode `npm ci` em worktree com `node_modules` em symlink. Em laço com `pgrep`, use `^python3 tools/lighthouse.py`.

## 3. O que só o navegador prova (pendente)

`python3 -m http.server 8080 -d dist`. Reportado pelo usuário e **fechado**: WP-33 ("naveguei o site todo, tudo ok") e WP-34 ("validei a tela do lotto expert e esta ok").

- **WP-35 (só depois do deploy único):** teste de resultados avançados do Google em `Organization` e `MobileApplication` (não verificado). Sem `-v2`: prévia do WhatsApp não se aplica.
- **WP-20:** o usuário viu os rascunhos numa página local, **não as páginas** (as imagens publicadas foram aprovadas a 360 px em 2026-11-30). Prévias no WhatsApp/X/LinkedIn (home, uma landing pt, uma en, uma legal; convite inalterado) só depois do deploy único.
- **WP-30:** foco por Tab nas 4 cores de acento; Ctrl+P de uma legal; hover do sumário das legais; `prefers-reduced-motion`; Safari e Firefox sem `animation-timeline`.
- **Páginas novas (WP-26 a 28):** `/topowalk-terms.html`, `/eclipsego-terms.html`, `/poleposition-terms.html` (pt e `/en/`); `/topowalk-privacy.html` (16 seções); `/en/poleposition-privacy.html` seção 2; landings `/topowalk.html` e `/poleposition.html` a 360, 768 e 1280.
- **Fatia 9 (LottoExpert):** sem aprovação própria (a navegação do WP-33 e a tela do WP-34 não a substituem); a 360/768/1280: recorte do hero, CTA da Play acima da dobra a 1280×720, tabela a 360 rolando com foco, selo 18, FAQ, contraste do violeta.
- **Fatias 3, 4, 5, 6 e 10a do WP-10:** checklists nos blocos "Estado" de `wps/WP-10-*.md` (legais, 404, FAQ do EclipseGo, Home a 1024, Rich Results Test em `/` e `/eclipsego.html`). Safari pelo iPhone (`-b 0.0.0.0`).
- **Herdados:** seletor com 3+ línguas (WP-16); Search Console e cards no deploy único (WP-11, WP-21); 404 em `/x/y` só no Pages; WP-23 depois do deploy.

## 4. Próxima ação

**Do agente:** com o enquadramento do scanner decidido, usar a captura do adkit; capturar a prestação de contas no `emulator-5580`; fechar a fatia 9 (também `CAPTURAS-BARRA-GESTOS-01`); depois a 10b. WP-36: abrir o PR, esperar o CI do #37 (lychee, Lighthouse) e fechar.

**Do usuário, em ordem de impacto no prazo:**
1. dizer quem faz a arte da prévia do convite (WP-29);
2. confirmar que a versão do LottoExpert que libera o deploy único está na produção da Play (a D13 fala da 2.06.00; o app está na 2.07.02, e isso não foi verificado na Play) e decidir o enquadramento do scanner;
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

Triagem de `achados-novos.md`: nenhum achado em `triagem`; os dois novos do WP-36 são `nota` (symlink quebrado e basename na §22; `.css` não UTF-8 em `_astro/`); os sete do WP-35 têm destino (dois WP-36, já `resolvido`, cinco `nota`). O `WP-20` registra o merge, o CI e o fechamento.
