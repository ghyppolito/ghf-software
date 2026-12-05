---
id: WP-20
titulo: Imagens de compartilhamento 1200×630 por página e twitter:card coerente
area: design
status: done
depende_de: [WP-11]
adr: [ADR-001, ADR-002, ADR-005, ADR-006]
spec: docs/AVALIACAO.md
decisoes: [D13, D16, D25, D26, D33, D35]
tamanho: M
risco: baixo
visual: true
branch: feat/wp-20-imagens-de-compartilhamento
---

# WP-20 — Imagens de compartilhamento 1200×630 por página e twitter:card coerente

**Depende de:** WP-11. Branch empilhada em `feat/wp-34-done` (PR #66): o PR deste WP mira
`feat/wp-08-layout-unico` e só abre depois do #66 mesclado.

**Achados que fecham aqui:** `OG-IMAGE-1200-PRODUCAO-01`, `LEGAL-OG-IMAGE-DIMENSAO-01`,
`TWITTER-CARD-IMAGEM-QUADRADA-01`, `OG-IMAGE-ALT-TYPE-01`, `ECLIPSE-OG-IMAGE-442-01`,
`HOME-OG-IMAGE-677-01`, `OG-IMAGE-QUADRADA-LANDINGS-01`, `OG-LOTTO-MOCKUP-IPHONE-01`,
`LOTTO-OG-TEMA-CLARO-01`, e `OG-MOCKUP-JPEG-PESADO-01` na parte das landings (a do convite é do WP-29).

**Achados que saem (precisam de destino novo antes do `done`, senão o `check_plano.py` regra 7
reprova; o destino é resposta do usuário):** `LOGO-ANO-E-FUNDO-ESCURO-01`, `ORG-LOGO-NAO-QUADRADO-01`
(duas linhas), `LOGO-RECORTE-DECODIFICA-01`, `JSONLD-IMAGE-FAVICON-PEQUENO-01`,
`LITERAIS-SEM-TOKEN-HOME-01`, `HOME-VER-TODAS-SEM-DESENHO-01`, `LEGAL-CALLOUT-SEM-HANDOFF-01`,
`PRIV-NOME-ACESSIVEL-ORDEM-01`.

**Objetivo:** a home, os 8 documentos legais, as 4 landings (pt e en) e a 404 compartilham uma imagem
1200×630 de verdade, e as tags `og:image:*`/`twitter:*` descrevem exatamente essa imagem.

**Contexto:** D16 (A) e o complemento de 2026-11-29 (usuário: "Agente compõe as 5 imagens"): o agente
monta em HTML, exporta 1200×630 e o usuário aprova cada uma antes de publicar. O redesenho do logo saiu
do escopo. O WP-11 só declarou o tamanho real das imagens atuais, e nenhuma é 1200×630.

## Veredito de arquitetura (site-arquiteto, 2026-11-29): APROVADO, com as condições abaixo

1. **Arquivos.** Fonte e gerador em `tools/og/`: fora de `src/pages/` e de `public/`, então nada disso
   vai ao ar. Publicado em `public/assets/og/`, com caminho novo e versão no nome: `ghf-v1.jpg`,
   `lottoexpert-v1.jpg`, `topowalk-v1.jpg`, `poleposition-v1.jpg`, `eclipsego-v1.jpg`. `assets` já está em `PUBLIC`
   (`tools/check_site.py` §13): a lista fechada não muda. É URL fixa de `og:image` (ADR-006 §2); não é
   URL contratual (ADR-001) nem entra em `tools/contrato.sha256`. Trocar a arte depois é `-v2`, nunca
   sobrescrever: WhatsApp, X e Facebook guardam a prévia pela URL da imagem.
2. **Arquivos antigos intactos.** `lottoexpert_app_mockup.png` continua em `public/assets/` com os
   mesmos bytes (`tools/contrato.sha256:3`, D13), só para o convite. A landing passa à imagem nova: a D16
   pede uma imagem por app e congela apenas o convite e o arquivo. `GHFSoftware.png` fica (logo do
   JSON-LD, `src/i18n/apps.ts:195`). `topowalk_screenshot.png`, `poleposition_real_mockup.png` e
   `eclipse-go.png` ficam sem consumidor em `public/`, mas **não saem neste WP**
   (`PUBLIC-OG-ANTIGAS-ORFAS-01`).
3. **Reprodutibilidade.** O script entra no repositório. Usa o Chrome do sistema por subprocesso e o
   `sharp` do lockfile (dependência do `astro`, ADR-006 §1): nada novo em `package.json`. Não roda no CI
   nem no build, porque o raster muda com a versão do Chrome: o JPEG commitado é o artefato, e o
   `check_site.py` confere o resultado. Cor sai das `--color-*` de `src/styles/tokens.css`, lidas pelo
   script; Inter sai de `src/assets/fonts/inter-latin-wght.woff2`. Nenhum hex e nenhuma requisição de
   rede no modelo.
4. **Uma imagem por app serve pt e en.** Texto dentro da arte: só nome próprio ("GHF Software", nome do
   app) e `ghfsoftware.com` (*substituído pela Aprovação: a arte da GHF traz também "Kotlin · Flutter · Google Cloud · Firebase"*). Sem frase, slogan, preço nem "Desde 2004": texto traduzível exigiria duas
   versões (ADR-007). A captura é em português, e o `alt` en diz isso, como o hero já diz.
5. **Conteúdo.** Captura real sem edição (D26), moldura só em CSS (D33 b); a arte pode sangrar a parte
   de baixo da captura, não retocar. LottoExpert em tema claro (D35): `lottoexpert/hero.png` (*substituído pela Aprovação: `lottoexpert/bolao.png`*).
   TopoWalk: `topowalk/hero.png`. Pole Position: `poleposition/painel.png`. EclipseGo:
   `eclipsego_phone_screen.png` (460×1024, captura real), **nunca** `eclipsego_screenshot.png` (mockup de
   iPhone) (*substituído pela Aprovação: só ícone e nome, sem captura*). Nada é ampliado além do tamanho nativo. Ícones: `lottoexpert_favicon_v3.png`,
   `topo-walk.png`, `poleposition.png` e, no EclipseGo, `eclipse-go.png` (442×442, que já traz o nome
   escrito; `eclipse-go-favicon.png` tem 48 px). Marca: só o símbolo de `GHFSoftware.png` na janela do
   `Logo.astro` (x 189–478, y 94–216, até 289 px de largura); "since 1996" não aparece. A imagem da
   marca não mostra os apps (D33 c).
6. **`alt` sem texto novo (D25).** Landings: o `alt` da mesma captura que o dicionário já publica:
   `hero.alt` em LottoExpert, TopoWalk e Pole Position (`src/i18n/lottoexpert.ts:65,252`,
   `topowalk.ts:58,254`, `poleposition.ts:59,198`) e o do destaque 1 no EclipseGo
   (`eclipsego.ts:44,116`). Por referência, nunca copiado. Marca (home, legais, 404): chave nova em
   `src/i18n/ui.ts`, proposta "Logotipo da GHF Software" / "GHF Software logo", aprovada pelo usuário
   junto com as imagens.
7. **Tags.** `Base.astro`: `Og.imagem` e `Og.alt` andam juntos (o tipo obriga); sem `og`, marca + `alt` de
   `ui.ts`. `og:image:type` sai dos bytes (`dimensoes()` passa a devolver o tipo), nunca da extensão.
   `twitter:card` fica `summary_large_image`, agora verdadeiro. `PaginaHome.astro:26-28` perde o `og`
   (repete o padrão).
8. **JSON-LD não muda.** `image` segue o favicon (ADR-009 §2) e `logo` segue `GHFSoftware.png`.
   `src/i18n/apps.ts` e `Logo.astro` ficam fora.
9. **Sem ADR novo.** ADR-005 §7 previa as 1200×630; ADR-006 §2 cobre o lugar.

**Ler antes:** ADR-005 §7; ADR-006 §1-2; D16, D25, D26, D33 (b, c), D35; `src/layouts/Base.astro`;
`src/components/Logo.astro`; `tools/check_site.py` §14.

**Arquivos-alvo:**

- `tools/og/gerar.mjs` e `tools/og/modelo.html` (novos); `node tools/og/gerar.mjs [--saida <dir>]`, saída fora de `public/` (padrão: pasta temporária; só se copia para `public/assets/og/` depois da aprovação)
- `public/assets/og/{ghf,lottoexpert,topowalk,poleposition,eclipsego}-v1.jpg` (novos, depois da aprovação)
- `src/layouts/Base.astro`
- `src/components/paginas/Pagina{Home,LottoExpert,TopoWalk,PolePosition,EclipseGo}.astro` (só `og` e o comentário dele)
- `src/i18n/ui.ts` (alt da marca)
- `tools/check_site.py` (§14 e docstring)
- `docs/ARQUITETURA.md` e o bloco de comandos do `CLAUDE.md` (`site-docs`)

**Fora:** `public/assets/*.png`, `tools/contrato.sha256`, convite, `src/i18n/apps.ts`, `Logo.astro`, `package.json`.

**Passos:**

1. `site-ux` (DESENHAR): as 5 composições; margem de segurança de 60 px; legível em prévia de 360 px.
2. `tools/og/gerar.mjs --saida <dir>`: preenche o modelo, chama `google-chrome --headless=new --hide-scrollbars
   --force-device-scale-factor=1 --virtual-time-budget=5000 --window-size=1200,800 --screenshot=…` (a janela
   é maior que a arte porque o headless novo desconta a moldura da janela) e, com `sharp`, recorta 1200×630 e
   grava JPEG ≤ 307200 bytes, com q88, a qualidade das aprovadas (a maior que cabia dava 249–303 KB, no limite do WhatsApp), descendo só se não couber. Falha se uma imagem for ampliada, se faltar
   arquivo ou token, ou se o Chrome não existir.
3. **PARA.** Gerar fora de `public/` e mostrar as 5 ao usuário, com os dois `alt` da marca. Aprovação
   registrada aqui, imagem por imagem, antes de copiar e commitar em `public/assets/og/`.
4. `Base.astro` (`og:image:type`, `og:image:alt`, `twitter:image:alt`) e as 5 páginas.
5. `check_site.py` §14, toda página fora de `CONGELADAS` (a 404 inclusa): `og:image:width`/`height`
   presentes, iguais ao arquivo e exatamente 1200×630; arquivo ≤ 307200 bytes; `og:image:type` igual ao
   formato dos bytes (`image/jpeg` ou `image/png`) e extensão coerente com ele (`.jpg`/`.jpeg` ou `.png`),
   então JPEG com extensão `.png` reprova; `og:image:alt` uma vez e não vazio; `twitter:image:alt` igual a
   ele; `twitter:card` = `summary_large_image`; alt da tradução diferente do pt. A regra "os dois juntos ou
   nenhum" vira "os dois". O convite segue isento por `CONGELADAS` (a guarda dele é do WP-29), e os JPEG
   `.png` antigos de `public/assets/` não são lidos: a regra vale para o `og:image` em uso.
6. Prova de mutação (cada uma acusa e reverte): width 1024; imagem 1024×1024; arquivo > 307200 bytes;
   JPEG renomeado `.png`; type errado; `og:image:alt` vazio; `twitter:image:alt` diferente;
   `twitter:card` `summary`; alt en igual ao pt.
7. `/verify`; auditoria `site-qa` + `site-seo-perf` + `site-ux`.

**Critérios de aceite:**

- `file dist/assets/og/*.jpg`: 5 arquivos JPEG 1200x630; `stat -c %s` ≤ 307200 em cada.
- `python3 tools/check_site.py --raiz dist` verde e as 9 mutações do passo 6 acusam (saída no commit).
- `(cd dist && sha256sum --quiet -c ../tools/contrato.sha256)` sai 0; `git diff` vazio em
  `tools/contrato.sha256`, `package.json`, `package-lock.json`, `src/i18n/apps.ts` e `public/assets/*.png`.
- `og:image:alt`, `og:image:type` e `twitter:image:alt` em toda página de `dist/` fora de `CONGELADAS`.
- `grep -nE '#[0-9a-fA-F]{3,8}\b|https?://' tools/og/modelo.html` sem cor literal e sem recurso externo.
- html-validate e lychee verdes.
- Aprovação do usuário das 5 imagens registrada neste arquivo.

**Só no navegador** (usuário):

*Antes de publicar:* 1. cada uma das 5 imagens, em tamanho real e a 360 px de largura: sem dado pessoal, sem
"since 1996", sem promessa de prêmio (as capturas do LottoExpert mostram data e estimativa, que o
`check_site.py` não lê). 2. EclipseGo: a captura mostra o eclipse de 12/08/2026, que já passou, e ícones de
notificação na barra de status; aceitar ou fornecer outra.

*Depois do deploy único (D13):* 3. link da home, de uma landing pt, uma en e uma legal no WhatsApp: prévia
grande. 4. X ou LinkedIn: sem corte. 5. Convite: prévia igual à de antes (mockup congelado até o WP-29).

**Risco:** baixo. Nenhuma URL contratual muda. O que não volta: o cache de prévia da URL nova; a correção é `-v2`.

## Aprovação das imagens (usuário, 2026-11-29: "aprovo todas, pode seguir com as recomendadas")

Vistas numa página local com os rascunhos 1200×630.
- **GHF:** símbolo, "GHF Software" e "Kotlin · Flutter · Google Cloud · Firebase".
- **TopoWalk** (`topowalk/hero.png`) e **Pole Position** (`poleposition/painel.png`): como nos rascunhos.
- **LottoExpert:** opção B, captura do bolão (`lottoexpert/bolao.png`), no lugar da Home (estimativas de prêmio e datas que envelhecem).
- **EclipseGo:** opção B, só ícone e nome, sem captura (a única real mostra o eclipse de 12/08/2026, já passado).
- **`alt` da marca:** "Logotipo da GHF Software" / "GHF Software logo".
- Destinos dos achados que saem: os propostos pelo arquiteto (WP novo do logo pelo `/novo-wp`; 10b do WP-10; `nota`).
- **Em aberto:** a arte da prévia do convite (WP-29, D32 (3)); a resposta não a cobriu.

## Estado (2026-11-29)

Status `done` em 2026-11-30 (seção "Respostas de 2026-11-30"). **Mesclado** no PR #67 em `6af1a45` (2026-11-29, quatro commits:
1b5758d, 1b98746, 357f10e, 271c551); CI do #37 verde nesse commit (run 46341316906: plano, site com lychee, lighthouse). Onde a seção "Aprovação das imagens" diverge do veredito, ela prevalece
(texto só nome + `ghfsoftware.com` na GHF e sem "since 1996"; `lottoexpert/bolao.png` no LottoExpert; EclipseGo só ícone e
nome), e os itens do veredito estão anotados.

- **Implementação** (site-dev): `tools/og/`, `public/assets/og/*-v1.jpg`, `Base.astro`, as 5 páginas, `ui.ts`, `check_site.py` §14.
- **Imagens:** as 5 JPEG são idênticas pixel a pixel às aprovadas (diferença 0), q88, de 57761 a 88012 bytes. O agente principal
  trocou "maior qualidade que cabe" por q88 (a maior dava 249–303 KB, no limite do WhatsApp).
- **Verificação no 271c551:** build, `check_site.py` (28 páginas, 808 links), contrato byte a byte, html-validate e unittest verdes;
  `test:css` 21/21 e as mutações (lista na mensagem do 271c551) relatadas pelo site-dev, não repetidas por mim. Lighthouse "orçamento
  cumprido" no 357f10e, **não repetido** no 271c551. `lychee` não rodou (não instalado; o CI cobre).
- **Auditoria** (site-qa, site-seo-perf, site-ux): sem achado alto; correções no 271c551 (regra liga a imagem à página, JPEG
  íntegro, alt obrigatório). O relatório do seo-perf errou ao dizer que a home pt não tem `og:locale:alternate`: ela tem `en_US`; só a 404 não tem.
- **Pendente do usuário:** nenhum dos dois "ok" restou; respostas em 2026-11-30 na seção seguinte.
- **Pós-deploy único (D13), não verificado:** link da home, de uma landing pt, uma en e uma legal no WhatsApp (prévia grande); X ou
  LinkedIn sem corte; convite com a prévia inalterada. Só vira verificado com o relato do usuário.
- **Achados:** os que o veredito lista como "fecham" estão `resolvido` em `achados-novos.md` (a parte do convite de
  `OG-MOCKUP-JPEG-PESADO-01` segue no WP-29). As linhas do logo foram para o WP-35 (criado; D37 decidida em 2026-11-30: a2, b1, c1, d1).
  `LITERAIS-SEM-TOKEN-HOME-01` e `PRIV-NOME-ACESSIVEL-ORDEM-01` vão ao WP-10 (10b); `HOME-VER-TODAS-SEM-DESENHO-01`,
  `LEGAL-CALLOUT-SEM-HANDOFF-01` e `PUBLIC-OG-ANTIGAS-ORFAS-01` são `nota`. Destinos aceitos pelo usuário ("pode seguir com as recomendadas").
- **Impacto no WP-29:** a D32 (3) fica sem dono da arte do convite e `PaginaLottoExpert.astro:25` mudou; registrado como achado roteado ao WP-29.

## Respostas de 2026-11-30 (usuário, por questionário; sem motivos dados)

- **`alt` do EclipseGo aprovado:** "Ícone e nome do EclipseGo" / "EclipseGo icon and name" (`src/i18n/ui.ts:51,76`). Nada muda no código.
- **Mapa do TopoWalk: "Pode ficar"** (Rua Antônio de Queiroga, "…rio Ayrton Senna", rótulo cortado "resenha de livro…"). `topowalk-v1.jpg` continua; não há `topowalk-v2`.
- O item 2 de "Antes de publicar" (captura do EclipseGo) ficou sem objeto com a opção B (só ícone e nome).
- CI do push `2e42c98` (PR #68, D37 decidida): run 46438103563, `success`.

**Vista a 360 px (2026-11-30):** o agente abriu para o usuário a pasta `public/assets/og` e uma página local com as 5 imagens publicadas
a 360 px e a 1200 px. Pergunta: "As 5 imagens estão ok a 360 px?". Resposta literal: "ok aprovado". Fecha o item 1 de
"Antes de publicar" e o WP: `done`.

Os itens 3 a 5 (WhatsApp, X/LinkedIn, convite) são pós-deploy único e seguem **não verificados**; estão no checklist do
deploy único em `handoff.md` §3, como no WP-11 e no WP-21, e não seguram o `done`. Integrado, não publicado (D13).

Publicado em 2026-12-05 (PR #96, `develop → master`).
