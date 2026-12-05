---
id: WP-41
titulo: A prévia do convite atual mostra a tela nova do LottoExpert, só com a troca dos bytes do mockup
area: infra
status: done
depende_de: []
adr: [ADR-001, ADR-002, ADR-006]
spec: ""
decisoes: [D13, D25, D26, D35, D42, D43, D47]
tamanho: M
risco: alto
visual: true
branch: feat/wp-41-imagem-da-previa-atual
---

# WP-41 — A prévia do convite atual mostra a tela nova do LottoExpert

**Decidido (D43, usuário, 2026-12-01):** o agente compõe a arte e o usuário a aprova; captura da 2.08.00, mesmo com o rollout incompleto; tela do bolão, em
tema claro, bolão de exemplo com nomes fictícios. O WP vem depois do WP-39, antes do WP-38, e **não trava** o deploy único.

**Depende de:** WP-39 `done`, ou seja, com o **roteiro A** dele relatado: o passo 5 de lá (`--producao` contra o site atual)
compara o ar com `dist/` e falharia no mockup se esta troca entrasse antes. A branch sai de
`feat/wp-08-layout-unico` (integração, D13), com PR próprio para ela, sem outro WP. Roda **antes** do deploy único e sobe nele
(D42), se a arte estiver pronta; senão o deploy único sobe com o mockup de hoje e este WP passa a sair de `develop`, depois dele, em `/release`
próprio (nota da D42). **Nunca por hotfix em `master`:** lá a landing e a home antigas também exibem este arquivo
(`origin/master:lottoexpert.html:17,25,165`; `index.html`), e mudariam junto.

**Achados roteados:** `OG-MOCKUP-JPEG-PESADO-01` (reroteado do WP-29 em 2026-12-01): a parte que
resta dele é este arquivo, e desde a D41 (b1) o WP-29 não o toca mais. Este WP resolve o peso se o arquivo couber no limite e o tipo
servido se sair PNG real. `LOTTO-CONVITE-CAPTURA-TEMA-CLARO-01`
(destino `WP-29`) fica lá: é a imagem da `convite.html`.

**Objetivo:** `/assets/lottoexpert_app_mockup.png`, o `og:image` de `lottoexpert-invite.html`, mostra a tela nova do app, com o
mesmo caminho, 1024×1024, e o HTML do convite sem mudar um byte.

**Contexto** (conferido em 2026-12-01, integração `72cf7e7`, `origin/master` `15fca2f`):

- Pedido e decisão do usuário (D42): "Isso, seria só a imagem mesmo sem mexer no HTML por enquanto". Motivo: a imagem mostra a tela
  antiga do app. Mudar o `<head>` não está decidido.
- `public/assets/lottoexpert_app_mockup.png`: JPEG 1024×1024, 542,4 KB, sha256 `b3583319…c550`, igual ao de `origin/master`.
  `lottoexpert-invite.html:13-15` aponta para ele com width e height 1024. Em `src/` e `public/`, é o único uso. Nos quatro apps e no
  `ghf-adkit` (`git grep` nos checkouts locais), nenhum uso.
- O Pages serve o arquivo como `content-type: image/png` e `cache-control: max-age=600` (medido com `curl -sI`), embora seja JPEG.
- **Nenhuma regra confere este arquivo além do hash:** `check_site.py` isenta o convite (`CONGELADAS`, `:1095`, `:1251`) e o §2 só vê
  que o arquivo existe. Por isso dimensão e peso são critérios daqui, por comando.
- `contrato.sha256` (14 linhas depois do WP-39): mudar a linha do mockup é decisão do usuário (D42) e `pr.yml:87-88` pede teste com link real.
- **Nenhum outro WP cobre:** o WP-29 mira só `convite.html` (D41 (b1)), com arquivo novo 1200×630; WP-23, WP-24, WP-39 e WP-40 não mudam o mockup.

**Veredito de arquitetura (site-arquiteto, 2026-12-01): aprovado, sem ADR novo.** ADR-001 (caminho e HTML do convite intocados),
ADR-002 §3 (`public/` byte a byte) e ADR-006 §2 (URL fixa em `public/`) cobrem. **Formato, por medição:** PNG real se couber em
307200 bytes sem perda visível (o tipo servido passa a bater com o arquivo); senão, JPEG, com o descasamento `image/png` registrado no
relato, como é hoje. **D26:** admite a composição pelo agente, porque a captura fica intocada e inteira (só reduzida), a moldura é em CSS
(D33 (b)) e o agente compor já foi aceito no WP-20 (complemento da D16). Não há tela inventada, recorte, retoque nem ampliação. A composição reusa
`tools/og/` (modelo, tokens e Inter), não um segundo gerador. A extensão não muda em nenhum caso. O limite de 307200 bytes é **recomendação do agente**, não fala do usuário.

**Ler antes:** D13, D25, D26, D33 (b), D35, D42, D43; o `<head>` do convite (`:1-20`); ADR-006 §2.

**Arquivos-alvo:**

- `public/assets/lottoexpert_app_mockup.png` (só os bytes)
- `tools/contrato.sha256` (uma linha, a do mockup)
- `tools/og/gerar.mjs` e `tools/og/modelo.html` (arte `convite`, 1024×1024, saída fora de `public/`, sem mudar as 5 existentes)
- `tools/og/capturas/convite-bolao-2-08-00.png` (novo; a captura, fora de `public/` e de `src/`)
- `CLAUDE.md` e `docs/ARQUITETURA.md` (só a linha que descreve `tools/og/gerar.mjs`, se a chamada mudar)

**Fora:** `lottoexpert-invite.html` e qualquer `<head>`; `assetlinks.json`; `CNAME`; `src/`; `check_site.py`; as outras 13 linhas de
`contrato.sha256`; a imagem de `convite.html` (WP-29).

**Passos:**

1. Pré-voo: WP-39 `done`; tag `v2.08.00` em `../lotto-expert`. Verificar a versão na Play e **só relatar** (a D43 (b) não espera o rollout; pela nota da D43, de 2026-12-01, sobe com o deploy único mesmo com a 2.08.00 só em teste interno).
   Anotar o sha256 dos arquivos do contrato na base.
2. Captura: `../lotto-expert/scripts/emulador.sh subir`, build da tag `v2.08.00` (Configurações → Sobre mostra 2.08.00), tela de um bolão, tema
   claro (D35), bolão de exemplo com participantes fictícios; `adb -s emulator-5580 exec-out screencap -p`. Sem dado pessoal (D26). Não alterar
   os bolões que o WP-34 reservou. Conteúdo intocado.
3. Arte 1024×1024 pelo `tools/og/`: captura inteira, moldura em CSS. Texto na arte: só nome próprio ("LottoExpert"), como no WP-20; qualquer outra
   frase precisa de origem (D25). Sem "aumenta suas chances", "maximize" ou "garantia de prêmio" (o `check_site.py` não lê imagem).
4. **O usuário aprova o arquivo final, a 360 px de largura, antes de ele entrar em `public/`.** Reprovou: volta ao
   passo 3. Sem a aprovação registrada no WP, nada é copiado nem mesclado.
5. Converter sem mudar o conteúdo; escolher PNG ou JPEG pelo veredito; copiar para o caminho; trocar a linha do contrato.
6. `/verify`; auditoria `site-qa` + `site-seo-perf`.

**Critérios de aceite:**

- `file public/assets/lottoexpert_app_mockup.png` mostra `1024 x 1024` (ou `1024x1024`), PNG ou JPEG declarado no relato;
  `stat -c %s` ≤ 307200.
- **Zero byte de diferença no resto:** para o convite, `.well-known/assetlinks.json` e `CNAME`,
  `git show origin/master:<caminho> | cmp - dist/<caminho>` sai 0 (base medida: os três iguais em 2026-12-01).
- `git diff <base> -- tools/contrato.sha256`: uma linha trocada, a do mockup; `(cd dist && sha256sum --quiet -c ../tools/contrato.sha256)` sai
  0; trocar 1 byte do mockup numa cópia de `dist/` reprova.
- `git diff --stat <base>` (fora de `.claude/context/`) só tem os arquivos-alvo; a lista de caminhos de `dist/` é igual antes e depois.
- As 5 artes do WP-20 não mudam: `node tools/og/gerar.mjs` na base e na branch, na mesma máquina, dão os mesmos bytes (`cmp`).
- A captura commitada tem a dimensão nativa do emulador, e a arte a exibe menor ou igual a ela (o gerador falha se ampliar).
- A aprovação do usuário está transcrita no WP, com o sha256 do arquivo aprovado, igual ao de `public/`.
- `npm run build`, `python3 tools/check_site.py --raiz dist`, `npm run test:convite`, `html-validate` e `lychee --offline` verdes; CI do PR verde.

**Só no navegador** (o usuário faz e reporta). **O WP fecha com o relato do A**; o B é pós-deploy, vai ao `handoff.md` e não segura o `done`
(senão travaria o deploy único que ele espera, como no WP-39).

*A. Antes do merge:* (1) a arte aprovada, a 360 px: tela certa, tema claro, sem dado pessoal, legível; (2) `dist/` local
(`python3 -m http.server 8080 -d dist`): `/assets/lottoexpert_app_mockup.png` abre no Chrome e no Firefox, e um convite de teste abre o card
como hoje (PC 1280, Android 360).

*B. Logo depois do `/release` (D13 (4)):* (3) um link **nunca enviado** (convite novo, gerado pela versão da Play) pelo WhatsApp: prévia com a
imagem nova e o título de sempre, quadrada; (4) tocar abre o app e importa; sem o app, abre o card; (5) link já enviado: a mensagem mantém a miniatura
que já tinha, e é o esperado. Prévia antiga no item 3: conferir `curl -s …/lottoexpert_app_mockup.png | sha256sum` contra o contrato; igual = cache do
WhatsApp (chave: URL da imagem), não defeito do site.

**Irreversível:** nenhuma URL sai nem muda, e o App Link não depende deste arquivo. O que não volta é o **cache do WhatsApp/Facebook por URL da
imagem**: arte errada publicada no mesmo caminho não se corrige com efeito imediato, porque URL nova exigiria mexer no `<head>` (adiado pelo
usuário). A aprovação do passo 4 é o portão.

**Reversão:** antes do deploy, `git revert` do merge (arte e linha do contrato juntas). Depois, D13 (5), `gh workflow run deploy.yml --ref
pre-modernizacao`: aquela árvore tem a imagem e o contrato antigos, coerentes. O cache do WhatsApp pode misturar as duas imagens.

**Risco:** alto (URL fixa do convite, contrato e deploy). (a) arte errada ou com dado pessoal fica em cache: passo 4; (b) dimensão diferente da
declarada no `<head>` corta a prévia: critério por `file`; (c) arquivo pesado e o WhatsApp omite: limite de bytes; (d) quem tiver versão anterior à 2.08.00 pode ver na prévia
tela que ainda não tem: aceito pelo usuário (D43 (b)); (e) a arte não ficar pronta a tempo: o deploy único sobe com o mockup de hoje e a troca vai em
`/release` próprio (nota da D42).

**Emenda (2026-12-01, D47):** este WP roda antes do WP-39 e não depende dele; vale sobre a "Decidido" e a "Depende de" do topo e sobre o passo 1.

**Relato (2026-12-01):**

- **Captura** (`tools/og/capturas/convite-bolao-2-08-00.png`, 1080×1920, sha256 `842c31b8…25a5ac`): build debug da tag `v2.08.00` (`9f5b67fe`), num
  clone à parte, com o `google-services.stub.json` do CI do app; AVD `lotto-api34` em `-read-only`, porta 5590 (não a 5580 do passo 2, para não
  mexer no AVD nem nos bolões do WP-34); Premium pelo botão de debug do próprio app. Bolão de exemplo "Turma do Trabalho", Mega-Sena, concurso 3093,
  10 cotas, 4 jogos, participantes fictícios Eu, Ana, Bruno e Carla. Tema claro, barra em demo mode. Sem edição.
- **Arte:** `node tools/og/gerar.mjs`, nova arte `convite`; PNG real, 1024×1024, 234154 bytes (era JPEG de 542 KB servido como `image/png`). As 5 artes
  do WP-20 saíram iguais por `cmp` antes e depois, na mesma máquina.
- **Aprovação, literal:** "o 1 eu aprovo, o resto segue o recomendado" (usuário, 2026-12-01; 1 = "Aprova a arte do convite?"), depois de ver o arquivo
  final, a 360 px e ao lado da atual, numa página local. sha256 aprovado, igual ao de `public/`:
  `3e0e2e6d30383472b37603bcdeaa90433afd6d6a42b68f2f2114d37bb3822ded`.
- **Dimensão da captura:** `wm size 1080x1920`, densidade 420, o padrão do WP-34; o AVD é 1080×2400. O critério "dimensão nativa do emulador" se lê "a do padrão
  WP-34", e a arte a exibe menor (440 px).
- **Auditoria QA (`5e14a0e`):** sem achado alto; 131 caminhos iguais em `dist/`, só o mockup difere; 1 bit trocado reprova; arte regenerada igual à commitada. Corrigidos
  depois: largura da captura numa variável só, campo `fixa` no gerador, docs. `test_convite.mjs --producao` acusa só o mockup até o deploy (esperado, D47).
- **Só no navegador, parte A (usuário, 2026-12-01):** "ficou otimo", depois de o agente abrir no navegador do PC a imagem e os dois convites de teste (Mega-Sena e
  Lotomania) de `dist/` local. Não disse navegador nem viewport; o Firefox e os 360 px não foram relatados.
- **Firefox (agente, sem janela, 1280 px, `dist/` local):** a imagem abre. O card do convite saiu transparente no print, provavelmente no início da animação de entrada:
  **não provado** no Firefox. O HTML do convite é igual ao de `origin/master`, que este WP não muda. Os 360 px do card também não foram relatados.

**Fechado (2026-12-01):** PR #89 mesclado pelo usuário (`5c066d7`); CI do #37 verde (run 46731468281: `plano`, `site` com lychee, `lighthouse`). A parte B (depois do
`/release`, com link nunca enviado) é do usuário e está no `handoff.md`.

Publicado em 2026-12-05 (PR #96, `develop → master`).
