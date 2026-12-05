---
id: WP-40
titulo: A página convite.html abre o convite do bolão pelo fragmento, sem mandar os dados ao servidor
area: infra
status: todo
depende_de: [WP-39]
adr: [ADR-001, ADR-002, ADR-005, ADR-006]
spec: ""
decisoes: [D13, D41]
tamanho: M
risco: alto
visual: true
branch: feat/wp-40-convite-no-fragmento
---

# WP-40 — A página `convite.html` abre o convite do bolão pelo fragmento, sem mandar os dados ao servidor

**Depende de:** WP-39 (a rede: vetores e teste) e o **deploy único** (D13), que não é WP: o pré-voo prova com
`git fetch origin && git merge-base --is-ancestor origin/feat/wp-08-layout-unico origin/master` (sai 0) e o relato do
teste da D13 (4) (roteiro B do WP-39). D41 (usuário, 2026-12-01): `/release` próprio depois do deploy único, sem outro WP. **Fora do repositório:** o WP-209 do app (`todo`, depende do WP-197 do app, `todo`) é
quem passa a gerar o link; **esta página vai ao ar antes** dele. **Achados roteados:** `CONVITE-HTML-FRAGMENTO-SEM-WP-01`.

**Branch:** de `develop` atualizado **depois** do deploy único (D41 (a1)); PR mira `develop`.

**Objetivo:** `https://ghfsoftware.com/lotto-expert/sweepstake-invite/convite.html` existe, lê o `d` do fragmento
(`#d=`) e, sem ele, da query (`?d=`), mostra o mesmo resumo do convite de hoje e abre o app por
`lottoexpert://sweepstake?d=`, sem que o `d` do fragmento saia do navegador em nenhuma requisição.

**Contexto** (lido no app por `git show feat/wp-225-scanner-livre-na-mega-e-na-lotofacil:`, `4871e29a`, 2026-12-01):

- **ADR-060 do app** (aceita, 2026-11-24; D67 do app): o link passa a ser `…/convite.html#d=<d>`. O caminho é **novo** de propósito: as
  versões instaladas têm App Link para o prefixo `lottoexpert-invite.html`, leem só a query e, com `#d=` no mesmo
  caminho, abririam na Home sem aviso. Com `convite.html` elas abrem o navegador, a página lê o fragmento e o
  botão importa, com um toque a mais.
- **Ordem, portão de release do WP-209 e H74 do app:** página no ar **antes** de qualquer versão com `#d=` chegar à Play,
  mesmo ao teste interno; sem ela, 404 para toda versão antiga e todo navegador. `curl` da página com 200 e
  corpo que contém `location.hash`.
- **Regra de leitura do app** (`SweepstakeInviteLink`, seção Fixado do WP-209): o primeiro par com chave
  **exatamente** `d`, valor depois do **primeiro** `=`, sobre o fragmento já decodificado uma vez (`Uri.getFragment()`);
  fragmento não vazio vence; vazio não vence a query; query presente vale (mesmo vazia); teto de 102.326 caracteres.
- **O que o H74 sugere e este WP não segue:** (a) `URLSearchParams` sobre o fragmento troca `+` por espaço e o app não
  (`getFragment` preserva): a página e o app divergiriam num `d` com `+`; (b) publicar o mesmo arquivo também em
  `lottoexpert-invite.html`: a página antiga não muda neste WP. O caso que sobra (`lottoexpert-invite.html?d=A#d=B`, em que o app
  importa B e a página antiga mostra A) nenhum emissor gera.
- **Hoje não há emissor:** nenhuma branch do app cita `convite.html` em `app/src/main`. A página é aditiva e
  não tem tráfego até o WP-209 sair.
- **O site não a comporta ainda:** `check_site.py` §13 só admite um `.html` em `public/`
  (`:1034-1035`); `CONGELADAS` (`:1095`) tem de ser igual às páginas de `tools/contrato.sha256` (`:1120`);
  `CONTRATUAIS` (`:195`), `PUBLICADAS` (`:205`) e `FORA_DO_MAPA` são listas fechadas.
- **Privacidade, o que o servidor (GitHub Pages) não recebe:** com `#d=`, só o caminho; nem o navegador nem o crawler de
  prévia enviam o fragmento, e o `Referer` nunca o leva. Com `?d=` (links antigos e versões antigas), o servidor continua
  recebendo. A frase pública sobre isso é do texto legal do app.

**Decisão de arquitetura: ADR novo do site (ADR-011), escrito pelo `site-arquiteto` antes do código.** Sem ele o `site-dev` não
começa. Ele fixa:

1. `convite.html` entra na lista do ADR-001 **antes** do app adotá-lo (o ADR-001 pede "no mesmo WP que o app o adota"; aqui a
   ordem é inversa, por exigência do ADR-060 do app). O caminho e a leitura de `#d=` e `?d=` ficam **para sempre**.
2. **Arquivo em `public/`, byte a byte**, ao lado da página antiga: segunda exceção nominal do ADR-002 §3. É a
   exceção que a régua "página em `public/` é reprovada" já abre para o deep link: hash estável em
   `contrato.sha256`, que a página gerada não dá (o CSS com hash muda a cada build). O custo aceito é a lógica
   de decodificação existir em duas cópias; o teste do WP-39 as prende ao mesmo conjunto de vetores.
3. **A página antiga não muda um byte neste WP** e fica no ar para sempre. Depois dele,
   só o WP-23 a muda (D41 (b1)); o WP-24 e o WP-29 miram `convite.html`.
4. **Já nasce sem terceiros:** `pako-2.1.0.min.js` e `inter-latin-wght.woff2` ao lado dela, com os sha256 e
   caminhos do veredito do WP-23 (§1 a §3), `<main>`, sem ignore do html-validate. O WP-23 depois **reusa** esses arquivos.
5. Regras do `check_site.py`: §14 e §16 isentos como o convite antigo (deep link, uma língua, sem `canonical`, `hreflang` nem
   `robots`; fora do sitemap); §15 (a)/(b) e §17 **valem**; §15 (c) isenta.
6. O botão continua `lottoexpert://sweepstake?d=` (as versões antigas só leem query).

**Ler antes:** ADR-001, ADR-002 §3; veredito do WP-23; WP-39 e `tools/test_convite.mjs`; o convite antigo inteiro; do app, ADR-060,
WP-209 (Contexto e Fixado) e H74, por `git show` (sem checkout).

**Arquivos-alvo:**

- `.claude/context/decisions/ADR-011-*.md` (novo), e `docs/ARQUITETURA.md`, `CLAUDE.md` (lista contratual), `invariantes.md:12` e `:14`
- `public/lotto-expert/sweepstake-invite/convite.html`, `pako-2.1.0.min.js` e `inter-latin-wght.woff2` (novos)
- `tools/contrato.sha256` (três linhas novas; as existentes não mudam)
- `tools/check_site.py` (`CONTRATUAIS`, `PUBLICADAS`, `FORA_DO_MAPA`, §13, `CONGELADAS`, §15, §17 e a docstring)
- `tools/test_convite.mjs`, `tools/fixtures/convite/` (casos `#d=`; os vetores são os mesmos)
- `tools/orcamento-lighthouse.json` (a página medida, como no passo 8 do WP-23)

**Fora:** `lottoexpert-invite.html`; `assetlinks.json` (a verificação é por host, o caminho novo não pede mudança) e `CNAME`;
`assets/lottoexpert_app_mockup.png`; texto legal (`src/content/legal/`); o repositório do app (manifesto com o segundo
`pathPrefix`, emissão, espelho: WP-209); **desenho novo** (WP-24); língua além do pt.

**Passos:**

1. Pré-voo: deploy único em `master` e relatado; WP-39 `done`; reler o ADR-060 e o WP-209 na ref mais nova do app (o contrato pode ter mudado). Se
   já existir emissor de `#d=` publicado, parar e avisar: a página está atrasada.
2. ADR-011. Só depois o código.
3. `convite.html` é cópia da página de hoje (mesmos textos, CSS, card, `LOTTERY_MAP`, `decodeV1`/`decodeV2`) com estas diferenças, e só elas:
   - **leitura:** fragmento com a regra do app (`decodeURIComponent` uma vez sobre `location.hash` sem o `#`; `%` inválido = o texto cru);
     fragmento não vazio vence; senão a query; sem nenhum, a mensagem de erro de hoje;
   - **`hashchange`:** abrir outro convite na mesma aba só muda o fragmento e **não** recarrega a página; o listener recarrega.
     A página antiga não precisa disso;
   - **botão e redirecionamento:** `lottoexpert://sweepstake?d=` + token. Token do alfabeto do app (`A-Z a-z 0-9 - _ .`) passa idêntico; fora dele,
     `encodeURIComponent` (o app decodifica a query), para `+` e espaço não se perderem. Ordem, prazo (1.500 ms) e ramos
     de degradação iguais aos de hoje;
   - **nada sai:** nenhum `fetch`, `XMLHttpRequest`, `sendBeacon`, `gtag`, `localStorage` ou imagem com o token; `<meta name="referrer" content="no-referrer">`;
     nenhum recurso de outra origem;
   - `pako`, Inter e `<main>` como no veredito do WP-23; os ícones continuam em `../../assets/lottoexpert/`.
   - **prévia:** o crawler não vê o fragmento, então `og:*` é genérico e **igual** ao de hoje (mesmos títulos e o mesmo mockup, na URL de sempre; *(emenda 2026-12-01, D42: os bytes são os do WP-41 se ele já tiver subido)*); o texto novo, se
     houver, é do usuário.
4. `check_site.py`, contrato, teste e docs. Mutações (critérios). 5. Roteiro do usuário. 6. `/release` próprio (D41 (a1)).
   Depois da página no ar, o usuário fecha o H74 e o portão do WP-209 no repositório do app.
7. Quando a versão com o WP-209 estiver na Play: `/legal lottoexpert` (Política e Termos do app), **não antes**: a frase seria
   falsa para quem tem a versão de produção. É trabalho do `/legal`, não deste WP.

**Critérios de aceite:**

- `git diff` contra a base não toca `lottoexpert-invite.html`, `assetlinks.json`, `CNAME` nem o mockup, e as linhas deles em `contrato.sha256` não mudam;
  `(cd dist && sha256sum --quiet -c ../tools/contrato.sha256)` sai 0.
- `npm run test:convite` verde com as **duas** páginas: todos os vetores do WP-39 por `?d=` na antiga e por `#d=` **e** `?d=` na nova, com o mesmo
  resumo, o mesmo `href` e o mesmo redirecionamento. Casos de `convite.html`: `?d=A#d=B` usa B; `?d=A#d=` usa A;
  `#x=1&d=A` usa A; `#d=A&d=B` usa A; `#d=A=B` dá `A=B`; `#d`, `#dd=A`, `#data=A`, `#` sem query = mensagem; com query, a query; `#d=A+B` preserva o `+` no `href` (`%2B`);
  `%` inválido não lança; `hashchange` mostra o segundo convite; `pako` ausente e token truncado mantêm o botão.
- O mesmo teste roda a tabela do CA1 a CA3 do WP-209 sobre a função de leitura da página (a divergência página × app é o
  risco 3 de lá); a resposta esperada é a do app, copiada com `arquivo:linha` e ref.
- Nada sai: `grep -nE 'fetch\(|XMLHttpRequest|sendBeacon|gtag|localStorage|https?://' convite.html` só mostra o `og:image` e a Play; no Chrome headless, com
  `#d=`, o log de requisições tem só arquivos do site, e nenhuma URL nem `Referer` contém o token (saída no relato).
- `check_site.py --raiz dist` verde; `npx html-validate` sem entrada nova em `.htmlvalidateignore`; `lychee` verde; `tools/lighthouse.py` verde com a página, nenhuma
  requisição a outra origem; `sha256` do `pako` `ede2693a…4907` e da Inter `100505…2f83`.
- **Mutações que reprovam** (10): query vencendo o fragmento; fragmento vazio vencendo a query; `startsWith('d')`; `URLSearchParams` no fragmento; `hashchange`
  removido; botão em `#d=`; botão sem codificar `+`; `<script src>` do cdnjs; um `fetch` com o token; `convite.html` fora de `CONTRATUAIS` (o arquivo
  apagado tem de reprovar).

**Só no navegador/aparelho** (o usuário faz e reporta; sem o relato o WP não fecha):

*Antes do `/release`, `dist/` local (`-b 0.0.0.0` para o celular):* (1) PC, 360, 768 e 1280: `convite.html#d=<v1>` e `#d=<v2>` (tokens do WP-39) com os dados certos e a
aparência da página antiga; aba Rede: nenhuma requisição com o token nem a outro host. (2) Na mesma aba, colar outro `#d=`: o resumo troca.
(3) Sem `d` e `#d=abc`: mensagens de hoje. (4) Android com a versão da **Play**: o botão da página abre Importar. (5) Um Android com versão
**antiga**: idem. (6) Safari no iPhone: resumo e botão da Play.

*Depois do `/release`:* (7) `node tools/test_convite.mjs --producao` verde, e `convite.html` com 200 sem redirecionamento. (8) O link `https://ghfsoftware.com/…/convite.html#d=<v2>`
colado no WhatsApp: prévia com o mockup, o toque abre o navegador (nenhuma versão da Play intercepta o caminho ainda) e o botão
importa. (9) O link antigo `?d=` do histórico do WhatsApp continua abrindo o app.

**Irreversível:** a URL é aditiva, mas a partir da primeira versão do app que gera `#d=` ela circula para sempre: tirar `convite.html`, ou deixar de
ler `#d=` ou `?d=`, é 404 ou convite mudo em toda versão antiga. Nada sai do site. App instalado: não intercepta `convite.html` (versão antiga) ou
passa a interceptar (versão com o WP-209); nos dois casos o `assetlinks.json` é o mesmo.

**Reversão:** antes de existir emissor publicado, `git revert` e novo deploy, sem efeito para ninguém; tag `pre-wp-40` em `master` e na política do
ambiente, como no WP-23. **Depois do primeiro emissor não há reversão da página**, só correção para a frente; por isso o
teste e o roteiro vêm antes do H74. Se falhar em produção antes do app sair, o usuário **segura a versão** do app.

**Risco:** alto (URL contratual nova e definitiva). Específicos: (a) app publicado antes da página, 404 — portão do WP-209, H74 e passo 1; (b) página e app lerem `d` diferentes —
tabela do WP-209 no teste; (c) `hashchange` esquecido, o segundo convite mostra o primeiro; (d) página antiga tocada de passagem — contrato; (e) alguém trazer para cá o desenho do WP-24;
(f) o ADR-060 do app mudar antes do WP-209 — passo 1.
