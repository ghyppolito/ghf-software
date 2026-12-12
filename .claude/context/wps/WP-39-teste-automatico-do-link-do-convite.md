---
id: WP-39
titulo: O CI prova que o link do convite do bolão abre com as versões antigas e a nova do LottoExpert
area: infra
status: done
depende_de: []
adr: [ADR-001, ADR-002, ADR-006]
spec: ""
decisoes: [D13, D40, D48, D49]
tamanho: M
risco: alto
visual: true
branch: feat/wp-39-teste-do-convite
---

# WP-39 — O CI prova que o link do convite do bolão abre com as versões antigas e a nova do LottoExpert

**Depende de:** nada em código. A branch sai de `feat/wp-08-layout-unico` (integração da D13) e o PR mira essa
integração. Roda **antes** do deploy único. Pela D40 (2026-12-01, usuário) ele **bloqueia** o
deploy único, o passo entra no `deploy.yml` e os 9 ícones mais `lottoexpert.png` entram em `tools/contrato.sha256`.
**Ordem (emenda 2026-12-01, D42):** o roteiro A roda **antes** do WP-41, que troca os bytes do mockup: com eles trocados, o `--producao` do passo 5 do
roteiro falharia nessa linha contra o site atual sem defeito real. O WP-41 depende deste WP e vai em PR separado. *(Emenda 2026-12-01, D47: o WP-41 vem antes
e não depende deste WP; a falha só na linha do mockup, até o deploy, é esperada no passo 5.)*

**Achados roteados:** `CONVITE-ICONES-SEM-REGRA-01`. **Não entra:** `INVITE-PAKO-CDNJS-01` (WP-23),
`CONVITE-HTML-FRAGMENTO-SEM-WP-01` (WP-40).

**Objetivo:** um teste automático, sem rede, abre o convite publicado em `dist/` com tokens gerados pelo código
de cada versão do app que já emitiu link, e reprova se o resumo, o botão, o redirecionamento ou os ícones
deixarem de funcionar. Um roteiro curto prova no aparelho o que o CI não alcança.

**Contexto:** pedido do usuário (2026-12-01): "algo muito importante pois pode parar o compartilhamento de
bolão do app". Conferido em 2026-12-01, site `02b4353`, `origin/master` `15fca2f`:

- **O que já prende os bytes.** `tools/contrato.sha256` (4 linhas: convite, `assetlinks.json`,
  `lottoexpert_app_mockup.png`, `CNAME`) roda no `pr.yml` e no `deploy.yml`; os quatro são iguais a
  `origin/master` *(emenda 2026-12-01, D42: o mockup deixa de ser depois do WP-41; os outros três seguem)*. Isso prova que a página não mudou. **Não prova que ela funciona**, e deixa de proteger no
  dia em que um WP (23, 24, 29) muda o hash de propósito.
- **Lacuna: os ícones das loterias.** A página monta `../../assets/lottoexpert/<Loteria>.png` por JS
  (`lottoexpert-invite.html:290-300` e `:407`); só o `MegaSena.png` está no HTML (`:247`). Os 9 PNG são iguais por
  `sha256` entre `origin/master:assets/lottoexpert/` e `public/assets/lottoexpert/`, mas estão fora do
  `contrato.sha256`. O §3 do `check_site.py` só resolve `src`/`href` literais e o §13 só compara `public/` com
  `dist/`: apagar `public/assets/lottoexpert/Quina.png` passa verde. O `onerror` (`:247`) troca pelo ícone do
  app, então a falha é silenciosa. `assets/lottoexpert.png` (o substituto) está na mesma situação.
- **O §6 do `check_site.py` só confere o package** do `assetlinks.json`, não os dois `sha256_cert_fingerprints`.
- **Comportamento da página, medido** num `node:vm` com o `pako` 2.1.0 do tarball (sha256 `ede2693a…4907`, o do
  WP-23):
  - sem `?d=`, ou `?d=` vazio: mensagem de erro, **sem card, sem botão e sem redirecionamento** (`:377-381`);
  - `?d=` inválido, truncado ou `pako` ausente: mensagem "Não conseguimos exibir o resumo…", card
    com "Convite de Bolão", botão e redirecionamento a 1.500 ms com o token cru (`:388-400`). **Cdnjs bloqueado não perde o
    convite**, só o resumo;
  - válido: nome, concurso, cotas, total de jogos, valor, ícone, botão e redirecionamento
    (`:402-425`); `l` desconhecido mostra "Loteria" e mantém o ícone inicial;
  - `lottoexpert://sweepstake?d=${token}` (`:383`) usa o valor **decodificado** por `URLSearchParams`, sem
    recodificar. O alfabeto que o app emite (`A-Z a-z 0-9 - _` e o prefixo `2.`, sem padding) passa idêntico.
    `+` na query vira espaço e `%2B` vira `+`: só aparecem em link adulterado por intermediário.
- **Códecs do app** (`../lotto-expert`, `domain/model/SweepstakeCoder.kt`, blob por tag):

  | Blob | Versões | Emite |
  |---|---|---|
  | `d0ec1ab1` | commit `47e65754` (2026-04-11), nenhuma tag | v1 com `t` lista de texto |
  | `b98bac4c` | v1.14.15, v1.15.01, v1.16.06, v1.17.00, v2.00.07 | só v1 (`android.util.Base64` URL-safe sem padding) |
  | `702fca12` | v2.01.01 | v1 até 100 dezenas, senão v2; máximo 115 jogos |
  | `51af6789` | v2.02.01, v2.02.02, v2.03.00, v2.04.02, v2.05.02, v2.05.03 | idem; máximo 150 jogos |
  | `14c2528e` | commit `39e4b4e2`, nenhuma tag | idem (muda só o `decode`) |
  | `bae4bf7f` | v2.06.00, v2.07.00, 2.07.02 (`9458a181`) e v2.08.00 | idem (teto de 64 KB no `decode`, ADR-053 do app) |

  O WP-225 (v2.08.00, antes `4871e29a`, worktree limpo) **não toca no coder**, e `git grep 'convite\.html'` em
  `app/src/main` de todas as branches sai vazio. O link é o mesmo literal em todas as 14 tags e em v2.08.00
  (hoje `SweepstakeViewModel.kt:1006`). O app de release usa R8, e o
  `proguard-rules.pro` mantém `domain.model.**` nas tags conferidas (v1.14.15, v1.17.00, v2.00.07, v2.02.01,
  v2.06.00, v2.07.00) e em v2.08.00: as chaves JSON do v1 não são renomeadas.

  *(Emenda 2026-12-01: a tag `v2.08.00` existe e aponta o que esta tabela chamava de `4871e29a`; os dois nomes são o mesmo blob `bae4bf7f`. Tag e hash de commit não se misturam mais no texto.)*
- **O token legado do teste do app não é emissão de aparelho.** O de `SweepstakeCoderTest.kt:121-122` tem o
  cabeçalho gzip `1f8b08 00 00000000 02 ff` (XFL=2, OS=255); o `GZIPOutputStream` do Java escreve XFL=0. Foi
  feito à mão. Serve como vetor extra, **não** como prova da versão antiga.
- **Nenhum WP aberto cobria.** O WP-23 muda a página antiga e o WP-40, o WP-29 e o WP-24 fazem ou mudam a
  `convite.html` (D41), todos **depois** do deploy único e com teste à mão com link real. Este teste passa a ser a **rede** deles:
  roda sobre o que cada um publicar.

**Veredito de arquitetura (site-arquiteto, 2026-12-01):**

1. **Vetor válido = token emitido pelo código do app.** Extrai-se o coder de cada blob com
   `git -C ../lotto-expert archive <ref> <caminhos>` para o scratchpad (só leitura: sem worktree, sem checkout, sem
   arquivo novo no repositório do app) e compila-se na JVM com o `domain/strategy/` e os poucos `domain/model/`
   que ele importa (`LotteryConfig` e os de `buildQuadrantMap`/`buildGridQuadrantMap`), o Gson e, só no `b98bac4c`
   e no `d0ec1ab1`, um
   substituto de `android.util.Base64` com as mesmas flags (`getUrlEncoder().withoutPadding()`).
   `kotlinc` standalone de versão fixa, com sha256 conferido, baixado para o scratchpad.
   **Reimplementar o encoder em Node é recusado:** o mesmo entendimento errado do formato passaria dos
   dois lados (oráculo fraco). Node só monta os casos **adulterados** (lixo, truncado, `l` desconhecido).
2. **Limite da JVM:** o deflate e o byte OS do gzip variam entre a JVM e o Android, então o token não
   é byte a byte o do aparelho; o conteúdo é. R8 também não roda aí. Fecham isso **dois tokens de
   aparelho** (2.07.02, v1 e v2) que o usuário gera no roteiro, gravados com `origem: "aparelho"`. O
   repositório é **público**: bolão inventado ("Teste do convite"), nunca um link real de alguém.
   Regerar não compara bytes de token: compara o conteúdo decodificado.
3. **Execução: Node, sem rede, sem dependência de DOM.** `node:test` + `node:vm`, o `<script>` inline extraído
   de `dist/` (nunca de `public/`) e um DOM mínimo que nasce dos `id` e `style` do **HTML publicado** (id que
   não existe no HTML devolve `null`, como no navegador). `window.location` é um acessor que registra a atribuição;
   `setTimeout` registra o prazo. Chrome headless não entra no CI: a navegação para esquema próprio e o
   terceiro no caminho o deixariam instável para um ganho pequeno. Ele roda **uma vez** na auditoria (critério abaixo).
4. **`pako`:** `devDependency` exata `"pako": "2.1.0"`, com `integrity` no lockfile, e o teste confere o sha256
   `ede2693a…4907` antes de usar. O carregador resolve o `<script src>` do HTML: a URL exata do cdnjs vira esse arquivo;
   caminho local vira o arquivo de `dist/` (assim o WP-23 não precisa mexer no teste); **qualquer outro script
   externo reprova**. O CI nunca fala com o cdnjs. O risco de o cdnjs cair ou trocar o arquivo em produção é do
   WP-23; a conferência pós-deploy (`--producao`) o mede.
5. **Onde roda:** `pr.yml`, job `site`, depois do contrato. `deploy.yml`, job `build`, no mesmo ponto e antes do
   upload (D40 (b)). O push em `master` dispara `pr.yml` e `deploy.yml` em paralelo, então só o
   passo no `deploy.yml` impede a publicação.

Sem ADR novo: nada disto muda o ADR-001 nem o ADR-006.

**Condições do arquiteto (2026-12-01, pré-código; veredito aprovado):** a tag `v2.08.00` (`9f5b67fe`, blob `bae4bf7f`) é a ref principal
desse blob e prevalece sobre `4871e29a` no texto acima (15 tags, não 14); `refs` é lista por blob. `vetores.json` tem
`"aparelho": "pendente" | "presente"`: `pendente` exige zero vetores `aparelho`, `presente` exige ao menos um v1 e um v2, outro valor
reprova (asserção sempre executada, sem `skip`). Nenhum hash, dimensão ou assinatura do mockup no teste (WP-41); `--producao` lê a lista
de `contrato.sha256`, sem número fixo de linhas. `assetlinks.json`: a lista inteira das **duas** relações (`handle_all_urls` e
`get_login_creds`). `pako` e o script inline no mesmo contexto `vm`. Diretório do teste por `CONVITE_DIST`. O PR para a integração não
dispara o `pr.yml`: "CI verde" é o do #37 depois do merge; antes, prova local com saída. `kotlinc` e `gson` com versão e sha256 em
`regenerar.md`; `java.util.Base64` nos blobs que já o usam.

**Ler antes:** ADR-001; `invariantes.md`; a linha da D13 e da D40; `public/lotto-expert/sweepstake-invite/lottoexpert-invite.html:289-429`;
`../lotto-expert` ADR-006, ADR-053 e ADR-060 (só leitura) e `SweepstakeCoder.kt`; `tools/test_landing.mjs` (molde).

**Arquivos-alvo:**

- `tools/test_convite.mjs` (novo): o teste e o modo `--producao`
- `tools/fixtures/convite/vetores.json` (novo) e `tools/fixtures/convite/GeraVetores.kt` + `regenerar.md`
  (novos: o gerador, que não roda no CI, e como regenerar)
- `package.json`, `package-lock.json` (`pako` 2.1.0 em `devDependencies`, script `test:convite`)
- `.github/workflows/pr.yml` e `.github/workflows/deploy.yml` (um passo cada; D40 (b))
- `tools/contrato.sha256` (10 linhas novas, D40 (c); as 4 atuais não mudam)
- `CLAUDE.md` (bloco Comandos), `docs/ARQUITETURA.md` (verificação)

**Fora:** o convite, `assetlinks.json`, `lottoexpert_app_mockup.png`, `CNAME` e tudo em `public/` (D13);
`src/`; `tools/check_site.py`; o repositório do app; o `convite.html` do ADR-060 do app; `pako` local (WP-23).

**Passos:**

1. **Pré-voo.** `git -C ../lotto-expert fetch` e, em cada ref candidata a 2.08.00, conferir que o blob do coder é
   `bae4bf7f` e que `app/src/main` não cita `convite.html`. Blob diferente: vetores do blob novo. `convite.html`
   presente (WP-209/ADR-060 do app): **parar e avisar o usuário**, porque a página nova teria de ir ao ar antes do app.
2. **Vetores** (`vetores.json`; cada um com `ref`, `blob`, `formato`, `origem`, `token`, `esperado`):
   - por blob com tag (`b98bac4c`, `702fca12`, `51af6789`, `bae4bf7f`): v1 nas 9 loterias; nos três últimos, v2 nas 9;
   - fronteira: **100** dezenas sai em v1 e **101 ou mais** em v2 (Lotofácil, 15 por jogo: 6 jogos = 90 e 7 = 105;
     100 exatas: Timemania, 10 jogos de 10; 101: 9 jogos de 10 e um de 11, que o encoder aceita);
   - nome com acento e emoji (`Bolão São João 🍀`) e com `<b>&"` (tem de sair como texto);
   - 150 jogos de Lotomania em v2 e 115 no `702fca12`; maior v1 (v1 forçado por dezena fora da faixa, como em
     `SweepstakeCoderTest`);
   - +Milionária com trevos; Timemania com time por jogo (dicionário com mais de um item); Dia de Sorte com "Março";
     Lotomania com a dezena 100; custo com centavos; concurso e cotas > 127 (varint de 2 bytes);
   - pelo menos um token com `-` e um com `_` no corpo, em cada formato (o teste afirma que existem);
   - `d0ec1ab1` (`t` lista de texto) e o token literal de `SweepstakeCoderTest.kt:121-122`, marcado `origem: "artesanal"`;
   - dois de aparelho (2.07.02, v1 e v2, bolão inventado) depois do roteiro.
   O `esperado` sai do objeto que **entrou** no encoder, nunca da página, e o gerador afirma que o `decode` do
   app (`bae4bf7f`) devolve o mesmo objeto (salvo `d0ec1ab1`, que o app de hoje não lê).
3. **Casos do teste:** para cada vetor, card visível, carregando oculto, erro oculto, loteria (título e selo), classe de tema,
   nome, concurso, cotas, jogos, valor (normaliza o espaço NBSP), ícone da loteria; `href` do botão **e**
   `window.location` iguais a `lottoexpert://sweepstake?d=` + token idêntico, uma atribuição só, a 1.500 ms; com
   `&utm_source=x` e `#f` no link, o mesmo token. Degradação: sem `d`, `d=` vazio (mensagem, sem card, sem
   redirecionamento); `abc`, `2.abc`, v1 e v2 truncados em 8 e 40, versão binária diferente de 2, `pako` ausente
   (mensagem "Não conseguimos…", botão e redirecionamento com o token cru); `l` desconhecido e `null` como JSON.
4. **Casos do artefato (`dist/`):** o caminho exato existe como arquivo (e não há `lottoexpert-invite/index.html`); 0
   `<meta http-equiv="refresh">` no convite; `LOTTERY_MAP` tem as chaves 1 a 9 com o nome e o arquivo certos
   (tabela literal do teste); os 9 ícones, `lottoexpert.png` e o favicon existem, têm assinatura PNG e
   tamanho > 0; `og:image` é `https://ghfsoftware.com/` + arquivo de `dist/`; `assetlinks.json` com **uma** entrada, package
   `br.com.ghfsoftware.lottoexpert`, relação `handle_all_urls` e os dois fingerprints literais
   (`7B:27:…:24:61`, `9A:2A:…:4D:3A`); o `href` da Play com esse package; o convite lê `get('d')`, prende o
   esquema `lottoexpert://sweepstake` (host `sweepstake`, `AndroidManifest.xml:91`).
5. **`--producao [--base https://ghfsoftware.com]`** (à mão, com rede, fora do CI): GET de cada linha de `contrato.sha256`
   exceto `CNAME` (o Pages pode não servi-lo), dos 9 ícones e do `lottoexpert.png`, **sem
   seguir redirecionamento**: status 200 e bytes iguais aos de `dist/`; `content-type` do `assetlinks.json` contém
   `application/json`; o convite com `?d=` de um vetor responde 200; `pako` do cdnjs com o sha256 esperado.
   Sai diferente de 0 em qualquer falha.
6. `npm run test:convite` no `pr.yml` e no `deploy.yml`; `contrato.sha256` com as 10 linhas, cada hash conferido contra
   `git show origin/master:assets/…`; docs; CI do PR verde. O teste recebe a **lista de páginas** do convite (hoje uma): o WP-40
   acrescenta `convite.html` sem reescrevê-lo.
7. **Mutações** (sobre cópia de `dist/` no scratchpad, ver critérios). Só depois, roteiro do usuário.
8. Os WPs 23, 24, 29 e 40 já citam `npm run test:convite` nos critérios; no fecho, o `site-docs` confere o nome do comando.

**Critérios de aceite:**

- `npm ci && npm run build && npm run test:convite` verde **com a rede cortada** (`unshare -rn` depois do `npm ci`;
  saída no relato) e em menos de 10 s; `dist/` ausente falha pedindo o build, e zero vetores é erro.
- `(cd dist && sha256sum --quiet -c ../tools/contrato.sha256)` verde com 14 linhas (`git diff` só acrescenta 10, e trocar 1 byte de um ícone reprova) e `check_site.py` verde; `git diff --stat` contra a integração
  não toca `public/` nem `src/`; a lista de arquivos de `dist/` e seus sha256 são iguais antes e depois do WP.
- `vetores.json`: cobertura da tabela acima, afirmada pelo próprio teste (4 blobs × 9 loterias em v1, 3 × 9 em v2, mais as bordas);
  cada `blob` conferido com `git -C ../lotto-expert rev-parse <ref>:<caminho>` (saída no relato).
- **Mutações que têm de reprovar**, uma a uma, cada qual pela sua mensagem (14): (1) `decodeV2` sem o
  `slice(2)`; (2) `decodeV1` lendo `data.x` no lugar de `data.n`; (3) `costCents / 100` por `/ 10`; (4) o laço
  do `dictSize` removido; (5) `get('d')` por `get('D')`; (6) esquema `lottoexpert://` por `lottoexperts://`; (7) `appUrl` com
  `encodeURIComponent(token)` **e** com `token.toLowerCase()`; (8) botão sem `href` no ramo de erro; (9) o
  `setTimeout` do ramo válido removido, e outro, do ramo de erro; (10) `textContent` do nome por `innerHTML`
  (o DOM mínimo registra `innerHTML` à parte); (11) `Quina.png` apagado, e `Timemania.png` vazio; (12) duas
  loterias trocadas no `LOTTERY_MAP`; (13) um dígito de fingerprint e o package do `assetlinks.json`; (14) `<script src>` para outra URL, o
  `pako` com 1 byte trocado e o `id` `open-app-btn` renomeado. O dist real volta a passar no fim.
- **Chrome uma vez (site-qa, local):** com o `pako` real do cdnjs, os vetores (no mínimo um por blob, formato e
  borda) abertos no Chrome headless dão os mesmos textos e o mesmo `href` que o `vm`; saída no relato. Diferença =
  o DOM mínimo está errado, e o WP não fecha.
- `"aparelho": "presente"` em `vetores.json` (depois do roteiro A) antes do `done`.
- `npm audit` sem aviso novo; `node --test` sem `skip` nem `todo`.
- `deploy.yml` roda o teste entre o contrato e o upload; a prova é
  `gh workflow run deploy.yml --ref <branch>` só até o job `build` **se o usuário o disparar** (o ambiente
  `github-pages` só aceita `master`, o job `deploy` não publica), senão a leitura do diff pelo `site-qa`.

**Só no navegador/aparelho** (o usuário faz e reporta). **O WP fecha com o relato do roteiro A.** O roteiro B não
segura o `done` (senão a D40 (a) travaria o `/release` que ele espera): é o teste da D13 (4), e o `site-docs` o leva ao `handoff.md`.

*A. Antes do `/release` (o site no ar é o de hoje):*

1. App **2.07.02** (ou a que estiver na Play): criar o bolão "Teste do convite" de Mega-Sena com 2 jogos (v1) e um de Lotomania com 3 jogos
   (v2, o `d` começa com `2.`). Compartilhar os dois no WhatsApp para si mesmo e colar os links no relato
   (viram vetores `aparelho`; nada pessoal no nome).
2. Versão **antiga** instalada em outro aparelho ou emulador (a mais antiga disponível no explorador de app bundles do Play Console; de
   preferência 1.x): gerar um convite, e abrir nela os links v1 do passo 1. Na 1.x, o v2 **não** importa
   (formato posterior): o esperado é não quebrar.
3. No PC, com `dist/` em `python3 -m http.server 8080 -d dist`, os dois links com o host trocado mostram os
   dados que o app mostra.
4. `adb shell pm get-app-links br.com.ghfsoftware.lottoexpert`: `ghfsoftware.com: verified`. E os dois
   fingerprints do `assetlinks.json` conferidos no Play Console (integridade do app).
5. `node tools/test_convite.mjs --producao` contra o site **atual**: é a linha de base (se falhar agora, o problema já está no ar).

*B. Logo depois do `/release` (D13 (4), janela de pouco uso):*

6. `node tools/test_convite.mjs --producao` verde.
7. Os dois links do passo 1 pelo WhatsApp: com o app, abrem direto o app e importam; em aparelho sem o
   app e no PC, abrem a página com o card e o botão "Baixar na Google Play"; a prévia sai com o mockup *(emenda 2026-12-01, D42: a imagem nova, se o WP-41 estiver no deploy; a antiga por cache do WhatsApp não é defeito)*.
8. Um convite **novo** gerado pela versão da Play depois do deploy, um pela versão antiga, e um aparelho com
   **instalação nova** do app (a verificação do App Link acontece na instalação): `pm get-app-links` em `verified`.

**Irreversível:** nada sai do site e nenhum byte publicado muda. O que o teste protege é: caminho e `?d=` do convite,
`assetlinks.json` e o redirecionamento por esquema. App instalado com o domínio já verificado abre o link sem passar pela
página; um `assetlinks.json` quebrado só aparece em instalação nova ou reverificação, e por isso o passo 8 existe.

**Reversão:** do WP: `git revert` do merge (só CI, fixtures e `devDependency`). Do convite quebrado depois do deploy único
(passo 6 ou 7 falhou): D13 (5), `gh workflow run deploy.yml --ref pre-modernizacao`, com a tag já na política do ambiente e o
ensaio feito; o `deploy.yml` daquela árvore não tem este passo, então o teste novo **não** trava o rollback. Se só o passo novo do `deploy.yml`
falhar sem defeito real: PR pequeno que o remove, decisão do usuário, nunca `continue-on-error`.

**Risco:** alto (URL contratual e deploy). Específicos: (a) vetor errado dá falsa segurança — só vale token do código do
app, com o blob conferido; (b) DOM mínimo diferente do navegador — fechado pelo Chrome da auditoria e pelos passos 3 e 7; (c) falso
vermelho no deploy — teste sem rede, sem relógio e sem aleatoriedade; (d) dado pessoal em repositório público — só bolões
inventados; (e) a versão nova mudar o link (ADR-060 do app) entre este WP e a Play — o pré-voo e o passo 8 pegam.

## Estado da implementação (2026-12-01)

Emenda datada; os critérios acima não mudaram. O WP segue `doing`: faltam o roteiro A do usuário, `"aparelho": "presente"` em
`vetores.json` e o CI do #37 (o `pr.yml` só dispara em PR ou push para `develop`/`master`).

- **Código** (`022d500`, `fcd5122`): 132 vetores, 173 casos verdes sem rede em cerca de 0,9 s; 14 linhas no contrato; as mutações
  originais e as da auditoria do `site-qa` reprovam.
- **Chrome 157 local:** 173 de 177 casos iguais em `022d500`. As 4 diferenças são tokens fora do alfabeto do app. Os 4 casos v2
  cortados, novos, não foram ao Chrome.
- **`site-seo-perf`:** `dist/` idêntico (131 arquivos). `--producao` contra o site atual passou, rodado pelos agentes; isso **não
  substitui** o passo 5 do roteiro A, que é do usuário.
- **Rede cortada** provada com `bwrap --unshare-net`, porque `unshare -rn` é bloqueado nesta máquina. O `site-qa` aceitou a
  equivalência; o usuário não a confirmou.
- **`d0ec1ab1` nunca apontou para o convite atual:** seu link era `ghyppolito.github.io/ghf-software/lottoexpert.html?d=`. O vetor
  vale só pelo formato do token, não pelo caminho.
- **gson:** 9 versões geram vetores byte a byte iguais.
- **Resíduo roteado:** `CONVITE-LINK-PRE-TAG-404-01` (`triagem`) e `TEST-CONVITE-LEITOR-BAIXOS-01` (WP-40), em `achados-novos.md`.

**Emenda 2026-12-01 (escrituração):** o status passou a `blocked`, por troca confirmada pelo usuário no mesmo dia: falta só o roteiro A
(dois links do app, v1 e v2, e o passo 5 contra o site atual). O CI do #37 ficou verde em `8a951f4` (run 46655945028, 173 casos), com lychee;
isso cobre o item "CI do #37" acima, e o `"aparelho": "presente"` em `vetores.json` segue depois do roteiro A. O texto acima ("segue `doing`") descreve o momento anterior.

**Evidência parcial, que NÃO cumpre o roteiro A (agente, 2026-12-01; D47):**

- **Passo 5 rodado:** `node tools/test_convite.mjs --producao` contra o site atual: 15 linhas ok, "tudo igual a dist/". Depois do WP-41 ele acusa só o mockup até o
  deploy, e é o esperado.
- **Leitura, 2.08.00 de release (R8), APK reassinado com chave de debug, emulador:** v1 Mega-Sena (1 jogo) e v2 Lotomania (30 jogos) dos vetores,
  por `lottoexpert://sweepstake?d=`, importaram com loteria, nome, concurso, jogos e cotas certos. Esse build não salvou jogo ("Assinatura não confirmada",
  AVD sem Play Store).
- **Emissão, build debug da `v2.08.00` (sem R8), emulador:** bolões criados na tela, lacrados e compartilhados por "Compartilhar Bolão". Na página de `dist/`
  (Chrome): nome "Teste do convite", loteria, ícone, botão e os dados digitados no app conferem.
  - Mega-Sena, v1: concurso 3093, 4 cotas, 2 jogos (05 12 23 34 45 56; 03 08 19 27 41 58), R$ 12,00. Token `H4sIAAAAAAAAAC3KMQqEMBAF0KvIrz-SzCS7OuewE6uYQliSImEb8e4ri_V7JxJM3axEqq3DvIyO-MCEKDAsufU87HVItXyPnkE0WCDuu57_skZ6oSg1METG14aLDykn-pnyZvCM0y3b9QPo21SsdAAAAA`
  - Lotomania, v2: concurso 3006, 5 cotas, 3 jogos de 50 dezenas (surpresinha), R$ 9,00. Token `2.H4sIAAAAAAAAAGNiZeDdJ97CzioQklpckqqQkq-QnJ9XllmSysDc4SxfVSQRufSUfN5Uvoc-7Idi9tcLneqZ-JKtVjcs09UtQzSgeNN8XgACYT7zQwAAAA`
- **Por decisão do usuário (D47) estes tokens não viram vetor `aparelho`**; `vetores.json` segue `"pendente"`. Faltam, no celular com a versão da Play: um link de cada
  formato, `pm get-app-links`, os fingerprints no Play Console e a versão antiga.

**Emenda 2026-12-05 (fecho; roteiro A feito; D48, D49):** o status passou a `done`. Publicado no PR #92 (commit `5e8878a`); CI do #37 verde no run 47477349969 (plano, site e lighthouse), em `9b344cc`.

- **Aparelho.** O agente rodou o roteiro A no emulador `pole-play34` (imagem `google_apis_playstore`, D48). O usuário entrou com a conta Google e instalou o app pela Play, que trouxe a **2.08.01** (versionCode 70, instalador `com.android.vending`), com o mesmo blob `bae4bf7f` do `SweepstakeCoder` da 2.08.00.
- **Passo 1.** Dois bolões inventados "Teste do convite", lacrados e com as cotas pagas, compartilhados por "Compartilhar Bolão":
  - v1, Mega-Sena: concurso 3095, 4 cotas, 2 jogos (05 12 23 34 45 56; 03 08 19 27 41 58), R$ 12,00;
  - v2, Lotomania: concurso 3007, 5 cotas, 3 jogos de surpresinha, R$ 9,00.
  Viraram vetores `aparelho` no PR #92 (`5e8878a`), com `"aparelho": "presente"` e a ref `v2.08.01` acrescentada ao blob `bae4bf7f`. Os links https abertos no emulador foram direto ao app, na tela "Convite Recebido!", com os mesmos dados.
- **Passo 3.** `dist/` servido em 8080 e aberto no Chrome headless (a extensão Claude in Chrome estava desconectada): mesmos dados nos dois links.
- **Passo 4.** `pm get-app-links`: `ghfsoftware.com: verified`. A assinatura do app instalado é o 2º fingerprint do `assetlinks.json` (`9A:2A:…:3D:3A`). O usuário conferiu o 1º (`7B:27:…:24:61`) no Play Console em 2026-12-05 e disse "está ok".
- **Passo 5.** `--producao` falha só no mockup, o esperado até o deploy (D47).
- **Passo 2** saiu dos portões pela D49, que também tira a versão antiga do passo 8 do roteiro B (PR #93). Resíduo: `LOTTO-VERSAO-ANTIGA-CONVITE-01`, roteado ao repositório do app.
- `npm run test:convite`: 175/175.
- **Fica para depois do deploy:** roteiro B, passos 6, 7 e 8 (convite novo da versão da Play e instalação nova). Não segura o `done`.

Publicado em 2026-12-05 (PR #96, `develop → master`).
