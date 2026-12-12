---
id: WP-43
titulo: A landing do TopoWalk vende o que o app 4.6.1 vende, e só depois de a versão estar em produção
area: landing
status: done
depende_de: []
adr: [ADR-007]
spec: ""
decisoes: [D50]
tamanho: M
risco: medio
visual: true
branch: feat/wp-43-landing-topowalk-4-6-1
---

# WP-43 — A landing do TopoWalk vende o que o app 4.6.1 vende, e só depois de a versão estar em produção

**Depende de:** — · **Achados roteados:** nenhum. Dois achados para o repositório do app estão no fim
deste arquivo; o pré-voo os registra em `achados-novos.md`.

**Base:** a branch sai de `develop` (o deploy único foi publicado em 2026-12-05, D13) e o PR mira
`develop`. A publicação é pelo `/release`. Posição na `SEQUENCIA`: 1º da trilha C (usuário, 2026-12-10). **D50 decidida (2026-12-10):** UTM grátis e Perímetro como novidade, FAQ "Camadas importadas" corrigida, versão em `apps.ts`, sem captura nova (**emenda de 2026-12-11:** o usuário autorizou o agente a tirar as capturas no emulador, ver `decisoes.md`); `/release` só com a versão-alvo a 100% na Play, confirmada pelo usuário.

**Pedido do usuário (2026-12-10):** "o topowalk está com uma nova versão em testes internos pronta
para sair; criar os WPs necessários para atualizar a landing do TopoWalk, a política de privacidade e
os termos".

**Objetivo:** a landing do TopoWalk (`/topowalk.html` e `/en/topowalk.html`) passa a ter como base a
versão que sair em produção (hoje a 4.6.1). Ela deixa de dizer o que o app não faz mais e mostra as
novidades que a D50 escolher. `apps.ts` passa a declarar essa versão e a data dela.

**Contexto** (medido em 2026-12-10, branch `chore/handoff-2026-12-05`):

- **O app.** `../topo-walk`, tag `v4.6.1`: o objeto da tag é `61d3dc8` e o commit é `287c83f`, o merge
  do PR #168, igual a `origin/master`. O bump é `81599df` (2026-12-09), com `versionName = "4.6.1"` e
  `versionCode = 35` em `app/build.gradle.kts:22`. A versão está no teste interno e ainda não está em
  produção. Tags anteriores (commit): `v4.4.0` `9bde1ff` (2026-10-29), `v4.5.0` `addf8b9`
  (2026-12-04) e `v4.6.0` `0c54f3c` (2026-12-08). Leia o app só por
  `git -C ../topo-walk show <ref>:<arquivo>`, sem checkout.
- **O site hoje.**
  - `src/i18n/topowalk.ts:3` declara como base "master do app (v4.4.0, `cfbff63`)". Os últimos
    commits da landing são `fa20ee7` e `66612f7` (WP-10, fatia 7).
  - `src/i18n/apps.ts:62` tem `tag: 'v4.5.0', atualizadoEm: '2026-12-04'`.
  - `src/i18n/idiomas.json:21` lista a landing em `["pt", "en"]`.
- **O que mudou entre `v4.4.0` e `v4.6.1`, por tag.** A origem é `docs/TopoWalkContent.md`, o
  `README.md` e `strings.xml` do app. O rótulo "a partir da próxima versão" do `TopoWalkContent.md` é
  ambíguo: a tag abaixo vem da existência do arquivo ou da string em cada tag.
  - **4.5.0** (`addf8b9`):
    - coordenadas dos pontos em lat/long ou UTM, grátis, em Resultados e no detalhe do Histórico, só na
      tela (laudo e exportações seguem em lat/long). `domain/Utm.kt` e `util/CoordinateFormat.kt` não
      existem em `v4.4.0` e existem em `v4.5.0`; strings `coordinates_title` e `coordinate_format_utm`;
      README em `v4.6.1`, linha "Coordenadas em lat/lon ou UTM";
    - Perímetro do polígono como métrica (`metric_perimeter` e `pdf_metric_perimeter` entram na 4.5.0);
    - Resultados redesenhados: área em destaque e linha de qualidade (`domain/SurveyQuality.kt` e o
      comentário T-065 em `strings.xml`);
    - Histórico com "Camadas importadas" no topo da lista. `help_a15` muda entre `v4.4.0` e `v4.5.0`.
  - **4.6.0** (`0c54f3c`): o paywall cita o recurso tocado (`pro_benefit_exclusion`,
    `pro_benefit_capture_high` e `pro_benefit_photo_pdf` entram entre `v4.5.0` e `v4.6.0`).
  - **4.6.1** (`287c83f`): laudo PDF com o rótulo do ponto inteiro e a precisão em cm, e GPX válido no
    XSD 1.1. Entre `v4.6.0` e `v4.6.1`, `strings.xml` (pt) só muda as aspas de `pdf_point_*_suffix`.
  - **Sem tag certa, a conferir no passo 1:** Locação redesenhada e sem posição confiável, acessibilidade
    em fonte grande e exportações mais fiéis (DXF em windows-1252 e enquadrado). Quase tudo é correção,
    não argumento de venda.
- **O que a landing diz e já não é verdade, ou deixa de ser com a 4.5.0 em diante:**
  1. FAQ "Posso carregar o KML do meu CAR…", `src/i18n/topowalk.ts:225` (pt) e `:421` (en): "No
     Histórico, abra o menu e toque em 'Camadas importadas'". É o `help_a15` da 4.4.0. Desde a 4.5.0 o
     app diz "toque em 'Camadas importadas', no topo da lista" (`strings.xml:510@v4.5.0`,
     `:513@v4.6.1`).
  2. As capturas `src/assets/img/topowalk/exclusao.png` e `pontos-fotos.png` mostram a tela de
     Resultados antiga (`alt` em `topowalk.ts:75` e `:92`). O redesenho da 4.5.0 as torna antigas. Trocar
     a captura dependia do usuário (D26); pela emenda da D50 (2026-12-11), o agente as refez no emulador (ver Execução).
  3. `todas`, `topowalk.ts:120` e `:316`: "Perfil 2D". No README da `v4.6.1` a aba é "Perfil". É nome
     de aba, não é falso; a D50 decide se muda.
  - FAQ do backup, `topowalk.ts:220` e `:416`: "toque no menu do canto superior". O literal é o
    `help_a8`, que não muda até a `v4.6.1` (`strings.xml:356`). Já o `TopoWalkContent.md@v4.6.1` diz
    que um ícone de backup substitui o ⋮. A landing segue a string do app, e a divergência é achado do
    app (fim deste arquivo).
- **Ficha da Play sem mudança.** `../topo-walk/docs/store_listing_texts.md` tem o último commit em
  `b2ea76b` (2026-09-05), e `git diff --stat v4.5.0 v4.6.1` nele é vazio. O `meta` e o `hero` não têm
  origem nova.
- **Texto legal fora do escopo, com evidência.** Não há WP legal:
  - `python3 tools/sync_legal.py --todos --check` (2026-12-10): "✅ topowalk-privacy: nada a fazer
    (topo-walk@c584d19; en espelhado)" e o mesmo para `topowalk-terms`;
  - `git diff --stat v4.5.0 v4.6.1 -- PRIVACY_POLICY.md PRIVACY_POLICY.en.md TERMS_OF_USE.md
    TERMS_OF_USE.en.md app/src/main/AndroidManifest.xml` é vazio, então não há permissão nova;
  - a última mudança dos quatro textos é `c584d19` (PR #88, 2026-11-25, "identificação do fornecedor"),
    que já está no site.
  Se o app mudar a política ou os termos antes de publicar, o caminho é `/legal topowalk` (ADR-004,
  ADR-010), não este WP.
- **Relação com o WP-18** (landing em 7 línguas, `todo`): este WP vem antes, e o WP-18 herda a copy
  nova. Fazer na ordem inversa traduziria duas vezes a copy que muda aqui. Este WP não acrescenta
  língua: continua com pt e en, os dois espelhos completos (ADR-007).

**Ler antes:** a D50 decidida e a D25 (regra de origem da copy) em `decisoes.md`; o ADR-007 §1–2;
`src/i18n/topowalk.ts:1-40` (origens) e as linhas citadas acima; e, de `../topo-walk`, o
`git diff v4.4.0 v4.6.1 -- docs/TopoWalkContent.md README.md app/src/main/res/values-pt-rBR/strings.xml app/src/main/res/values/strings.xml`.

**Arquivos-alvo:**
- `src/i18n/topowalk.ts`;
- `src/i18n/apps.ts`: só `tag` e `atualizadoEm` do TopoWalk;
- se a D50 trouxer capturas novas, os arquivos de `src/assets/img/topowalk/` que ela nomear, fornecidos
  pelo usuário (D26); pela emenda da D50 (2026-12-11), tiradas pelo agente no emulador.

Nada em `src/content/legal/`, `public/`, `tools/contrato.sha256`, componentes ou layouts. Se a
novidade escolhida pedir um bloco que `landing.ts` não tem, pare e reporte: é desenho, `site-ux`.

**Passos:**
1. Pré-voo.
   - A D50 está decidida.
   - Achar a versão que está (ou vai estar, pela D50) em produção na Play, confirmada pelo usuário, e
     a tag dela em `../topo-walk`. Se não for `v4.6.1`, refazer o mapa "por tag" do contexto contra
     essa tag e parar se mudar o escopo.
   - Conferir a tag das três funcionalidades "sem tag certa".
   - Rodar de novo `python3 tools/sync_legal.py --todos --check`. Se o TopoWalk não der "nada a
     fazer", parar: é `/legal topowalk` antes.
2. Corrigir o que é falso, item 1 do contexto: `help_a15` literal da tag-alvo, em pt e en.
3. Acrescentar as novidades que a D50 escolher, no formato existente de `landing.ts` (`todas`,
   `funcionalidades` ou `prova`). Cada frase tem origem `arquivo:linha@<commit da tag>` no cabeçalho de
   `topowalk.ts` (D25). O en é a string en do app quando ela existe, senão tradução fiel (ADR-007). A
   base do cabeçalho (`:3`) passa à tag-alvo.
4. `apps.ts`: `tag` e `atualizadoEm` do TopoWalk passam à tag-alvo e à data dela. Isso entra no mesmo
   commit da copy.
5. Se a D50 incluir capturas: o usuário fornece (emenda de 2026-12-11: o agente tira no emulador), e os `alt` são reescritos sem números, em pt e en.
6. `/verify`, depois o roteiro do navegador.

**Critérios de aceite:**
- **Pré-condição de publicação:** o PR pode entrar em `develop`, mas o `/release` que leva este WP a
  `master` só sai com a versão-alvo em produção na Play, como a D50 definir (100% ou rollout). Quem
  confirma é o usuário, e a confirmação fica registrada no WP.
- `npm run build && python3 tools/check_site.py` verde.
- `grep -n "abra o menu e toque em \"Camadas importadas\"\|open the menu and tap \"Imported layers\"" src/i18n/topowalk.ts dist/topowalk.html dist/en/topowalk.html`
  não acha nada.
- `grep -n "v4.4.0" src/i18n/topowalk.ts` não acha nada, e o cabeçalho cita a tag-alvo e o commit dela.
- `grep -n "tag: 'v4" src/i18n/apps.ts` mostra a tag-alvo para o TopoWalk.
- Cada frase nova ou trocada tem origem `arquivo:linha@<commit>` no cabeçalho, e o en de cada uma
  existe: `python3 -B -m unittest tools/test_regras_i18n.py tools/test_regras_apps.py` e
  `npm run test:landing` verdes.
- `cd dist && sha256sum --quiet -c ../tools/contrato.sha256` verde, `npx html-validate 'dist/**/*.html'`
  verde e `git diff --stat` só com os arquivos-alvo.
- `python3 tools/lighthouse.py` dentro do orçamento, se houver captura nova.

**Só no navegador:** `python3 -m http.server 8080 -d dist`, em `/topowalk.html` e `/en/topowalk.html`:
- a 360, 768 e 1280 px, as novidades da D50 no lugar escolhido, sem estourar cartão nem tabela;
- a FAQ "Camadas importadas" com o texto novo;
- se houver captura nova, a imagem é da tela nova, legível e sem distorção nos dois temas;
- Home `/` e `/en/`: o card do TopoWalk com "Atualizado:" na data da tag-alvo;
- em en, nenhum trecho em pt.
O usuário reporta. Sem o relato, o WP não fecha.

**Risco:** médio. Não toca texto legal, URL contratual nem deploy, mas é copy de produto num site em
produção.
- Anunciar na landing o que ainda não está na Play: quem instala pela ficha não encontra o recurso. A
  pré-condição de publicação e a D50 cobrem isso.
- Promover correção a argumento de venda (GPX no XSD, DXF em windows-1252), sem pedido do usuário.
- Capturas novas pesam no orçamento do Lighthouse.
- O WP-18 traduz a copy que estiver no site quando ele rodar. Se ele rodar antes, a tradução é feita
  duas vezes.

**Achados para o repositório do app** (o pré-voo registra em `achados-novos.md`, destino
`../topo-walk`):
- `TOPO-APP-STRINGS-BACKUP-ICONE-01`: `help_a8` (`strings.xml:356@v4.6.1`, pt e en) diz "menu do
  canto superior", e `TopoWalkContent.md@v4.6.1` diz que o ícone de backup e restauração substitui o
  ⋮. Um dos dois está errado na 4.6.1. A landing copia o `help_a8`.
- `TOPO-CONTENT-PROXIMA-VERSAO-01`: `TopoWalkContent.md@v4.6.1` ainda marca como "a partir da próxima
  versão" funcionalidades que já estão em `v4.5.0` (UTM, Perímetro, Resultados). Como origem de copy,
  isso é ambíguo.

## Execução (2026-12-10)

**Pré-voo.** O usuário confirmou a versão-alvo `v4.6.1` (`287c83f`, 2026-12-09) e a base da branch.
`sync_legal.py --todos --check`: "nada a fazer" para `topowalk-privacy` e `topowalk-terms`. Tag das
funcionalidades "sem tag certa": Locação redesenhada, Locação sem posição confiável e exportações mais
fiéis = 4.5.0 (`TopoWalkContent.md@v4.5.0` :188-192); telas inteiras em fonte grande = 4.6.0 (commit
`31125bb`). Nenhuma entra (D50 a1). Os dois achados do app estão em `achados-novos.md` (`nota`).

**Arquiteto.** Aprovado com restrições R1–R9: itens em `todas`, grupo "Visualização e exportação",
porque `funcionalidades` e `prova` já estão no máximo de 4. "Perfil 2D" fica, com origem
`README.md:27@cfbff63`; "(Pro)" fica no `help_a15`. UX DESENHAR não rodou: não há bloco novo.

**Implementação `4246709`.** `topowalk.ts`: cabeçalho em `287c83f`, itens "Coordenadas dos pontos" e
"Perímetro do Polígono" em pt e en, FAQ `help_a15` de `287c83f`. `apps.ts`: `v4.6.1`, `2026-12-09`.

**/verify.** `gen_estado` e `check_plano` ok; `test:css` ok; `test:landing` 65/65; build 27 páginas;
`check_site` "site consistente" (28 páginas, 812 links); unittest 52 OK; contrato ok; `test:convite` ok;
html-validate ok. **lychee não instalado localmente: não verificado aqui** (o CI cobre). Lighthouse em
`/topowalk.html`: 100/100/100/100, 182 KB contra orçamento de 228978 B; as 9 páginas dentro do orçamento.

**Auditoria** (qa, seo-perf, ux): sem alto nem médio. Baixos em aberto, **decisão de copy do usuário**
(não aplicados):
- (a) "Perímetro do Polígono"/"Polygon Perimeter" em Title Case vem de `pdf_metric_perimeter`; a
  alternativa é `metric_perimeter` ("Perímetro"/"Perimeter", `:95@287c83f`);
- (b) a descrição do UTM não traz as ressalvas do `README.md:16`: "um fuso por levantamento (o de P1)" e
  "sem conversão de referencial";
- (c) a descrição do UTM é longa (~30 palavras), "E e N" lê mal e o en "your choice and free" soa torto;
- (d) grupos de 3/5/2 itens desequilibram as colunas a 1280 px; rebalancear é decisão de design.

Info do seo-perf, sem ação: tag e data de `apps.ts` não chegam ao JSON-LD (não há `softwareVersion`).

**Capturas (emenda da D50, 2026-12-11).** Usuário: "sim, pode tirar as imagens do emulador". Emulador
`topowalk-api34`, APK debug 4.6.1 de `../topo-walk` (código de app igual a `287c83f`; a licença Pro é
falsa, do build debug), levantamento "Gleba 3" no Ibirapuera (mesmas coordenadas da captura da fatia 7),
laudo com identidade fictícia (GHF Software, "Eng. Agrimensor", "CREA-SP 0000000"), barômetro calibrado.
- `89b9d6c`: `hero`, `exclusao`, `pontos-fotos` e `laudo-pdf` novos; `camadas` mantida (a tela não mudou
  até a 4.6.1; o fundo lilás é da bottom sheet do app). Auditoria qa/ux: hero sem área (alta, ux) e
  fotos sem ponto de interesse (média, qa e ux).
- Usuário escolheu: hero = topo dos Resultados; recapturar as fotos com o mapa. `343925e`: `hero` = topo
  dos Resultados (área bruta/líquida/descontado, perímetro, desnível, declividade); `exclusao` = mapa
  com exclusão vazada, ponto de interesse e cartão UTM recolhido; `pontos-fotos` = fotos e faixa do mapa
  com o ponto de interesse. `alt` pt/en reescritos sem números (D26).
- Verificação após `343925e`: `test:landing` 0 falhas, build ok, `check_site` "site consistente",
  unittest ok, contrato ok, html-validate ok, Lighthouse `/topowalk.html` 100/100/100/100, LCP 1,58 s,
  180 KB, orçamento cumprido.
- Aceitos, para o usuário olhar (ux, baixo/médio): barra de ações fixa (Laudo PDF/GEO/DXF/CSV) no pé das
  capturas novas (a D26 proíbe recorte); laudo com 2/3 da página em branco e logo pequeno; "CREA-SP
  0000000" é placeholder visível; `camadas.png` com o tema da bottom sheet (lilás), diferente das outras.
- **Pergunta ao usuário:** as fotos anexadas `trilha.jpg` e `arvore.jpg` já estavam na galeria do AVD
  desde 2026-11-24. Origem e licença não estão registradas; confirmar que podem ir ao site.
  **Resposta do usuário (2026-12-11):** "são livres". Podem ir ao site.
- O emulador segue ligado, com `wm size 1080x1920` e modo demo da barra de status.

**Pendente do usuário (navegador).** `python3 -m http.server 8080 -d dist`:
- `/topowalk.html` e `/en/topowalk.html` a 360, 768 e 1280 px, com "Ver todas as funcionalidades"
  aberto: itens novos sem estourar, UTM não lido como formato de exportação, equilíbrio das colunas;
- FAQ "Camadas importadas" com "no topo da lista" / "at the top of the list";
- `/` e `/en/`: card do TopoWalk com "9 de dez. de 2026" / "Dec 9, 2026"; en sem trecho em pt.
- As 4 capturas novas (`hero`, `exclusao`, `pontos-fotos`, `laudo-pdf`) a 360, 768 e 1280 px, em pt e en,
  sem distorção; no hero, o botão "Laudo PDF" dentro do aparelho compete com o CTA da Play?; o laudo é
  legível; `camadas` ao lado das outras é coerente?

**Pré-condição de publicação.** Aguarda o usuário confirmar a 4.6.1 a 100% na produção da Play. A
confirmação fica registrada aqui antes do `/release`.

**Pré-condição confirmada (2026-12-12).** O usuário confirmou a 4.6.1 a 100% na produção da Play.

**Relato do navegador (2026-12-12).** O usuário relatou "navegador ok" para o checklist "Só no
navegador" (360/768/1280, FAQ "Camadas importadas", capturas nos dois temas, card da Home com
"Atualizado:", en sem trecho em pt), em `dist/` de `ba03674`. Os 4 baixos de copy, o "Perfil 2D" (R4)
e os aceitos visuais do ux seguem como estão; o usuário não pediu mudança.

**Publicado em 2026-12-12** (PR #99 → `master`, merge `63178db` do usuário; run `Deploy`
48934890196 verde). Conferido no ar: `/`, `/en/`, `/topowalk.html`, `/en/topowalk.html`, legais e
`assetlinks.json` com 200; "Perímetro do Polígono" em `/topowalk.html`; card da Home com
"9 de dez. de 2026"; `node tools/test_convite.mjs --producao` "tudo igual a dist/".

**Status: `done`.**
