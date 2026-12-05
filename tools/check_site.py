#!/usr/bin/env python3
"""Rede de segurança do site — roda no /verify e no CI do PR.

Só biblioteca padrão, de propósito. Confere o site publicado: `dist/`, saída do `npm run build`
(ADR-002). Sem `--raiz`, usa `dist/` e falha pedindo o build se ele não existir. A raiz do
repositório não é verificada como site: nenhuma página vem dela (desde a fatia 8 do WP-08). As
fontes (src/, public/) são lidas sempre da raiz do repositório. Falha com código 1 se encontrar
erro.

Checa:
  1. URLs contratuais (ADR-001) existem
  2. cada página tem <html lang>, <title>, meta description e og:image (sem og:image é erro desde o WP-11)
  3. href/src locais resolvem para arquivo existente; og:image em ghfsoftware.com resolve localmente;
     nenhum `<a>`, `<area>` ou `<form>` com `target="_blank"` sem o token `noopener` em `rel`, em
     qualquer página de `dist/` (lido por html.parser, não por regex)
  4. data da página legal, em cada língua dela no mapa (src/i18n/idiomas.json, ADR-007), bate com
     a da fonte — lida sempre da raiz do repositório; fonte ausente é erro. A fonte é o
     `lastUpdated` do front-matter do `.pt.md` de src/content/legal/, que tem de bater com a linha
     do corpo do `.pt.md`; cada tradução `.<código>.md` tem o mesmo `lastUpdated` (regra i) e a
     linha `**<rótulo da língua>**` com a mesma data (mês pelo nome da língua no mapa).
     Proveniência (ADR-004, ADR-010): front-matter só com `lastUpdated`, `origemCommit` e `pendente`; o
     `.pt.md` tem `origemCommit` de 40 hex e não tem `pendente` (tradução atrás do pt); a tradução
     feita pelo site não tem nem um nem outro, e a língua que `ORIGENS` declara (espelho do app, hoje
     o en do TopoWalk) tem o `origemCommit` do pt e não tem `pendente` (regra vii); `ORIGENS` de
     tools/sync_legal.py cobre exatamente LEGAL. Com o repositório do app presente
     (`$GHF_APPS_DIR` ou `--apps-dir`, padrão `..`): corpo do `.pt.md` e de cada língua espelhada
     igual byte a byte a `git show <origemCommit>:<caminho da língua>` (erro), commit inexistente no app (erro), commit fora de
     remoto (aviso), ref padrão com texto diferente (aviso). Sem o repositório (o CI, D15): um aviso
     por repositório, sem erro
  5. copy do LottoExpert respeita jogo responsável (mesma régua do PaywallCopyComplianceTest do app),
     no publicado (PAGINAS_LOTTO) e nas fontes Astro (FONTES_LOTTO); e a régua de publicidade do
     app 2.07.02 (COPY_PUBLICIDADE_LOTTO, WP-33: sem ROI, "especialista", conferência vendida como
     do plano pago…), sem acento e sem caixa, só na copy de produto: FONTES_PUBLICIDADE_LOTTO por
     linha, o HTML e o JSON-LD da Home e da landing (PAGINAS_PUBLICIDADE_LOTTO), nunca o texto legal;
     com a mesma leitura, a copy superada por versão do app (COPY_SUPERADA_LOTTO, WP-37: as capturas
     de teste do scanner, que a 2.08.00 tirou);
     e o plano pago do LottoExpert com um nome só, "Premium" (NOME_PLANO_PROIBIDO, WP-38, D38): "Pro"
     sensível a caixa não aparece em FONTE_NOME_PLANO (fora dos comentários `//`) nem no HTML e no
     JSON-LD da landing (PAGINAS_NOME_PLANO); a Home e as outras landings ficam fora ("TopoWalk Pro"
     é outro produto)
  6. .well-known/assetlinks.json é JSON válido com o package do LottoExpert
  7. toda página de PUBLICADAS existe em `dist/`; as chaves de `paginas` do mapa mais o convite são
     PUBLICADAS (regra xii); toda língua do mapa gerou a página (regra v); nada em `<código>/` para
     língua fora do mapa da página, e nunca `pt/` (regra vi); nenhum `.html` na raiz do
     repositório (não vai ao ar)
  8. hreflang (no laço do §14): um por língua da página no mapa mais `x-default` (en se houver,
     senão pt), recíprocos; página com uma língua só, ou fora do mapa, sem hreflang (regra viii);
     og:locale da língua da página e um og:locale:alternate por outra língua dela (regra ix)
  9. link interno de toda página vai à página de destino na língua da página; se o destino não a
     tem, en, senão pt (D23), com `hreflang` e `lang` do destino; o link marcado
     `data-troca-idioma="X"` (seletor, faixa e link do par no corpo da legal, WP-26) leva à mesma
     página na língua X, com `hreflang`/`lang` de X quando os tem
 10. dicionários de src/i18n/ com as mesmas chaves em todos os blocos de língua, cada bloco de
     língua do mapa, e ui.ts com um bloco por língua do mapa (regra xi)
 11. `dist/` não é mais antigo que as fontes (src/, public/, configs, package.json, fontes de
     LEGAL): sem isso, o check daria verde sobre um build velho
 12. página legal, em cada língua do mapa: um só `<h1`, um só rótulo de data da língua da página,
     nenhuma aspa tipográfica que o `.md` não tenha; link do corpo para o próprio site é caminho a
     partir da raiz (nunca `https://ghfsoftware.com/…`), sem `target`, e em `<código>/` aponta para
     a página na língua quando ela existe; nenhum link relativo para `.md` (o app cita o par do
     documento por nome de arquivo; o plugin linksInternosLegais reescreve os nomes que conhece); todo `href="#x"` da página tem `id="x"` nela; cada caixa
     de destaque de CAIXAS_LEGAIS (o seletor de global.css, ancorado em `secao-N`) cai no texto
     esperado ("Nota sobre"/"Note on", "Dado local"/"Local data", o item com o CVV 188), com o
     `data-doc` do documento no `.legal-corpo`; e cada tradução com a mesma contagem de `## `, `### `,
     linhas de tabela, itens de lista, links, crases (`code`) e `---` do `.pt.md`, a mesma
     sequência de níveis `##`/`###` (regra ii), cada `` `token` `` do pt o mesmo número de vezes
     (regra iii) e os SDKs de regras_i18n.SDKS que o pt cita (regra iv)
 13. public/ (copiado byte a byte para dist/, ADR-002 §3): primeiro nível é a lista fechada
     PUBLIC; nenhum `.html` além do convite; nenhum symlink; todo arquivo de public/ igual byte a
     byte ao de dist/.
     O Astro publica o arquivo de public/ no lugar da página gerada que colide com ele, com o build
     verde — sem esta guarda, uma cópia velha de página contratual iria ao ar calada; e o
     `.htmlvalidateignore` da raiz isenta do html-validate só o convite (congelado pelo sha256, D13),
     e `rules` do `.htmlvalidate.json` é exatamente `{"no-inline-style": "off"}`
 14. SEO técnico (WP-11, ADR-005). Toda página de `dist/` está em INDEXAVEIS (as do mapa, em cada língua),
     NOINDEX (a 404) ou CONGELADAS (o convite, o mesmo `.html` de tools/contrato.sha256, isento das
     regras e sem canonical, hreflang, JSON-LD nem meta robots). Fora de CONGELADAS: um só canonical, igual ao og:url e à URL da própria página
     (`/x.html`, `/`, `/en/`); hreflang como no §8; `noindex` (ou `none`) só e sempre nas NOINDEX; og:* e twitter:* completos; og:image
     é arquivo do site (nunca externo) e twitter:image é igual a ele; og:image:width e
     height presentes, iguais ao tamanho real do arquivo (cabeçalho PNG/JPEG lido aqui) e
     exatamente 1200×630 (WP-20); arquivo com no máximo OG_BYTES_MAX; og:image:type igual ao
     formato dos bytes, e a extensão coerente com ele; og:image:alt uma vez, não vazio e igual ao
     twitter:image:alt, e o da tradução diferente do pt; twitter:card = summary_large_image.
     og:image é o da página: `/assets/og/<app>-v<n>.jpg` na landing do app (OG_LANDINGS), em toda
     língua, e `/assets/og/ghf-v<n>.jpg` nas demais; caminho normalizado, sem og:image:url nem
     og:image:secure_url. JPEG inteiro (termina em EOI) e sem APP1 (Exif/XMP). Na landing com captura
     na arte (fora de OG_SEM_CAPTURA), og:image:alt é o `alt` de um `<img>` da própria página.
     `robots.txt` igual ao literal ROBOTS (nenhum `Disallow`), gerado por src/pages/robots.txt.ts;
     `sitemap.xml` (src/pages/sitemap.xml.ts) faz parse, seus `<loc>` são exatamente as URLs das
     INDEXAVEIS (sem repetir, cada uma existe em dist/) e cada `<url>` traz os mesmos três hreflang
     da página. JSON-LD: cada `<script type="application/ld+json">` faz `json.loads`; `Organization`
     só nas duas home, `MobileApplication` só nas 8 landings, nenhum nas demais; chaves exatamente
     as permitidas (sem `aggregateRating`, `review`, preço do Premium); `name` e
     `applicationCategory` os da landing (APP_DA_PAGINA, D17); `installUrl` com o mesmo
     `id` do botão da Play da página; o texto do JSON-LD (já decodificado) passa pela régua do §5.
     ADR-009 (regras_apps.confere_adr009): `MobileApplication.url` = canonical, `description` = meta
     description, `image` = SITE + `imagem` do app em apps.ts ou, sem ela, o `icone` (o arquivo existe
     e o menor lado, lido do cabeçalho do PNG ou JPEG, tem ≥ 112 px; `imagem` com `icone` ausente,
     sem cabeçalho legível ou já ≥ 112 é erro; a integridade do arquivo não é conferida), `offers` com
     `availability` InStock só se o app não é `indisponivel`; `Organization.description` = meta
     description, `foundingDate` = o ano de `since_2004` de src/i18n/home.ts (e ele aparece no corpo),
     `sameAs` = lista de https:// contida nos links do `<footer>`. `Organization.logo` é URL absoluta de
     arquivo do site, quadrado e com lado ≥ 112 px, lidos do cabeçalho do PNG ou JPEG (não a integridade).
     Título e descrição (WP-21): `<title>` (uma vez, lido com as entidades decodificadas) com no
     máximo TITLE_MAX caracteres e description com no máximo DESCRIPTION_MAX; og:title =
     twitter:title = `<title>` e og:description = twitter:description = description (uma fonte só
     por página); nas INDEXAVEIS, o `<title>` sem ` - ` e com a marca unida por ` — ` (termina em
     ` — GHF Software` ou começa com `GHF Software — `); cada tradução com `<title>` e description
     diferentes dos do pt. O convite (CONGELADAS) fica isento.
 15. Desempenho (WP-12, ADR-006), em toda página de `dist/` fora de CONGELADAS (o convite, D13):
     (a) fonte servida pelo site — nenhuma menção a `fonts.googleapis`/`fonts.gstatic`, e um
         `<link rel="preload" as="font">` para arquivo de `dist/`
     (b) ícone em SVG inline — nenhum recurso de outra origem (`<link href>`, `src`/`srcset` de
         `<script>`, `<img>`, `<source>`, `<iframe>`, `<video>`, `<audio>`, `<embed>`, `url()` de
         CSS inline; o Font Awesome vinha do cdnjs), nenhuma menção a `cdnjs` e nenhuma classe
         `fa-*`; todo `<svg>` com `aria-hidden="true"` ou `role="img"` com `<title>`/`aria-label`
     (c) imagem pelo astro:assets — toda `<img>` com `width` e `height`; nenhuma `<img>` ou
         `<source>` (src ou srcset, absoluto ou relativo à página) nem ícone (`rel` com `icon`)
         apontando para `assets/` da raiz (a cópia de public/ é para URL fixa: og:image, JSON-LD
         e convite); no máximo um `fetchpriority="high"` por página, nunca junto de `loading="lazy"`
 16. sem redirecionamento (ADR-007 §1, regra x): nenhum `location.replace`/`location.assign`/
     `location[.href|.pathname|.search|.hash] =`/`location[`/`navigation.navigate(` nem
     `<meta http-equiv="refresh">` em `.html` ou `.js` de `dist/`, fora do convite (CONGELADAS)
 17. acessibilidade estrutural (WP-22), em toda página de `dist/` fora de CONGELADAS (o Lighthouse
     só mede 9): (a) exatamente um `<main>`; (b) títulos sem salto de nível (`h(n)` → `h(n+2)` é
     erro); (c) `<a>`/`<button>` com `aria-label` e texto visível: as palavras do texto visível
     (sem o que é `aria-hidden`, `sr-only` ou `<svg>`) aparecem em sequência no `aria-label`,
     normalizados como o axe (NFKD, sem acento, sem o que está entre parênteses, minúsculas);
     (d) nenhum `href` com `hl=pt_BR` ou `locale=pt_BR` em página que não é pt; (e) global.css:
     todo `[data-doc=…]` é uma página de LEGAL, todo `[id='secao-…']` dela existe em cada língua,
     nenhum `[id^='secao-…']` nem `#secao-…`, e cada alvo de CAIXAS_LEGAIS tem o seletor dele
 18. CSS publicado sem os polyfills do Tailwind abaixo do piso (ADR-008 §7, SEM-POLYFILL-TESTE-01):
     existe CSS em `_astro/`, e nenhum `.css` de lá tem `@supports (color: color-mix(in lab…` nem
     `@layer properties { @supports (… margin-trim …` — se tiver, src/styles/sem-polyfill.mjs virou
     no-op (upgrade do Tailwind que mudou o formato); a fusão em si é provada por
     tools/test_sem_polyfill.mjs (`npm run test:css`)
 19. rodapé com as URLs legais de LEGAL (ADR-001; WP-10 fatia 2, que tirou a coluna "Transparência &
     Políticas" e pôs cada política na coluna do app): toda página de `dist/` fora de CONGELADAS
     tem `<footer>`, e cada `<footer>` tem um link para cada página de LEGAL na língua da página
     (`/en/…` nas páginas en; destino sem a língua cai na D23, como no §9)

 20. Home na partição D12 de hoje (D31; WP-10 fatia 10a): `src/i18n/apps.ts` lido por
     tools/regras_apps.py (parse fechado: `ORDEM_APPS` com exatamente as chaves de `apps`, campos
     obrigatórios, `atualizadoEm` AAAA-MM-DD válida e não futura); a partição recalculada com a data
     de hoje em UTC (`GHF_HOJE` só fora do CI, a guarda do build) e, em cada língua da Home, os
     `<article>` de `#portfolio` são exatamente o destaque na ordem de `ORDEM_APPS`, cada um com o
     botão da Play do `id` do app e o `<time datetime>` = `atualizadoEm`; o resto aparece em "Todos
     os apps" (a landing, ou a política se `indisponivel`), nunca como `<article>`. Partição de ontem
     batendo e a de hoje não: aviso (dist/ gerado antes da meia-noite UTC). App a 30 dias ou menos de
     sair do destaque: aviso
 21. `atualizadoEm` × tag do app (WP-10 fatia 10a): com o repositório do app presente (o de
     `ORIGENS` de tools/sync_legal.py; `$GHF_APPS_DIR` ou `--apps-dir`), a `tag` de apps.ts existe e
     a data do commit dela (`git log -1 --format=%cs`) é `atualizadoEm` (erro; tag ausente no clone
     é erro com a instrução `git -C <repo> fetch --tags`); tag `v*` mais nova no
     repositório é aviso. Sem o repositório (o CI): um aviso por repositório, sem erro
 22. nenhum arquivo sem consumidor em `_astro/` (WP-36, ADR-006): o nome de cada arquivo de lá, em
     qualquer subpasta, aparece num `.html`, `.css`, `.js`, `.xml` ou `.txt` de `dist/` fora de
     `_astro/`, ou num `.css` ou `.js` de `_astro/` já alcançado assim. Nome inteiro (com o hash),
     sem a pasta: não confere se a citação resolve, nem se o navegador a busca (comentário vale como
     citação). Nome montado em tempo de execução por JavaScript é acusado, e também nome com
     `(`, `)` ou `'`, que o bundler mantém e a regra parte. `.json`, `.svg` e `.webmanifest` não são
     lidos. Não olha public/

As regras de i18n (i)–(viii), (x)–(xii), a linha de data e o link `data-troca-idioma` são funções
puras de tools/regras_i18n.py, provadas por tools/test_regras_i18n.py (casos de
tools/fixtures/i18n/ e casos em linha). As do §20 e do §21 são de tools/regras_apps.py, provadas
por tools/test_regras_apps.py (casos de tools/fixtures/apps/).
"""
import glob
import json
import os
import posixpath
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from html import unescape as desescapa_html
from html.parser import HTMLParser
from urllib.parse import unquote

sys.dont_write_bytecode = True  # importar sync_legal não deixa tools/__pycache__ no repositório
from sync_legal import ORIGENS, RE_SHA, CHAVES, apps_dir_padrao, repo_presente, resolve, mostra, em_remoto, separa, git  # noqa: E402
import regras_i18n as i18n  # noqa: E402
import regras_apps  # noqa: E402

raiz = "dist"
if "--raiz" in sys.argv:
    raiz = sys.argv[sys.argv.index("--raiz") + 1]
APPS_DIR = apps_dir_padrao()
if "--apps-dir" in sys.argv:
    APPS_DIR = sys.argv[sys.argv.index("--apps-dir") + 1]
if not os.path.isdir(raiz):
    print(f"❌ {raiz}/ não existe — rode `npm run build` (o check confere o site gerado, não a raiz)")
    sys.exit(1)

# Raiz do repositório = pasta acima de tools/, independente do cwd. As fontes legais
# (src/content/legal/*.md) são lidas daqui: não são publicadas, e a data legal tem de ser
# conferida contra a fonte, não contra o que foi para o ar (ADR-002 §7).
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CONTRATUAIS = [
    ".well-known/assetlinks.json",
    "lottoexpert-privacy.html", "lottoexpert-terms.html",
    "topowalk-privacy.html", "topowalk-terms.html", "poleposition-privacy.html", "eclipsego-privacy.html",
    "eclipsego-terms.html", "poleposition-terms.html",
    "lotto-expert/sweepstake-invite/lottoexpert-invite.html",
]

# Tudo o que o site publica em pt — lista fixa, não derivada da raiz (que encolhe a cada fatia do
# WP-08 e deixaria página sumir calada). Página nova entra aqui no WP que a cria.
PUBLICADAS = [
    "index.html",
    "lottoexpert.html", "lottoexpert-privacy.html", "lottoexpert-terms.html",
    "topowalk.html", "topowalk-privacy.html", "topowalk-terms.html",
    "poleposition.html", "poleposition-privacy.html", "poleposition-terms.html",
    "eclipsego.html", "eclipsego-privacy.html", "eclipsego-terms.html",
    "lotto-expert/sweepstake-invite/lottoexpert-invite.html",
]

# Línguas de cada página: src/i18n/idiomas.json (ADR-007 §2), o mesmo mapa que o build lê. O
# convite fica fora (formato é do app, uma língua só, congelado). PUBLICADAS não é derivada do mapa:
# é a guarda de que apagar uma linha do JSON não tira a página do ar calada (regra xii, §7).
FORA_DO_MAPA = ["lotto-expert/sweepstake-invite/lottoexpert-invite.html"]
try:
    MAPA = i18n.carrega_mapa(os.path.join(REPO, "src", "i18n", "idiomas.json"))
except (OSError, ValueError) as e:
    print(f"❌ src/i18n/idiomas.json ilegível ({e}) — sem o mapa de línguas o check não sabe o que conferir")
    sys.exit(1)
erros_mapa = i18n.valida_mapa(MAPA)
if erros_mapa:
    print("❌ " + "\n❌ ".join(erros_mapa))
    sys.exit(1)
IDIOMAS = MAPA["idiomas"]
LINGUAS = MAPA["paginas"]  # caminho pt → línguas, a primeira é pt


def linguas_de(pagina):
    return LINGUAS.get(pagina, ["pt"])


def traducoes(pagina):
    return [l for l in linguas_de(pagina) if l != "pt"]


# página legal → markdown de origem no site (`.pt.md` de src/content/legal/, com front-matter
# `lastUpdated`; o `.en.md` é o mesmo nome com `.en.md`). A origem da origem é o repositório do app.
LEGAL = {
    "lottoexpert-privacy.html": "src/content/legal/lottoexpert-privacy.pt.md",
    "lottoexpert-terms.html": "src/content/legal/lottoexpert-terms.pt.md",
    "topowalk-privacy.html": "src/content/legal/topowalk-privacy.pt.md",
    "topowalk-terms.html": "src/content/legal/topowalk-terms.pt.md",
    "poleposition-privacy.html": "src/content/legal/poleposition-privacy.pt.md",
    "poleposition-terms.html": "src/content/legal/poleposition-terms.pt.md",
    "eclipsego-privacy.html": "src/content/legal/eclipsego-privacy.pt.md",
    "eclipsego-terms.html": "src/content/legal/eclipsego-terms.pt.md",
}

MESES_PT = {"janeiro": "January", "fevereiro": "February", "março": "March", "abril": "April",
         "maio": "May", "junho": "June", "julho": "July", "agosto": "August",
         "setembro": "September", "outubro": "October", "novembro": "November", "dezembro": "December"}
MESES = dict(MESES_PT, **{v.lower(): v for v in MESES_PT.values()})

# Jogo responsável: o app garante matemática provada, não chance. Termos novos entram aqui,
# nunca saem — a lista só cresce (como a do app).
COPY_PROIBIDA = [
    r"aumenta\w*\s+(a\s+|as\s+|sua\s+|suas\s+)?chance",
    r"maximiz",
    r"garant\w+\s+(de\s+|o\s+|seu\s+)?pr[êe]mio",
    r"increase\w*\s+(your\s+)?(odds|chances)",
    r"guarantee\w*\s+(a\s+|your\s+)?(prize|win)",
]
# Publicidade (WP-33, D36): a régua de compliance de publicidade do app 2.07.02, só na copy de
# produto. A lista só cresce, como a de cima. Origem: ../lotto-expert em c6ed3e9b,
# app/src/test/java/br/com/ghfsoftware/lottoexpert/ui/screens/AdScreensCopyComplianceTest.kt:606-612
# (TERMOS_TRECHO, TERMOS_PALAVRA `roi` e `sorte`, exceções "Dia de Sorte" e "Mês de Sorte") e
# ui/components/ConferenciaGratuitaCopyTest.kt (NOMES_ANTIGOS_DO_RESUMO; a conferência é de todos,
# não do plano pago), mais o equivalente em inglês. Ficam fora, por decisão: "lucro"/"profit" (D36 b1,
# ressalva de jogo responsável do fechamento), "retorno simulado" (D69 do app: só o painel reprova) e
# "algoritmo" (só nas saídas do app, D73). Comparação sem acento e sem caixa (normaliza_publicidade).
# Não lê o texto legal (src/content/legal/, src/i18n/legal.ts): o espelho do app diz "conferência
# automática" e "algoritmo", e o site não o redige.
COPY_PUBLICIDADE_LOTTO = [
    r"\broi\b",
    r"especialista", r"expert algorithm",
    r"apostador", r"bettor",
    r"fezinha",
    r"boa sorte", r"good luck",
    r"dezenas quentes", r"hot numbers",
    r"resumo da conferencia", r"resumo de acertos",
    r"jogar agora", r"qual sua aposta", r"divida a sorte",
    r"\bsorte\b",  # depois de apagar "dia de sorte" e "mes de sorte" (EXCECOES_SORTE)
    r"play now", r"what['’]?s your bet", r"share the luck",
    r"\bluck(y)?\b",  # o par en de `sorte`; o nome da loteria fica em português ("Dia de Sorte")
]
EXCECOES_SORTE = r"\b(dia|mes)[\s-]+de[\s-]+sorte\b"
# A conferência vendida como do plano pago, por frase (o texto partido em `.` e `;`; no HTML, cada
# bloco sem tags, publicidade_html): "Pro"/"Premium"/"plano pago", "confer…/check…" e "autom…" na
# mesma frase, em qualquer ordem; o plano pago que confere ("Premium confere", "No Pro, o app confere"); e a
# exclusividade falsa ("só no Pro", "only on Pro", "Pro-only", "exclusiva do Pro") em frase que fala
# da conferência. As formas são as `formasProibidas` do ConferenciaGratuitaCopyTest (c6ed3e9b),
# com "Pro" ao lado de "Premium" e o equivalente em inglês.
PUBLICIDADE_FRASE = [
    r"^(?=.*(\b(pro|premium)\b|plano\s+pago|paid\s+plan))(?=.*(confer|check))(?=.*autom)",
    r"\b(pro|premium)\s+(confere|checks)\b",
    r"\b(no|on)\s+(o\s+|the\s+)?(pro|premium)\s*,?\s*(o\s+app\s+confere|the\s+app\s+checks)",
    r"^(?=.*(confer|\bavis))(?=.*\b(so|apenas)\s+(o\s+|no\s+)?(pro|premium)\b)",
    r"^(?=.*confer)(?=.*exclusiv\w*\s+(do|no|para\s+o)\s+(plano\s+)?(pro|premium|pago)\b)",
    r"^(?=.*check)(?=.*(\bonly\s+(on\s+|in\s+|with\s+)?(pro|premium)\b|\b(pro|premium)[\s-]+(only|exclusive)\b"
    r"|\bexclusive\s+to\s+(pro|premium)\b))",
]
# "Conferência automática" como nome de benefício (célula da tabela, `nome` de item, título): o texto
# que começa com ela. `{INICIO}` é o que abre o nome em cada fonte (o lead, que a diz no meio da
# frase, passa).
PUBLICIDADE_NOME = r"{INICIO}(conferencia\s+automatica|automatic\s+(result\s+)?check)"
INICIO_FONTE = r"(\bnome\s*:\s*|[\[,]\s*)['\"`]\s*"  # `nome: '…'` e célula `['…', …]` dos .ts
INICIO_JSON = r"(:\s*|[\[,]\s*)\"\s*"
INICIO_BLOCO = r"^\s*"
# A linha da tabela de planos com "Manual" (ou "Não automática") no grátis e "Automátic…" no pago.
PUBLICIDADE_TABELA = (r"(confer|check|verification)\w*[^.;]{0,80}\b(manual(ly|mente)?|(nao|not)\s+autom\w*)\b"
                      r"[^.;]{0,80}autom")
# Copy superada por versão do app (WP-37): o que a landing dizia e o app deixou de fazer. Corre em
# publicidade_lotto, nas mesmas fontes e páginas. 2.08.00: o scanner é livre na Mega-Sena e na Lotofácil
# (FREE_SCAN_LOTTERY_IDS) e as capturas de teste acabaram.
COPY_SUPERADA_LOTTO = [r"\bcapturas?\s+de\s+teste\b", r"\btest\s+captures?\b", r"\b3\s+capturas\b"]
FONTES_PUBLICIDADE_LOTTO = ["src/i18n/home.ts", "src/components/Home.astro",
                            "src/i18n/lottoexpert.ts", "src/components/LottoExpert.astro",
                            "src/components/paginas/PaginaLottoExpert.astro",
                            "src/i18n/apps.ts"]  # mais FONTES_LANDING, abaixo


def normaliza_publicidade(texto):
    """Sem acento (NFKD sem as marcas combinantes) e em minúsculas."""
    return "".join(c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c)).lower()


def publicidade_lotto(texto, tabela=True, inicio=INICIO_FONTE):
    """(padrão, trecho) de cada termo de COPY_PUBLICIDADE_LOTTO, de PUBLICIDADE_FRASE (por frase),
    de PUBLICIDADE_NOME (com `inicio`) e, com `tabela`, de PUBLICIDADE_TABELA no texto. As exceções
    de `sorte` viram espaços do mesmo tamanho."""
    t = normaliza_publicidade(texto)
    t_sorte = re.sub(EXCECOES_SORTE, lambda m: " " * len(m.group(0)), t)
    padroes = COPY_PUBLICIDADE_LOTTO + [PUBLICIDADE_NOME.format(INICIO=inicio)]
    padroes += [PUBLICIDADE_TABELA] if tabela else []
    padroes += COPY_SUPERADA_LOTTO
    achados = []
    for padrao in padroes:
        for m in re.finditer(padrao, t_sorte):
            achados.append((padrao, re.sub(r"\s+", " ", t_sorte[max(0, m.start() - 40): m.end() + 40]).strip()))
    for frase in re.split(r"[.;]", t_sorte):
        for padrao in PUBLICIDADE_FRASE:
            if re.search(padrao, frase, re.S):
                achados.append((padrao, re.sub(r"\s+", " ", frase).strip()[:160]))
    return achados


# Tags que não quebram o bloco de texto: "No <strong>Pro</strong>, a conferência…" é uma frase só.
TAGS_INLINE = {"a", "abbr", "b", "bdi", "bdo", "cite", "code", "data", "dfn", "em", "i", "kbd", "mark",
               "q", "s", "samp", "small", "span", "strong", "sub", "sup", "time", "u", "var", "wbr"}
# Atributos com copy lida pelo usuário ou pela busca/compartilhamento (o <head>: description, og:*,
# twitter:*; o <title> é bloco).
ATRIBUTOS_COPY = r"\b(content|alt|title|aria-label|placeholder)\s*=\s*(\"[^\"]*\"|'[^']*')"


def publicidade_html(html):
    """(linha, texto, é_bloco) da copy do HTML: o texto de cada bloco, sem tags (as de TAGS_INLINE
    não partem o bloco), e o valor de cada atributo de ATRIBUTOS_COPY. <script>/<style> e
    comentários ficam fora (o JSON-LD é lido no §14)."""
    html = re.sub(r"<(script|style)\b.*?</\1>|<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"),
                  html, flags=re.S | re.I)
    unidades, partes, inicio, pos = [], [], None, 0

    def fecha():
        nonlocal partes, inicio
        texto = desescapa_html("".join(partes))
        if texto.strip():
            unidades.append((html.count("\n", 0, inicio) + 1, texto, True))
        partes, inicio = [], None

    for m in re.finditer(r"<(/?)([a-zA-Z][\w-]*)\b[^>]*>", html):
        if html[pos:m.start()]:
            inicio = pos if inicio is None else inicio
            partes.append(html[pos:m.start()])
        if m.group(2).lower() not in TAGS_INLINE:
            fecha()
        for a in re.finditer(ATRIBUTOS_COPY, m.group(0), re.I):
            valor = desescapa_html(a.group(2)[1:-1])
            if valor.strip():
                unidades.append((html.count("\n", 0, m.start()) + 1, valor, False))
        pos = m.end()
    if html[pos:]:
        inicio = pos if inicio is None else inicio
        partes.append(html[pos:])
    fecha()
    return unidades


PAGINAS_LOTTO = ["index.html", "lottoexpert.html", "lottoexpert-privacy.html", "lottoexpert-terms.html"]
PAGINAS_PUBLICIDADE_LOTTO = [i18n.arquivo(l, x) for x in ("index.html", "lottoexpert.html") for l in linguas_de(x)]
PAGINAS_LOTTO = ([i18n.arquivo(l, x) for x in PAGINAS_LOTTO for l in linguas_de(x)]
                 + ["lotto-expert/sweepstake-invite/lottoexpert-invite.html"])
# Nome do plano pago (WP-38, D38): "Premium", e o recurso é "Filtros Avançados"/"Advanced Filters"; "Pro"
# reprova sem exceção. Sensível a caixa: o selo "PRO" do app e a chave `etiqueta.pro` não são alvo. Só a
# copy da landing: a Home fica fora, porque fala também do TopoWalk Pro, que é outro produto.
# Sem `\b` de propósito: publicidade_html cola tags inline vizinhas ("01Pro"), e `\b` não casaria. Colado a
# letra minúscula depois ("Promensal") não casa: hoje não há caso no HTML, e a fonte acusaria.
NOME_PLANO_PROIBIDO = r"Pro(?![a-zà-ÿ])"
FONTE_NOME_PLANO = "src/i18n/lottoexpert.ts"
PAGINAS_NOME_PLANO = [i18n.arquivo(l, "lottoexpert.html") for l in linguas_de("lottoexpert.html")]
# Fontes das páginas do LottoExpert (src/): a régua roda sobre elas, lidas da raiz do repositório,
# sempre que o check roda — além do HTML gerado em dist/ (PAGINAS_LOTTO), que o check exige.
FONTES_LOTTO = ["src/i18n/home.ts", "src/components/Home.astro",
                "src/i18n/lottoexpert.ts", "src/components/LottoExpert.astro",
                "src/components/paginas/PaginaLottoExpert.astro",
                "src/i18n/legal.ts", "src/i18n/apps.ts"]
# Os componentes da landing (src/components/landing/) montam a página do LottoExpert; são os mesmos
# das outras landings, e o texto de cada app fica no dicionário dele, fora desta lista.
FONTES_LANDING = sorted(os.path.relpath(f, REPO).replace(os.sep, "/")
                        for f in glob.glob(os.path.join(REPO, "src", "components", "landing", "**", "*.astro"),
                                           recursive=True))
FONTES_LOTTO += FONTES_LANDING
FONTES_PUBLICIDADE_LOTTO += FONTES_LANDING
FONTES_LOTTO += [f"src/content/legal/{doc}.{l}.md" for doc in ("lottoexpert-privacy", "lottoexpert-terms")
                 for l in linguas_de(doc + ".html")]

erros, avisos = [], []


def ler(caminho):
    with open(caminho, encoding="utf-8") as f:
        return f.read()


def p(rel):
    return os.path.join(raiz, rel)


SITE = "https://ghfsoftware.com/"
SITE_HOST = re.compile(r"^https?://(www\.)?ghfsoftware\.com/", re.I)  # host do site em link do texto legal (§12)


def url_para_rel(url):
    """URL absoluta do site → arquivo publicado (`/` e `/en/` → `index.html`)."""
    if not url.startswith(SITE):
        return None
    rel = url[len(SITE):].split("#")[0].split("?")[0]
    if rel == "" or rel.endswith("/"):
        rel += "index.html"
    return rel


# ------------------------------------------------------------ 11: dist/ desatualizado
# O check confere o que o build gerou; dist/ mais velho que uma fonte é verde sobre um site que
# não é o do commit. Vale para `dist/` do repositório (padrão ou `--raiz dist`); no CI o build
# roda depois do checkout, então dist/ é sempre o mais novo. Diretórios contam (arquivo apagado
# muda o mtime do diretório).
def mais_novo(rels):
    """(mtime, caminho relativo) do arquivo ou diretório mais novo entre `rels` (recursivo)."""
    melhor = (0.0, "")
    for rel in rels:
        alvo = os.path.join(REPO, rel)
        if not os.path.exists(alvo):
            continue
        andar = os.walk(alvo) if os.path.isdir(alvo) else [(os.path.dirname(alvo), [], [os.path.basename(alvo)])]
        if os.path.isdir(alvo):
            melhor = max(melhor, (os.path.getmtime(alvo), rel))
        for pasta, dirs, arqs in andar:
            for nome in dirs + arqs:
                c = os.path.join(pasta, nome)
                melhor = max(melhor, (os.path.getmtime(c), os.path.relpath(c, REPO)))
    return melhor


if os.path.realpath(raiz) == os.path.realpath(os.path.join(REPO, "dist")):
    gerado = p("index.html")
    if not os.path.exists(gerado):
        erros.append(f"{raiz}/index.html ausente — rode `npm run build`")
    else:
        # src/ inclui o estilo: src/styles/ (global.css, tokens.css, sem-polyfill.mjs; ADR-008)
        fontes = (["src", "public", "astro.config.mjs", "package.json"]
                  + list(LEGAL.values())
                  + [md[: -len(".pt.md")] + f".{l}.md" for pg, md in LEGAL.items() for l in traducoes(pg)])
        t, novo = mais_novo(fontes)
        if t > os.path.getmtime(gerado):
            erros.append(f"dist/ mais antigo que as fontes ({novo}) — rode `npm run build`")

# ------------------------------------------------------------ 1: contratuais
for rel in CONTRATUAIS:
    if not os.path.exists(p(rel)):
        erros.append(f"URL contratual ausente (ADR-001): /{rel}")

# ------------------------------------------------------------ 2 e 3: páginas
paginas = sorted(glob.glob(p("**/*.html"), recursive=True))
# Link que abre outra aba sem `noopener` deixa a página aberta alcançar esta por `window.opener`
# (TARGET-BLANK-SEM-NOOPENER-01). Vale para todo `dist/`, com ou sem aspas no atributo.
# Lido por html.parser (não regex): atributo é atributo — `data-rel`, `title="rel=noopener"` e `>`
# dentro de aspas não enganam. Olha `a`, `area` e `form`; `rel` tem de ter o token `noopener`.
TAGS_COM_TARGET = ("a", "area", "form")


class SemNoopener(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.achados = []

    def handle_starttag(self, tag, attrs):
        if tag not in TAGS_COM_TARGET:
            return
        d = {k.lower(): (v or "") for k, v in attrs}
        if d.get("target", "").strip().lower() != "_blank":
            return
        if "noopener" not in d.get("rel", "").lower().split():
            self.achados.append(self.get_starttag_text() or f"<{tag}>")

    handle_startendtag = handle_starttag


n_links = 0
for caminho in paginas:
    html = ler(caminho)
    rel = os.path.relpath(caminho, raiz)
    base = os.path.dirname(caminho)
    if not re.search(r"<html[^>]*\blang=", html):
        erros.append(f"{rel}: <html> sem lang")
    if not re.search(r"<title>[^<]+</title>", html):
        erros.append(f"{rel}: sem <title>")
    if not re.search(r'<meta\s+name="description"\s+content="[^"]+"', html) and \
       not re.search(r'<meta\s+content="[^"]+"\s+name="description"', html):
        erros.append(f"{rel}: sem meta description")
    m = re.search(r'property="og:image"\s+content="([^"]+)"', html)
    if not m:
        erros.append(f"{rel}: sem og:image (toda página tem, inclusive legal e 404 — WP-11)")
    else:
        og = m.group(1)
        if og.startswith("https://ghfsoftware.com/"):
            alvo = og[len("https://ghfsoftware.com/"):]
            if not os.path.exists(p(alvo)):
                erros.append(f"{rel}: og:image aponta para /{alvo}, que não existe no repositório")
    for attr, alvo in re.findall(r'\b(href|src)="([^"#?]+)[^"]*"', html):
        if re.match(r"^(https?:|mailto:|tel:|javascript:|data:|//)", alvo) or alvo in ("", "/"):
            continue
        n_links += 1
        destino = os.path.join(raiz, alvo.lstrip("/")) if alvo.startswith("/") else os.path.join(base, alvo)
        destino = os.path.normpath(destino)
        if os.path.isdir(destino):
            destino = os.path.join(destino, "index.html")  # `/en/` publicado é `en/index.html`
        if not os.path.exists(destino):
            erros.append(f"{rel}: {attr}=\"{alvo}\" não resolve")
    # og:image em onerror e afins (o convite usa fallback por JS)
    for alvo in re.findall(r"https://ghfsoftware\.com/([A-Za-z0-9_./-]+\.(?:png|jpg|webp|svg))", html):
        if not os.path.exists(p(alvo)):
            erros.append(f"{rel}: referência a https://ghfsoftware.com/{alvo}, que não existe")
    leitor = SemNoopener()
    leitor.feed(html)
    leitor.close()
    for tag in leitor.achados:
        erros.append(f"{rel}: target=\"_blank\" sem rel=\"noopener\": {tag}")

# ------------------------------------------------------------ 4: datas legais
# Aceita "12 de Outubro de 2026" e "setembro de 2026" (sem dia). A comparação é
# por (dia, mês, ano) normalizados; dia ausente é "".
RE_PT = r"(?:(\d{1,2}) de )?(\w+) de (\d{4})"
RE_EN = r"(\w+)(?: (\d{1,2}),)? (\d{4})"


def pt(m):
    return (m[0] or "", m[1].lower(), m[2])


def sem_tags(html):
    """Texto da página sem marcação: o markdown renderiza `<strong>Última atualização:</strong> 13
    de …`, que a regex sobre o HTML cru não casaria."""
    texto = re.sub(r"<(script|style)\b.*?</\1>", " ", html, flags=re.S | re.I)
    texto = re.sub(r"<[^>]+>", " ", texto)
    return re.sub(r"\s+", " ", texto)


def datas_em(html, padrao):
    """União das datas achadas no texto sem tags (`<strong>Última atualização:</strong> …`) e no
    HTML cru (atributos como `<meta content="Última atualização: …">`). Nenhuma das duas buscas
    sozinha cobre tudo."""
    achadas = re.findall(padrao, sem_tags(html)) + re.findall(padrao, html)
    return list(dict.fromkeys(achadas))


MESES_NUM = list(MESES_PT)  # "janeiro" … "dezembro", na ordem


def ler_md(caminho):
    """Texto de um .md legal sem tradução de newline (open em modo texto converte CRLF em LF e
    esconderia o front-matter em CRLF que separa(), em bytes, não reconhece)."""
    with open(caminho, "rb") as f:
        return f.read().decode("utf-8")


def front_matter(md, texto):
    """(lastUpdated como (dia, mês pt, ano), corpo) de um .md de src/content/legal/; None se o
    front-matter ou o `lastUpdated: "AAAA-MM[-DD]"` faltar (erro registrado)."""
    m = re.match(r"---\n(.*?)\n---\n", texto, re.S)
    if not m:
        erros.append(f"{md}: sem front-matter (`---` / `lastUpdated: \"AAAA-MM-DD\"` / `---`) no topo")
        return None, texto
    corpo = texto[m.end():]
    lu = re.search(r'^lastUpdated:\s*"(\d{4})-(\d{2})(?:-(\d{2}))?"\s*$', m.group(1), re.M)
    if not lu or not 1 <= int(lu.group(2)) <= 12:
        erros.append(f"{md}: front-matter sem `lastUpdated: \"AAAA-MM\"` ou `\"AAAA-MM-DD\"` válido")
        return None, corpo
    ano, mes, dia = lu.groups()
    return (str(int(dia)) if dia else "", MESES_NUM[int(mes) - 1], ano), corpo


def txt(d):
    return " de ".join(x for x in d if x)


for pagina, md in LEGAL.items():
    fonte = os.path.join(REPO, md)
    if not os.path.exists(fonte):
        erros.append(f"{md}: fonte legal ausente no repositório — a data de {pagina} não tem com o que comparar")
        continue
    ref_fm, texto = front_matter(md, ler_md(fonte))
    if ref_fm is None:
        continue
    # Campo da origem não preenchido (ex.: "‹preencher: nome completo›", "‹fill in: city/state›"):
    # o texto legal não pode ir ao ar assim. A correção é no repositório do app (WP-26, decisão do
    # usuário em 2026-11-25). Vale para o pt e para toda língua do documento.
    for lang_md in ["pt"] + list(traducoes(pagina)):
        md_m = md if lang_md == "pt" else md[: -len(".pt.md")] + f".{lang_md}.md"
        if os.path.exists(os.path.join(REPO, md_m)):
            for n, linha in enumerate(ler_md(os.path.join(REPO, md_m)).splitlines(), 1):
                for marca in re.findall(r"‹\s*(?:preencher|fill in)[^›]*›", linha, re.I):
                    erros.append(f"{md_m}:{n}: campo não preenchido na origem {marca!r} — preencher no app e rodar /legal de novo")
    m = re.search(r"\*\*Última atualização:\*\*\s*" + RE_PT, texto)
    if not m:
        erros.append(f"{md}: sem linha `**Última atualização:** [D de ]Mês de AAAA`")
        continue
    ref = pt(m.groups())
    ref = (str(int(ref[0])) if ref[0] else "", ref[1], ref[2])
    if ref != ref_fm:
        erros.append(f"{md}: front-matter `lastUpdated` ({txt(ref_fm)}) ≠ linha `**Última atualização:**` do corpo ({txt(ref)})")
        continue
    ano_ref, mes_ref = ref[2], MESES_NUM.index(ref[1]) + 1
    # Traduções (regra i e linha de data no rótulo da língua, mês pelo nome do mapa)
    for lang in traducoes(pagina):
        md_l = md[: -len(".pt.md")] + f".{lang}.md"
        if not os.path.exists(os.path.join(REPO, md_l)):
            erros.append(f"{md_l}: tradução ausente ({pagina} tem `{lang}` no mapa)")
            continue
        _, corpo_l = front_matter(md_l, ler_md(os.path.join(REPO, md_l)))
        erros.extend(i18n.regra_linha_data(md_l, corpo_l, IDIOMAS[lang]["rotuloData"], IDIOMAS[lang]["meses"],
                                           ano_ref, mes_ref, ref[0]))
    ref_txt = " de ".join(x for x in ref if x)
    # Cada página da língua do mapa: a data de toda língua que aparecer bate; a da página é obrigatória.
    for lang in linguas_de(pagina):
        alvo = i18n.arquivo(lang, pagina)
        if not os.path.exists(p(alvo)):
            continue  # ausência já é erro no §1 (pt) ou no §7 (regra v)
        html = ler(p(alvo))
        for outra, dados in IDIOMAS.items():
            # texto sem tags e HTML cru (atributo `content="…"`); trecho com marcação é descartado
            frags = list(dict.fromkeys(i18n.fragmentos_data(sem_tags(html), dados["rotuloData"])
                                       + i18n.fragmentos_data(html, dados["rotuloData"])))
            for frag in frags:
                if not i18n.confere_data(frag, dados["meses"], ano_ref, mes_ref, ref[0]):
                    erros.append(f"{alvo}: data {outra} `{frag.strip()}` ≠ {md} `{ref_txt}`")
            if outra == lang and not frags:
                erros.append(f"{alvo}: nenhuma `{dados['rotuloData']}` encontrada")

# Proveniência (ADR-004). Sempre (inclusive no CI): formato do front-matter, origemCommit no pt,
# `pendente` como erro e nada disso na tradução (regra vii), a mesma data em todas (regra i),
# ORIGENS = LEGAL. Com o repositório do app presente:
# o corpo do pt é o `git show` do commit registrado, byte a byte (lido em binário: CRLF, BOM e
# newline final contam).
docs_legal = {os.path.basename(md)[: -len(".pt.md")] for md in LEGAL.values()}
if set(ORIGENS) != docs_legal:
    erros.append(f"ORIGENS de tools/sync_legal.py ≠ LEGAL do check_site.py: só em ORIGENS "
                 f"{sorted(set(ORIGENS) - docs_legal)}, só em LEGAL {sorted(docs_legal - set(ORIGENS))}")
for doc, (_, caminhos, _) in sorted(ORIGENS.items()):
    if "pt" not in caminhos:
        erros.append(f"ORIGENS[{doc!r}] sem o caminho do pt — a origem é sempre o pt (ADR-004, ADR-010)")
    for l in sorted(set(caminhos) - set(linguas_de(doc + ".html"))):
        erros.append(f"ORIGENS[{doc!r}] declara `{l}`, que {doc}.html não tem em src/i18n/idiomas.json — espelho sem página")
ausentes = set()
for md in LEGAL.values():
    doc = os.path.basename(md)[: -len(".pt.md")]
    pagina = os.path.basename(md)[: -len(".pt.md")] + ".html"
    fms = {}
    for lang in linguas_de(pagina):
        lado = md[: -len(".pt.md")] + f".{lang}.md"
        if not os.path.exists(os.path.join(REPO, lado)):
            continue  # ausência já é erro acima
        with open(os.path.join(REPO, lado), "rb") as f:
            fm, chaves, corpo_b = separa(f.read())
        if fm is None:
            erros.append(f"{lado}: front-matter fora do formato `---\\n…\\n---\\n` em LF — rode tools/sync_legal.py")
            continue
        fms[lang] = fm
        estranhas = [k for k in chaves if k not in CHAVES or fm[k] is None]
        if estranhas or len(chaves) != len(set(chaves)):
            erros.append(f"{lado}: front-matter com chave fora de {{{', '.join(CHAVES)}}}, sem aspas ou repetida: {chaves}")
        # pt e cada língua espelhada do app (ADR-010 §5): corpo igual ao `git show` do commit. A
        # língua traduzida pelo site não tem origem a comparar.
        if doc not in ORIGENS:
            continue  # já é erro (ORIGENS ≠ LEGAL)
        repo, caminhos, ref_padrao = ORIGENS[doc]
        if lang not in caminhos:
            continue
        caminho = caminhos[lang]
        sha = fm.get("origemCommit")
        if not sha or not RE_SHA.match(sha):
            if lang == "pt":
                erros.append(f"{lado}: front-matter sem `origemCommit: \"<sha de 40 hex minúsculos>\"` — rode tools/sync_legal.py")
            continue  # na língua espelhada, a regra vii (regra_front_matter) acusa
        repo_dir = os.path.join(APPS_DIR, repo)
        if not repo_presente(APPS_DIR, repo):
            if repo not in ausentes:
                ausentes.add(repo)
                avisos.append(f"{repo}: origem ausente ({repo_dir}) — comparação de texto pulada")
            continue
        if resolve(repo_dir, sha) is None:
            erros.append(f"{lado}: origemCommit {sha[:7]} não existe em {repo} — `git fetch` no app ou origemCommit inventado")
            continue
        origem = mostra(repo_dir, sha, caminho)
        if origem != corpo_b:
            erros.append(f"{lado}: {lang} ≠ {repo}@{sha[:7]}:{caminho} — texto editado à mão? rode sync_legal")
            continue
        if not em_remoto(repo_dir, sha):
            avisos.append(f"{lado}: origemCommit {sha[:7]} não está em nenhum remoto de {repo} — texto publicado de commit que só existe na sua máquina")
        sha_ref = resolve(repo_dir, ref_padrao)
        if sha_ref is None:
            avisos.append(f"{lado}: ref padrão `{ref_padrao}` não existe em {repo}")
        elif mostra(repo_dir, sha_ref, caminho) != corpo_b:
            app = doc.rsplit("-", 1)[0]
            avisos.append(f"{lado}: {repo}@{ref_padrao} ({sha_ref[:7]}) — texto da ref padrão ≠ origemCommit — "
                          f"`python3 tools/sync_legal.py {app} --check` diz se é atraso ou divergência")
    if "pt" in fms:
        erros.extend(i18n.regra_datas(doc, {l: fm.get("lastUpdated") for l, fm in fms.items()}))
        erros.extend(i18n.regra_front_matter(doc, fms, [l for l in ORIGENS.get(doc, ("", {}))[1] if l != "pt"]))

# ------------------------------------------------------------ 5: copy
if not FONTES_LANDING:
    erros.append("src/components/landing/**/*.astro: nenhum arquivo — a régua de copy do LottoExpert não lê a"
                 " landing; atualize FONTES_LANDING")
for rel, caminho in [(r, p(r)) for r in PAGINAS_LOTTO] + [(r, os.path.join(REPO, r)) for r in FONTES_LOTTO]:
    if not os.path.exists(caminho):
        if rel in FONTES_LOTTO:
            erros.append(f"{rel}: fonte do LottoExpert em FONTES_LOTTO ausente — atualize a lista")
        continue
    texto = ler(caminho)
    for n, linha in enumerate(texto.splitlines(), 1):
        for padrao in COPY_PROIBIDA:
            for m in re.finditer(padrao, linha, re.I):
                # Trecho em volta do match: em dist/ a página sai minificada numa linha só.
                trecho = re.sub(r"\s+", " ", linha[max(0, m.start() - 40): m.end() + 40]).strip()
                erros.append(f"{rel}:{n}: copy fere jogo responsável (`{padrao}`): …{trecho}…")

# Publicidade (COPY_PUBLICIDADE_LOTTO): fontes por linha; no HTML da Home e da landing, cada bloco
# de texto sem tags e cada atributo de copy (publicidade_html; o JSON-LD é lido no §14), e cada <tr>
# sem tags (PUBLICIDADE_TABELA).
for rel in FONTES_PUBLICIDADE_LOTTO:
    caminho = os.path.join(REPO, rel)
    if not os.path.exists(caminho):
        erros.append(f"{rel}: fonte do LottoExpert em FONTES_PUBLICIDADE_LOTTO ausente — atualize a lista")
        continue
    for n, linha in enumerate(ler(caminho).splitlines(), 1):
        for padrao, trecho in publicidade_lotto(linha):
            erros.append(f"{rel}:{n}: copy fere a régua de publicidade do app (`{padrao}`): …{trecho}…")
for rel in PAGINAS_PUBLICIDADE_LOTTO:
    if not os.path.exists(p(rel)):
        continue  # o §7 já acusa a página ausente
    html = re.sub(r"<(script|style)\b.*?</\1>", lambda m: "\n" * m.group(0).count("\n"), ler(p(rel)), flags=re.S | re.I)
    for n, texto, bloco in publicidade_html(html):
        for padrao, trecho in publicidade_lotto(texto, tabela=False, inicio=INICIO_BLOCO if bloco else r"(?!)"):
            erros.append(f"{rel}:{n}: copy fere a régua de publicidade do app (`{padrao}`): …{trecho}…")
    for m in re.finditer(r"<tr\b.*?</tr>", html, re.S | re.I):
        n = html.count("\n", 0, m.start()) + 1
        if re.search(PUBLICIDADE_TABELA, normaliza_publicidade(sem_tags(m.group(0)))):
            erros.append(f"{rel}:{n}: copy fere a régua de publicidade do app (`{PUBLICIDADE_TABELA}`): "
                         f"…{sem_tags(m.group(0)).strip()[:160]}…")

# Nome do plano pago (NOME_PLANO_PROIBIDO, D38): a fonte por linha, fora das linhas de comentário; o HTML
# da landing por unidade de copy (publicidade_html; o JSON-LD é lido no §14). Um erro por linha ou unidade.
unidades_plano = []
if os.path.exists(os.path.join(REPO, FONTE_NOME_PLANO)):
    unidades_plano += [(FONTE_NOME_PLANO, n, linha) for n, linha in
                       enumerate(ler(os.path.join(REPO, FONTE_NOME_PLANO)).splitlines(), 1)
                       if not linha.lstrip().startswith("//")]
else:
    erros.append(f"{FONTE_NOME_PLANO}: fonte do LottoExpert em FONTE_NOME_PLANO ausente — atualize a constante")
for rel in PAGINAS_NOME_PLANO:
    if os.path.exists(p(rel)):  # o §7 já acusa a página ausente
        unidades_plano += [(rel, n, texto) for n, texto, _ in publicidade_html(ler(p(rel)))]
for rel, n, texto in unidades_plano:
    m = re.search(NOME_PLANO_PROIBIDO, texto)
    if m:
        trecho = re.sub(r"\s+", " ", texto[max(0, m.start() - 40): m.end() + 40]).strip()
        erros.append(f"{rel}:{n}: o plano pago do LottoExpert é \"Premium\" (D38; `{NOME_PLANO_PROIBIDO}`): …{trecho}…")

# ------------------------------------------------------------ 6: assetlinks
try:
    al = json.loads(ler(p(".well-known/assetlinks.json")))
    pacotes = {e.get("target", {}).get("package_name") for e in al}
    if "br.com.ghfsoftware.lottoexpert" not in pacotes:
        erros.append("assetlinks.json: sem br.com.ghfsoftware.lottoexpert")
except Exception as e:  # noqa: BLE001
    erros.append(f"assetlinks.json inválido: {e}")

# ------------------------------------------------------------ 7: nada fica para trás
# Lista fixa (PUBLICADAS), não o glob da raiz nem o mapa: página que não chega ao publicado sai do
# ar sem nenhum outro check perceber (os links não a citam). O mapa tem de bater com ela (regra
# xii); toda língua do mapa gerou a página (v); nenhuma pasta de língua fora do mapa, nem `pt/` (vi).
erros.extend(i18n.regra_guarda(MAPA, PUBLICADAS, FORA_DO_MAPA))
for rel in PUBLICADAS:
    if not os.path.exists(p(rel)):
        erros.append(f"página publicada ausente em {raiz} — falta em src/pages/?: {rel}")
arquivos_dist = set()
for pasta, _, arqs in os.walk(raiz):
    for nome in arqs:
        arquivos_dist.add(os.path.relpath(os.path.join(pasta, nome), raiz).replace(os.sep, "/"))
erros.extend(i18n.regra_arquivos_gerados(MAPA, arquivos_dist))
erros.extend(i18n.regra_linguas_fora_do_mapa(MAPA, arquivos_dist))
# Página .html na raiz do repositório não vai ao ar (o Astro publica src/pages/ e public/): página
# nasce em src/pages/.
for c in sorted(glob.glob(os.path.join(REPO, "*.html"))):
    erros.append(f"{os.path.basename(c)} na raiz do repositório — não vai ao ar; página nasce em src/pages/")

# ------------------------------------------------------------ 8: hreflang
# Regras viii e ix: rodam no laço do §14, que já lê o <head> de cada página.

# ------------------------------------------------------------ 9: a língua aponta para a língua
# Link interno de qualquer página vai à página de destino na língua dela; se o destino não existe
# nessa língua, en, senão pt (D23), com `hreflang`/`lang` do destino (regras_i18n.regra_link). O
# link marcado `data-troca-idioma="X"` (seletor, faixa e link do par no corpo da legal, WP-26) tem
# a regra dele: a mesma página em X.
for caminho in paginas:
    rel = os.path.relpath(caminho, raiz).replace(os.sep, "/")
    base = os.path.dirname(caminho)
    for tag in re.findall(r"<a\b[^>]*>", ler(caminho), re.I):
        href = re.search(r'\shref="([^"#?]*)[^"]*"', tag)
        if not href:
            continue
        alvo = href.group(1)
        if alvo.startswith(SITE):
            alvo = "/" + alvo[len(SITE):]
        if re.match(r"^(https?:|mailto:|tel:|javascript:|data:|//)", alvo) or alvo == "":
            continue
        destino = os.path.join(raiz, alvo.lstrip("/")) if alvo.startswith("/") else os.path.join(base, alvo)
        destino = os.path.relpath(os.path.normpath(destino), raiz).replace(os.sep, "/")
        if destino == ".":
            destino = "index.html"
        elif alvo.endswith("/"):
            destino += "/index.html"
        erros.extend(i18n.regra_link(MAPA, rel, href.group(1), destino, tag))

# ------------------------------------------------------------ 10: dicionários
# O `satisfies` dos dicionários em src/i18n/ aceita bloco com chaves a menos e o build não roda
# checagem de tipos: chave só em pt sairia vazia na tradução sem erro. Lido do repositório, como §5.
for ts in sorted(glob.glob(os.path.join(REPO, "src/i18n/*.ts"))):
    nome = os.path.relpath(ts, REPO)
    erros.extend(i18n.regra_dicionario(nome, ler(ts), MAPA, eh_ui=os.path.basename(ts) == "ui.ts"))

# ------------------------------------------------------------ 12: página legal
# O que o plugin omiteCabecalhoLegal e o `smartPunctuation: false` do astro.config.mjs garantem,
# provado no publicado: título e data aparecem uma vez (no hero), as aspas são as do .md do app; e
# cada tradução tem a mesma estrutura do .pt.md (seção, tabela, token ou SDK perdido na tradução).
TIPOGRAFICAS = "“”‘’"
VAZIOS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
# Caixas de destaque do corpo legal (WP-10 fatia 3): o seletor de src/styles/global.css (bloco "Texto
# legal") ancora no `id` da seção e conta irmãos (`[id='secao-2'] + p + ul + p`), porque o .md não
# distingue a nota pela estrutura. Se o .md do app mudar, a caixa cai em outro parágrafo calada; aqui
# cada alvo tem de começar pelo texto esperado. Mesma tabela que o CSS: documento → (id, sequência
# de irmãos depois do título, índices dos alvos na sequência, padrão do texto do alvo; `li:last`
# = último item da lista daquele índice).
CAIXAS_LEGAIS = {
    "lottoexpert-privacy": [
        ("secao-2", ["p", "ul", "p", "p", "p", "p"], [2, 3, 4, 5], r"^(Nota sobre|Note on)\b"),
        ("secao-9-2", ["p", "ul", "p", "p"], [3], r"^(Dado local|Local data)\b"),
    ],
    "lottoexpert-terms": [
        ("secao-3", ["ul"], ["li:last", 0], r"\b188\b"),
    ],
}


def seletores_caixas(doc):
    """(descrição, seletor normalizado a partir do título) de cada alvo das caixas de `doc`."""
    for id_, seq, alvos, _ in CAIXAS_LEGAIS[doc]:
        ultimo = alvos[0] == "li:last"
        for i in alvos[1:] if ultimo else alvos:
            irmaos = seq[: i + 1]
            sufixo = " > li:last-child" if ultimo else ""
            yield (f"[data-doc='{doc}'] [id='{id_}'] + {' + '.join(irmaos)}{sufixo}",
                   f"[id={id_}]+{'+'.join(irmaos)}{sufixo.replace(' ', '')}")


class FilhosCorpo(HTMLParser):
    """Filhos diretos do `.legal-corpo`: (tag, id, texto, textos dos `li` diretos de uma lista)."""

    def __init__(self):
        super().__init__()
        self.pilha = []
        self.filhos = []
        self.dentro = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if not self.dentro:
            if tag == "div" and "legal-corpo" in (a.get("class") or "").split():
                self.dentro = True
                self.doc = a.get("data-doc")
            return
        if tag in VAZIOS:
            return
        if len(self.pilha) == 0:
            self.filhos.append({"tag": tag, "id": a.get("id"), "texto": "", "li": []})
        elif len(self.pilha) == 1 and tag == "li" and self.filhos[-1]["tag"] in ("ul", "ol"):
            self.filhos[-1]["li"].append("")
        self.pilha.append(tag)

    def handle_endtag(self, tag):
        if not self.dentro or tag in VAZIOS:
            return
        if not self.pilha:
            self.dentro = False  # fim do .legal-corpo
            return
        while self.pilha and self.pilha.pop() != tag:
            pass

    def handle_data(self, data):
        if self.dentro and self.pilha:
            self.filhos[-1]["texto"] += data
            if len(self.pilha) >= 2 and self.pilha[1] == "li" and self.filhos[-1]["li"]:
                self.filhos[-1]["li"][-1] += data


def caixas_legais(alvo, pagina, corpo_html):
    """Erros das caixas de destaque de CAIXAS_LEGAIS numa página legal (`corpo_html` a partir do
    `<div class="legal-corpo"…>`)."""
    doc = pagina[: -len(".html")]
    regras = CAIXAS_LEGAIS.get(doc)
    if not regras:
        return []
    fc = FilhosCorpo()
    fc.feed(corpo_html)
    out = []
    if getattr(fc, "doc", None) != doc:
        out.append(f"{alvo}: `.legal-corpo` sem `data-doc=\"{doc}\"` — as caixas de destaque de global.css não se aplicam")
    for id_, seq, alvos, padrao in regras:
        pos = next((i for i, f in enumerate(fc.filhos) if f["id"] == id_), None)
        if pos is None:
            out.append(f"{alvo}: caixa de destaque ancorada em #{id_}, que não existe no corpo")
            continue
        irmaos = fc.filhos[pos + 1 : pos + 1 + len(seq)]
        if [f["tag"] for f in irmaos] != seq:
            out.append(f"{alvo}: depois de #{id_} vêm {[f['tag'] for f in irmaos]}, o seletor da caixa espera {seq} — o .md mudou de estrutura")
            continue
        if alvos and alvos[0] == "li:last":
            lis = irmaos[alvos[1]]["li"]
            textos = [lis[-1] if lis else ""]
        else:
            textos = [irmaos[i]["texto"] for i in alvos]
        for t in textos:
            t = re.sub(r"\s+", " ", t).strip()
            if not re.search(padrao, t):
                out.append(f"{alvo}: caixa de destaque depois de #{id_} cai em \"{t[:60]}…\", que não casa com /{padrao}/ — o .md mudou e a caixa marcaria outro texto")
    return out


class Ancoras(HTMLParser):
    """`id` da página e `href="#x"` (âncora na própria página)."""

    def __init__(self):
        super().__init__()
        self.ids = set()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "a" and (a.get("href") or "").startswith("#") and len(a["href"]) > 1:
            self.hrefs.append(a["href"][1:])
for pagina, md in LEGAL.items():
    base_md = md[: -len(".pt.md")]
    fontes_md = {lang: os.path.join(REPO, f"{base_md}.{lang}.md") for lang in linguas_de(pagina)}
    if not all(os.path.exists(f) for f in fontes_md.values()):
        continue  # ausência já é erro no §4
    texto_md = {lang: ler(f) for lang, f in fontes_md.items()}
    for lang in linguas_de(pagina):
        alvo = i18n.arquivo(lang, pagina)
        if not os.path.exists(p(alvo)):
            continue  # ausência já é erro no §1/§4/§7
        html = ler(p(alvo))
        n_h1 = len(re.findall(r"<h1\b", html, re.I))
        if n_h1 != 1:
            erros.append(f"{alvo}: {n_h1} `<h1` (esperado 1 — o `# título` do .md não pode sair no corpo)")
        # o rótulo com dois-pontos: o texto pode citar a data pelo nome (TopoWalk, seção 12: `A data
        # de "Última atualização" no topo…`)
        rotulo = IDIOMAS[lang]["rotuloData"]
        n_rot = sem_tags(html).count(rotulo)
        if n_rot != 1:
            erros.append(f"{alvo}: {n_rot} rótulo(s) `{rotulo}` no texto (esperado 1 — a linha de data do .md não pode sair no corpo)")
        for ch in TIPOGRAFICAS:
            if html.count(ch) > texto_md[lang].count(ch):
                erros.append(f"{alvo}: aspa tipográfica `{ch}` ({html.count(ch)}×) além das de {base_md}.{lang}.md "
                             f"({texto_md[lang].count(ch)}×) — smartPunctuation ligado?")
        # Link do corpo para o próprio site (o `.md` do app escreve `https://ghfsoftware.com/x.html`):
        # o plugin linksInternosLegais de src/markdown/legal.mjs o torna `/x.html` (`/en/x.html` no
        # en, só para página `.html` — asset e o convite `lotto-expert/…` não têm par), na mesma aba,
        # como a página antiga. O host vale com ou sem `www.`, por http ou https. URL absoluta sai do ar com o domínio de teste,
        # abre outra aba e, em `<código>/`, leva ao pt.
        # O corpo vai do `.legal-corpo` ao botão "voltar" (`data-legal-voltar`, LegalLayout.astro,
        # WP-10 fatia 3), que vem logo depois dele e fica de fora, como antes.
        ini = html.find('class="legal-corpo')
        fim = html.find('<div data-legal-voltar', ini)
        corpo = html[ini:fim] if ini >= 0 and fim > ini else ""
        if not corpo:
            erros.append(f"{alvo}: corpo legal (`.legal-corpo`) não encontrado — a regra dos links do próprio site não tem onde olhar")
        else:
            # `corpo` começa dentro da tag (`class="legal-corpo…`); o parser precisa da tag inteira
            erros.extend(caixas_legais(alvo, pagina, html[html.rfind("<div", 0, ini):fim]))
        # Âncora na própria página (sumário `#secao-N`, "Pular" `#conteudo`, link do .md): todo
        # `href="#x"` tem `id="x"` na página (WP-10 fatia 3).
        anc = Ancoras()
        anc.feed(html)
        for h in sorted(set(anc.hrefs) - anc.ids):
            erros.append(f"{alvo}: link `#{h}` sem `id=\"{h}\"` na página")
        for tag in re.findall(r"<a\b[^>]*>", corpo, re.I):
            href = re.search(r'href="([^"]*)"', tag)
            if not href:
                continue
            h = href.group(1)
            # Link relativo do app para outro `.md` (WP-26): o plugin linksInternosLegais reescreve só
            # `PRIVACY_POLICY`/`TERMS_OF_USE`/`TERMS_OF_SERVICE` (`.md` ou `.<código>.md`) do mesmo app
            # para página com a língua no mapa; o resto sai `href="X.md"` e quebra no ar.
            if not re.match(r"^[a-z][a-z0-9+.-]*:", h, re.I) and not h.startswith("//") \
                    and re.search(r"\.md$", h.split("#")[0].split("?")[0], re.I):
                erros.append(f"{alvo}: link legal relativo para `.md` ({h}) fora da regra de linksInternosLegais "
                             f"(src/markdown/legal.mjs: PRIVACY_POLICY / TERMS_OF_USE / TERMS_OF_SERVICE do mesmo app, "
                             f"com a página na língua do link em idiomas.json) — o publicado leva ao `.md`, que não existe no site")
                continue
            if SITE_HOST.match(h) or h.startswith("//"):
                resto = SITE_HOST.sub("", h)
                arq = resto.split("#")[0].split("?")[0]
                par = lang != "pt" and lang in LINGUAS.get(arq, [])
                erros.append(f"{alvo}: link legal para o próprio site com URL absoluta ({h}) — esperado `/{lang + '/' if par else ''}{resto}` (plugin linksInternosLegais desligado?)")
            elif h.startswith("/"):
                if re.search(r"\btarget=", tag):
                    erros.append(f"{alvo}: link legal para o próprio site com target (abre outra aba): {tag}")
                destino = h.lstrip("/").split("#")[0].split("?")[0] or "index.html"
                # `data-troca-idioma` = o par do documento na outra língua (o "Portuguese version" do
                # app, WP-26): a regra dele é a do §9 (a mesma página na língua do link).
                if lang != "pt" and lang in LINGUAS.get(destino, []) and "data-troca-idioma=" not in tag:
                    erros.append(f"{alvo}: link legal {h} leva ao pt; a página em {lang} é /{lang}/{destino}")
    for nome, padrao in (("`## `", r"^## "), ("`### `", r"^### "), ("linhas de tabela `|`", r"^\|"),
                         ("itens de lista", r"^\s*([-*]|\d+\.) "), ("links `](`", r"\]\("),
                         ("crases `` ` `` (code)", r"`"), ("`---`", r"^---$")):
        # o `---` do front-matter conta igual nos dois lados
        n = {lang: len(re.findall(padrao, texto, re.M)) for lang, texto in texto_md.items()}
        for lang in traducoes(pagina):
            if n[lang] != n["pt"]:
                erros.append(f"{base_md}.{lang}.md: {n[lang]} {nome} ≠ {n['pt']} do .pt.md — tradução com estrutura diferente")
    doc = os.path.basename(base_md)
    erros.extend(i18n.regra_titulos(doc, texto_md))
    erros.extend(i18n.regra_tokens(doc, texto_md))
    erros.extend(i18n.regra_sdks(doc, texto_md))

# ------------------------------------------------------------ 13: public/
# public/ vai a dist/ byte a byte (ADR-002 §3). Ao colidir com página gerada, o Astro publica o
# arquivo de public/ e só avisa ("Skipping src/pages/x.astro…"), com o build verde: uma cópia velha
# de página contratual iria ao ar no lugar da gerada. (a) primeiro nível fechado; (b) nenhum .html
# além do convite (contrato byte a byte, D13); (c) cada arquivo de public/ igual ao de dist/.
PUBLIC = ["assets", ".well-known", "lotto-expert", "CNAME"]
HTML_EM_PUBLIC = ["lotto-expert/sweepstake-invite/lottoexpert-invite.html"]
pasta_public = os.path.join(REPO, "public")
if not os.path.isdir(pasta_public):
    erros.append("public/ ausente — imagens, App Links, convite e CNAME não iriam ao ar")
else:
    for nome in sorted(os.listdir(pasta_public)):
        if nome not in PUBLIC:
            erros.append(f"public/{nome}: fora da lista fechada de public/ ({', '.join(PUBLIC)}) — o check_site.py não o conhece")
    for nome in PUBLIC:
        if not os.path.exists(os.path.join(pasta_public, nome)):
            erros.append(f"public/{nome}: ausente (lista fechada de public/)")
    # Symlink em public/ (arquivo ou diretório) é erro: os.walk não desce em diretório-link, mas o
    # Astro copia o conteúdo dele para dist/ — uma página velha iria ao ar sem o check ver.
    for pasta, dirs, arqs in os.walk(pasta_public):
        for nome in sorted(dirs + arqs):
            c = os.path.join(pasta, nome)
            if os.path.islink(c):
                rel = os.path.relpath(c, pasta_public).replace(os.sep, "/")
                erros.append(f"public/{rel}: symlink em public/ — o Astro copia o alvo sem o check_site.py ver; use arquivo real")
        for nome in sorted(arqs):
            c = os.path.join(pasta, nome)
            rel = os.path.relpath(c, pasta_public).replace(os.sep, "/")
            if rel.lower().endswith((".html", ".htm")) and rel not in HTML_EM_PUBLIC:
                erros.append(f"public/{rel}: página em public/ — o Astro a publica no lugar da gerada; página nasce em src/pages/")
            publicado = p(rel)
            if not os.path.isfile(publicado):
                erros.append(f"public/{rel}: ausente em {raiz}/ — rode `npm run build`")
            else:
                with open(c, "rb") as fa, open(publicado, "rb") as fb:
                    if fa.read() != fb.read():
                        erros.append(f"public/{rel}: diferente de {raiz}/{rel} — public/ vai ao ar byte a byte")
# (d) o html-validate roda sobre dist/ com as regras do preset `recommended` em erro; só o convite,
# congelado pelo sha256 (D13), fica de fora. Glob mais largo esconderia página do validador. Quando
# o convite mudar (novo tools/contrato.sha256), ele sai do ignore no mesmo PR.
IGNORE_HTMLVALIDATE = ["dist/lotto-expert/sweepstake-invite/lottoexpert-invite.html"]
arq_ignore = os.path.join(REPO, ".htmlvalidateignore")
if not os.path.exists(arq_ignore):
    erros.append(".htmlvalidateignore ausente — o convite (2 espaços no fim de linha, congelado) reprova o html-validate")
else:
    linhas = [x.strip() for x in ler(arq_ignore).splitlines() if x.strip() and not x.strip().startswith("#")]
    if linhas != IGNORE_HTMLVALIDATE:
        erros.append(f".htmlvalidateignore: {linhas} ≠ {IGNORE_HTMLVALIDATE} — só o convite fica fora do html-validate")

# As regras do preset ficam em erro: só `no-inline-style` é desligada. Rebaixar uma regra para
# "warn" faz o html-validate sair com código 0 e esconde o problema.
REGRAS_HTMLVALIDATE = {"no-inline-style": "off"}
arq_hv = os.path.join(REPO, ".htmlvalidate.json")
try:
    regras = json.loads(ler(arq_hv)).get("rules")
except (OSError, ValueError) as e:
    erros.append(f".htmlvalidate.json ilegível: {e}")
else:
    if regras != REGRAS_HTMLVALIDATE:
        erros.append(f".htmlvalidate.json: rules = {regras} ≠ {REGRAS_HTMLVALIDATE} — nenhuma regra do preset é rebaixada")

# ------------------------------------------------------------ 14: SEO técnico
# ADR-005. Canonical, og:url, <loc> do sitemap e href de hreflang são a mesma string: SITE + o
# caminho literal (`/x.html`, `/`, `/en/`). O convite fica fora de toda regra de SEO: é congelado
# byte a byte (D13), e a lista é a mesma do tools/contrato.sha256 (conferida abaixo).
CONGELADAS = ["lotto-expert/sweepstake-invite/lottoexpert-invite.html"]
INDEXAVEIS = [i18n.arquivo(l, x) for x, linguas in LINGUAS.items() for l in linguas]
NOINDEX = ["404.html"]
# Cabe no resultado de busca sem corte (title) e no snippet (description) — WP-21
TITLE_MAX = 60
DESCRIPTION_MAX = 160
MARCA = "GHF Software"
OG_OBRIGATORIAS = ["og:type", "og:site_name", "og:url", "og:title", "og:description", "og:image",
                   "og:locale", "twitter:card", "twitter:title", "twitter:description", "twitter:image",
                   "og:image:type", "og:image:width", "og:image:height", "og:image:alt", "twitter:image:alt"]
# Imagem de compartilhamento (WP-20, D16): tamanho único e peso que o WhatsApp aceita na prévia grande
OG_TAMANHO = (1200, 630)
OG_BYTES_MAX = 307200
OG_EXTENSOES = {"image/jpeg": (".jpg", ".jpeg"), "image/png": (".png",)}
# Página pt da landing → nome da arte em public/assets/og/; toda outra página usa a da marca. Declarado
# aqui (não lido de src/) para que a landing de um app com a arte de outro não passe.
OG_LANDINGS = {"lottoexpert.html": "lottoexpert", "topowalk.html": "topowalk",
               "poleposition.html": "poleposition", "eclipsego.html": "eclipsego"}
OG_MARCA = "ghf"
# Arte só com ícone e nome, sem captura da página: o alt é próprio (src/i18n/ui.ts)
OG_SEM_CAPTURA = {"eclipsego.html"}

arq_contrato = os.path.join(REPO, "tools", "contrato.sha256")
html_contrato = sorted(linha.split()[-1] for linha in ler(arq_contrato).splitlines()
                       if linha.strip() and linha.split()[-1].endswith(".html")) if os.path.exists(arq_contrato) else []
if html_contrato != sorted(CONGELADAS):
    erros.append(f"check_site.py: CONGELADAS {CONGELADAS} ≠ páginas de tools/contrato.sha256 {html_contrato}")


def url_canonica(rel):
    """URL pública de um arquivo de dist/: `index.html` vira a pasta (`/`, `/en/`)."""
    return SITE + (rel[: -len("index.html")] if rel.endswith("index.html") else rel)


class Cabeca(HTMLParser):
    """Lê canonical, hreflang, meta (property/name), o texto de cada `<title>` e o de cada
    `<script type=application/ld+json>`. O `<title>` de dentro de um `<svg>` (dica do ícone,
    components/Icon.astro) não é título da página e fica de fora."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.canonicas, self.alternates, self.meta, self.jsonld, self.titulos = [], [], {}, [], []
        self.alts = []  # `alt` de cada <img>
        self._ld = None
        self._titulo = None
        self._svg = 0

    def handle_starttag(self, tag, attrs):
        d = {k.lower(): (v or "") for k, v in attrs}
        if tag == "svg":
            self._svg += 1
        if tag == "link":
            rels = d.get("rel", "").lower().split()
            if "canonical" in rels:
                self.canonicas.append(d.get("href", ""))
            if "alternate" in rels and "hreflang" in d:
                self.alternates.append((d["hreflang"], d.get("href", "")))
        elif tag == "meta":
            chave = d.get("property") or d.get("name")
            if chave:
                self.meta.setdefault(chave.lower(), []).append(d.get("content", ""))
        elif tag == "img":
            self.alts.append(d.get("alt", ""))
        elif tag == "script" and d.get("type", "").lower() == "application/ld+json":
            self._ld = []
        elif tag == "title" and not self._svg:
            self._titulo = []

    def handle_startendtag(self, tag, attrs):
        if tag != "svg":  # `<svg/>` vazio não abre nível
            self.handle_starttag(tag, attrs)

    def handle_data(self, data):
        if self._ld is not None:
            self._ld.append(data)
        if self._titulo is not None:
            self._titulo.append(data)

    def handle_endtag(self, tag):
        if tag == "svg" and self._svg:
            self._svg -= 1
        if tag == "script" and self._ld is not None:
            self.jsonld.append("".join(self._ld))
            self._ld = None
        elif tag == "title" and self._titulo is not None:
            self.titulos.append("".join(self._titulo))
            self._titulo = None


def dimensoes(caminho):
    """(largura, altura) de um PNG ou JPEG pelo cabeçalho; None se o formato for outro."""
    with open(caminho, "rb") as f:
        b = f.read()
    if b[:8] == b"\x89PNG\r\n\x1a\n" and b[12:16] == b"IHDR":
        return int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")
    if b[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(b):
            if b[i] != 0xFF:
                return None
            marcador = b[i + 1]
            if marcador == 0xFF:
                i += 1
                continue
            if 0xC0 <= marcador <= 0xCF and marcador not in (0xC4, 0xC8, 0xCC):
                return int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")
            i += 2 + int.from_bytes(b[i + 2:i + 4], "big")
    return None


def tipo_imagem(caminho):
    """`image/png` ou `image/jpeg` pelos bytes iniciais, nunca pela extensão; None se for outro."""
    with open(caminho, "rb") as f:
        b = f.read(8)
    if b == b"\x89PNG\r\n\x1a\n":
        return "image/png"
    return "image/jpeg" if b[:3] == b"\xff\xd8\xff" else None


def erros_jpeg(caminho):
    """Integridade do JPEG: percorre os segmentos (não decodifica) até o EOI, que tem de ser o fim do
    arquivo, e acusa APP1 (Exif/XMP)."""
    with open(caminho, "rb") as f:
        b = f.read()
    achados, i, dados = [], 2, False
    while i + 1 < len(b):
        if b[i] != 0xFF:
            if not dados:
                return achados + [f"segmento inválido no byte {i}"]
            i += 1
            continue
        marcador = b[i + 1]
        if marcador == 0xFF:
            i += 1
        elif dados and (marcador == 0 or 0xD0 <= marcador <= 0xD7):
            i += 2
        elif marcador == 0xD9:
            return achados + ([] if i + 2 == len(b) else [f"{len(b) - i - 2} bytes depois do EOI (FFD9)"])
        else:
            if marcador == 0xE1:
                achados.append("tem APP1 (Exif/XMP)")
            dados = marcador == 0xDA
            tamanho = int.from_bytes(b[i + 2:i + 4], "big")
            if tamanho < 2:
                return achados + [f"segmento inválido no byte {i}"]
            i += 2 + tamanho
    return achados + ["não termina em EOI (FFD9): truncado"]


def _espacos(texto):
    return " ".join(texto.split())


cabecas = {}
for caminho in paginas:
    rel = os.path.relpath(caminho, raiz).replace(os.sep, "/")
    if rel in CONGELADAS:
        # isenta das regras, mas sem marcação de SEO (ADR-005 §5): canonical, hreflang, JSON-LD ou
        # noindex no convite seriam edição do arquivo congelado — o sha256 também pega, o check diz o quê
        c = Cabeca()
        c.feed(ler(caminho))
        c.close()
        marcas = ((["canonical"] if c.canonicas else []) + (["hreflang"] if c.alternates else [])
                  + (["JSON-LD"] if c.jsonld else []) + (["meta robots"] if c.meta.get("robots") else []))
        if marcas:
            erros.append(f"{rel}: {', '.join(marcas)} na página congelada — o convite fica fora de toda regra de SEO (D13)")
        continue
    if rel not in INDEXAVEIS and rel not in NOINDEX:
        erros.append(f"{rel}: página fora de INDEXAVEIS, NOINDEX e CONGELADAS do §14 — classifique-a")
        continue
    c = Cabeca()
    c.feed(ler(caminho))
    c.close()
    cabecas[rel] = c
    propria = url_canonica(rel)
    if len(c.canonicas) != 1:
        erros.append(f"{rel}: {len(c.canonicas)} <link rel=\"canonical\"> (esperado 1)")
    elif c.canonicas[0] != propria:
        erros.append(f"{rel}: canonical {c.canonicas[0]} ≠ a URL da própria página {propria}")
    og_url = c.meta.get("og:url", [])
    if og_url and og_url != c.canonicas[:1]:
        erros.append(f"{rel}: og:url {og_url} ≠ canonical {c.canonicas[:1]}")
    for chave in OG_OBRIGATORIAS:
        if len(c.meta.get(chave, [])) != 1 or not c.meta[chave][0].strip():
            erros.append(f"{rel}: {chave} ausente, vazio ou repetido ({len(c.meta.get(chave, []))}×)")
    # título e descrição (WP-21): o cartão de compartilhamento repete o <title> e a description, sem
    # texto próprio; os dois cabem na SERP; nas INDEXAVEIS, a marca vem unida por travessão, o do h1
    titulo = c.titulos[0] if len(c.titulos) == 1 else None
    descricao = (c.meta.get("description") or [None])[0]
    if len(c.meta.get("description", [])) > 1:
        erros.append(f"{rel}: {len(c.meta['description'])} <meta name=\"description\"> (esperado 1)")
    if titulo is None:
        erros.append(f"{rel}: {len(c.titulos)} <title> (esperado 1)")
    else:
        if len(titulo) > TITLE_MAX:
            erros.append(f"{rel}: <title> com {len(titulo)} caracteres (máximo {TITLE_MAX}): {titulo!r}")
        if c.meta.get("og:title", [None])[0] != titulo:
            erros.append(f"{rel}: og:title {c.meta.get('og:title')} ≠ <title> {titulo!r}")
        if rel in INDEXAVEIS:
            if " - " in titulo:
                erros.append(f"{rel}: <title> com ' - ' — o separador é ' — ', o do h1: {titulo!r}")
            if not (titulo.endswith(" — " + MARCA) or titulo.startswith(MARCA + " — ")):
                erros.append(f"{rel}: <title> sem a marca unida por travessão ('… — {MARCA}' ou '{MARCA} — …'): {titulo!r}")
    if c.meta.get("twitter:title") != c.meta.get("og:title"):
        erros.append(f"{rel}: twitter:title {c.meta.get('twitter:title')} ≠ og:title {c.meta.get('og:title')}")
    if descricao is not None:
        if len(descricao) > DESCRIPTION_MAX:
            erros.append(f"{rel}: description com {len(descricao)} caracteres (máximo {DESCRIPTION_MAX}): {descricao!r}")
        if c.meta.get("og:description", [None])[0] != descricao:
            erros.append(f"{rel}: og:description {c.meta.get('og:description')} ≠ description {descricao!r}")
    if c.meta.get("twitter:description") != c.meta.get("og:description"):
        erros.append(f"{rel}: twitter:description {c.meta.get('twitter:description')} ≠ og:description {c.meta.get('og:description')}")
    # §8. hreflang (regra viii): um por língua da página no mapa e x-default (en se houver, senão pt,
    # D8/D18), recíprocos — cada língua declara os mesmos endereços, porque todas apontam para as
    # URLs que o mapa dá. Página com uma língua só, ou fora do mapa (a 404), não declara.
    erros.extend(i18n.regra_hreflang(MAPA, rel, c.alternates, SITE))
    # og:locale da língua e um og:locale:alternate por outra língua da página (regra ix)
    lang_pag, pt_rel = i18n.pagina_de(rel)
    esperado_alt = sorted(IDIOMAS[l]["ogLocale"] for l in linguas_de(pt_rel) if l != lang_pag)
    if c.meta.get("og:locale", [None])[:1] != [IDIOMAS[lang_pag]["ogLocale"]]:
        erros.append(f"{rel}: og:locale {c.meta.get('og:locale')} ≠ {IDIOMAS[lang_pag]['ogLocale']!r} (regra ix)")
    if sorted(c.meta.get("og:locale:alternate", [])) != esperado_alt:
        erros.append(f"{rel}: og:locale:alternate {c.meta.get('og:locale:alternate', [])} ≠ {esperado_alt} (regra ix)")
    # indexação: `noindex` só e sempre nas NOINDEX
    # `none` = `noindex, nofollow` para o Google: conta como noindex
    tem_noindex = any(re.search(r"\b(noindex|none)\b", v, re.I) for k in ("robots", "googlebot") for v in c.meta.get(k, []))
    if rel in NOINDEX and not tem_noindex:
        erros.append(f"{rel}: sem <meta name=\"robots\" content=\"noindex\"> (está em NOINDEX)")
    if rel not in NOINDEX and tem_noindex:
        erros.append(f"{rel}: noindex numa página indexável — some do Google")
    # og:image: largura, altura e tipo declarados, iguais aos do arquivo, que é 1200×630 (D16, WP-20)
    larg, alt_img = c.meta.get("og:image:width", []), c.meta.get("og:image:height", [])
    imagem = (c.meta.get("og:image") or [""])[0]
    if imagem and not (imagem.startswith(SITE) and os.path.isfile(p(imagem[len(SITE):]))):
        erros.append(f"{rel}: og:image {imagem} não é URL absoluta de arquivo do site ({SITE}…)")
    # a imagem é a da página, em caminho normalizado e sem tag concorrente
    for chave in ("og:image:url", "og:image:secure_url"):
        if chave in c.meta:
            erros.append(f"{rel}: {chave} {c.meta[chave]} — só og:image declara a imagem")
    caminho_og = imagem[len(SITE) - 1:] if imagem.startswith(SITE) else ""
    if caminho_og and posixpath.normpath(caminho_og) != caminho_og:
        erros.append(f"{rel}: og:image {imagem} com caminho não normalizado")
    arte = OG_LANDINGS.get(pt_rel, OG_MARCA)
    if imagem and not re.fullmatch(re.escape(SITE) + rf"assets/og/{arte}-v[1-9][0-9]*\.jpg", imagem):
        erros.append(f"{rel}: og:image {imagem} não é a arte da página ({SITE}assets/og/{arte}-v<n>.jpg)")
    if pt_rel in OG_LANDINGS and pt_rel not in OG_SEM_CAPTURA:
        for alt_og in c.meta.get("og:image:alt", []):
            if _espacos(alt_og) not in {_espacos(a) for a in c.alts if a.strip()}:
                erros.append(f"{rel}: og:image:alt {alt_og!r} não é o alt de nenhum <img> da página")
    tw_imagem = c.meta.get("twitter:image", [])
    if tw_imagem and tw_imagem[:1] != [imagem]:
        erros.append(f"{rel}: twitter:image {tw_imagem} ≠ og:image {imagem!r}")
    if len(larg) != 1 or len(alt_img) != 1:
        erros.append(f"{rel}: og:image:width {larg} e og:image:height {alt_img} — os dois, uma vez cada")
    if c.meta.get("twitter:card", [])[:1] != ["summary_large_image"]:
        erros.append(f"{rel}: twitter:card {c.meta.get('twitter:card')} ≠ 'summary_large_image'")
    if c.meta.get("twitter:image:alt") != c.meta.get("og:image:alt"):
        erros.append(f"{rel}: twitter:image:alt {c.meta.get('twitter:image:alt')} ≠ og:image:alt {c.meta.get('og:image:alt')}")
    if imagem.startswith(SITE) and os.path.isfile(p(imagem[len(SITE):])):
        arq_og = p(imagem[len(SITE):])
        real, tipo_real = dimensoes(arq_og), tipo_imagem(arq_og)
        if tipo_real == "image/jpeg":
            erros.extend(f"{rel}: og:image {imagem} {e}" for e in erros_jpeg(arq_og))
        if os.path.getsize(arq_og) > OG_BYTES_MAX:
            erros.append(f"{rel}: og:image {imagem} tem {os.path.getsize(arq_og)} bytes (máximo {OG_BYTES_MAX})")
        if tipo_real and c.meta.get("og:image:type", [])[:1] != [tipo_real]:
            erros.append(f"{rel}: og:image:type {c.meta.get('og:image:type')} ≠ formato dos bytes de {imagem} ({tipo_real})")
        if tipo_real and not imagem.lower().endswith(OG_EXTENSOES[tipo_real]):
            erros.append(f"{rel}: og:image {imagem} é {tipo_real} com a extensão errada")
        if real is not None and real != OG_TAMANHO:
            erros.append(f"{rel}: og:image {imagem} é {real[0]}×{real[1]} (esperado {OG_TAMANHO[0]}×{OG_TAMANHO[1]})")
        if real is None:
            erros.append(f"{rel}: og:image {imagem} não é PNG nem JPEG legível — não dá para conferir width/height")
        elif len(larg) == len(alt_img) == 1 and (larg[0], alt_img[0]) != (str(real[0]), str(real[1])):
            erros.append(f"{rel}: og:image:width×height {larg[0]}×{alt_img[0]} ≠ tamanho real de {imagem} ({real[0]}×{real[1]})")

# tradução com o mesmo <title> ou a mesma description do pt: texto herdado, não traduzido (WP-21);
# compara sem caixa e com espaços normalizados, para um espaço a mais não valer como tradução
def _norm(textos):
    return [" ".join(t.split()).casefold() for t in textos]

for pt_rel in LINGUAS:
    for lang in traducoes(pt_rel):
        tr = i18n.arquivo(lang, pt_rel)
        a, b = cabecas.get(pt_rel), cabecas.get(tr)
        if a is None or b is None:
            continue
        if a.titulos and _norm(a.titulos) == _norm(b.titulos):
            erros.append(f"{tr}: <title> igual ao do pt {a.titulos[0]!r}")
        if a.meta.get("description") and _norm(a.meta["description"]) == _norm(b.meta.get("description", [])):
            erros.append(f"{tr}: description igual à do pt {a.meta['description'][0]!r}")
        if a.meta.get("og:image:alt") and _norm(a.meta["og:image:alt"]) == _norm(b.meta.get("og:image:alt", [])):
            erros.append(f"{tr}: og:image:alt igual ao do pt {a.meta['og:image:alt'][0]!r}")

# robots.txt e sitemap.xml: endpoints do Astro (ADR-005 §1), nunca public/ (§13 já barra).
ROBOTS = "User-agent: *\nAllow: /\n\nSitemap: https://ghfsoftware.com/sitemap.xml\n"
for fonte in ("src/pages/robots.txt.ts", "src/pages/sitemap.xml.ts"):
    if not os.path.isfile(os.path.join(REPO, fonte)):
        erros.append(f"{fonte}: ausente — robots.txt e sitemap.xml saem de endpoint do Astro (ADR-005)")
if not os.path.isfile(p("robots.txt")):
    erros.append(f"{raiz}/robots.txt ausente")
else:
    robots = ler(p("robots.txt"))
    for n, linha in enumerate(robots.splitlines(), 1):
        if re.match(r"\s*disallow\s*:", linha, re.I):
            erros.append(f"robots.txt:{n}: `{linha.strip()}` — nenhum Disallow (convite, assetlinks e og são lidos por robô)")
    if robots != ROBOTS:
        erros.append(f"robots.txt ≠ o literal do ADR-005 §4: {robots!r}")
NS_SM = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
NS_XHTML = "{http://www.w3.org/1999/xhtml}"
if not os.path.isfile(p("sitemap.xml")):
    erros.append(f"{raiz}/sitemap.xml ausente")
else:
    try:
        urlset = ET.parse(p("sitemap.xml")).getroot()
    except ET.ParseError as e:
        erros.append(f"sitemap.xml não faz parse: {e}")
        urlset = None
    if urlset is not None and urlset.tag != NS_SM + "urlset":
        erros.append(f"sitemap.xml: raiz {urlset.tag} ≠ {NS_SM}urlset")
    elif urlset is not None:
        esperadas = {url_canonica(r): r for r in INDEXAVEIS}
        locs = []
        for u in urlset.findall(NS_SM + "url"):
            loc = (u.findtext(NS_SM + "loc") or "").strip()
            locs.append(loc)
            rel = esperadas.get(loc)
            if rel is None:
                erros.append(f"sitemap.xml: <loc>{loc}</loc> não é a URL canônica de nenhuma página indexável "
                             f"(convite, 404, URL sem .html ou /en sem barra?)")
                continue
            if not os.path.isfile(p(rel)):
                erros.append(f"sitemap.xml: <loc>{loc}</loc> não existe em {raiz}/ ({rel})")
            alts = sorted((x.get("hreflang"), x.get("href")) for x in u.findall(NS_XHTML + "link"))
            pagina = sorted(cabecas[rel].alternates) if rel in cabecas else None
            if pagina is not None and alts != pagina:
                erros.append(f"sitemap.xml: hreflang de {loc} {alts} ≠ o da página {pagina}")
        repetidas = sorted({x for x in locs if locs.count(x) > 1})
        if repetidas:
            erros.append(f"sitemap.xml: <loc> repetido: {repetidas}")
        faltam = sorted(set(esperadas) - set(locs))
        if faltam:
            erros.append(f"sitemap.xml: faltam páginas indexáveis: {faltam}")

# src/i18n/apps.ts lido uma vez (tools/regras_apps.py): o §14 (oferta), o §20 e o §21 usam.
APPS_TS = os.path.join(REPO, "src", "i18n", "apps.ts")
try:
    dados_apps, ordem_apps, erros_apps = regras_apps.le_apps_ts(ler(APPS_TS))
except OSError as e:
    dados_apps, ordem_apps, erros_apps = {}, [], [f"src/i18n/apps.ts ilegível ({e})"]
erros.extend(erros_apps)

# JSON-LD (ADR-005 §6, ampliado pelo ADR-009): o que cada página declara, com as chaves fechadas, e
# cada campo novo igual ao dado que a própria página publica. Dados de src/i18n/apps.ts.
JSONLD_TIPO = {i18n.arquivo(l, "index.html"): "Organization" for l in linguas_de("index.html")}
for app in ("lottoexpert.html", "topowalk.html", "poleposition.html", "eclipsego.html"):
    for l in linguas_de(app):
        JSONLD_TIPO[i18n.arquivo(l, app)] = "MobileApplication"
CHAVES_JSONLD = {
    "Organization": {"@context", "@type", "name", "url", "logo", "description", "foundingDate", "sameAs"},
    "MobileApplication": {"@context", "@type", "name", "url", "description", "image", "operatingSystem",
                          "applicationCategory", "installUrl", "offers"},
}
# applicationCategory: o enum do Google para SoftwareApplication (nunca o valor cru da Play, `TOOLS`)
CATEGORIAS = {f"{c}Application" for c in (
    "Game", "SocialNetworking", "Travel", "Shopping", "Sports", "Lifestyle", "Business", "Design",
    "Developer", "Driving", "Educational", "Health", "Finance", "Security", "Browser", "Communication",
    "DesktopEnhancement", "Entertainment", "Multimedia", "Home", "Utilities", "Reference")}
# Oferta, url, description, image, sameAs e foundingDate (ADR-009): regras_apps.confere_adr009,
# provada por tools/test_regras_apps.py. O ano de fundação é o de `since_2004` de src/i18n/home.ts.
RE_FOOTER = regras_apps.RE_FOOTER
try:
    ano_fundacao, erros_fundacao = regras_apps.le_fundacao(ler(os.path.join(REPO, "src", "i18n", "home.ts")))
except OSError as e:
    ano_fundacao, erros_fundacao = None, [f"src/i18n/home.ts ilegível ({e})"]
erros.extend(erros_fundacao)
# app de cada landing (D17): name e applicationCategory esperados — espelho de src/i18n/apps.ts,
# declarado aqui para que um dado trocado lá (ou uma landing lendo a chave errada) não passe
APP_DA_PAGINA = {}
for pagina, nome, categoria in (
    ("lottoexpert.html", "LottoExpert", "UtilitiesApplication"),
    ("topowalk.html", "TopoWalk", "UtilitiesApplication"),
    ("poleposition.html", "Pole Position", "SportsApplication"),
    ("eclipsego.html", "EclipseGo", "LifestyleApplication"),
):
    for l in linguas_de(pagina):
        APP_DA_PAGINA[i18n.arquivo(l, pagina)] = (nome, categoria)
RE_PLAY = regras_apps.RE_PLAY


class BotoesPlay(HTMLParser):
    """`id` de cada `<a href>` para a ficha de um app na Play."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            m = RE_PLAY.match(dict(attrs).get("href") or "")
            if m:
                self.ids.append(m.group(1))


for rel, c in sorted(cabecas.items()):
    objetos = []
    for n, bruto in enumerate(c.jsonld, 1):
        try:
            objetos.append(json.loads(bruto))
        except ValueError as e:
            erros.append(f"{rel}: JSON-LD #{n} não faz parse: {e}")
            continue
        # §5 sobre o texto decodificado: `\u0061` não esconde "maximiza" da régua
        texto = json.dumps(objetos[-1], ensure_ascii=False)
        for padrao in COPY_PROIBIDA:
            for m in re.finditer(padrao, texto, re.I):
                erros.append(f"{rel}: JSON-LD fere jogo responsável (`{padrao}`): …{texto[max(0, m.start() - 40): m.end() + 40]}…")
        if rel in PAGINAS_PUBLICIDADE_LOTTO:
            for padrao, trecho in publicidade_lotto(texto, inicio=INICIO_JSON):
                erros.append(f"{rel}: JSON-LD fere a régua de publicidade do app (`{padrao}`): …{trecho}…")
        for m in re.finditer(NOME_PLANO_PROIBIDO, texto if rel in PAGINAS_NOME_PLANO else ""):
            erros.append(f"{rel}: JSON-LD: o plano pago do LottoExpert é \"Premium\" (D38; `{NOME_PLANO_PROIBIDO}`): …{texto[max(0, m.start() - 40): m.end() + 40]}…")
    app_pg = next((a for a in dados_apps.values() if a.get("pagina") == i18n.pagina_de(rel)[1]), None)
    erros.extend(regras_apps.confere_adr009(rel, ler(p(rel)), app_pg if JSONLD_TIPO.get(rel) == "MobileApplication" else None,
                                            SITE, lambda r_: dimensoes(p(r_)) if os.path.isfile(p(r_)) else None, ano_fundacao))
    tipos = [o.get("@type") if isinstance(o, dict) else type(o).__name__ for o in objetos]
    esperado = [JSONLD_TIPO[rel]] if rel in JSONLD_TIPO else []
    if len(c.jsonld) == len(objetos) and tipos != esperado:
        erros.append(f"{rel}: JSON-LD com @type {tipos} ≠ esperado {esperado}")
    for o in objetos:
        if not isinstance(o, dict) or o.get("@type") not in CHAVES_JSONLD:
            continue
        tipo = o["@type"]
        if set(o) != CHAVES_JSONLD[tipo]:
            erros.append(f"{rel}: {tipo} com chaves {sorted(set(o))} ≠ {sorted(CHAVES_JSONLD[tipo])} "
                         f"(sobrando: {sorted(set(o) - CHAVES_JSONLD[tipo])}, faltando: {sorted(CHAVES_JSONLD[tipo] - set(o))})")
        if o.get("@context") != "https://schema.org":
            erros.append(f"{rel}: {tipo} com @context {o.get('@context')!r} ≠ 'https://schema.org'")
        if tipo == "Organization":
            if o.get("url") != SITE or o.get("name") != "GHF Software":
                erros.append(f"{rel}: Organization com name/url {o.get('name')!r}/{o.get('url')!r} ≠ 'GHF Software'/{SITE!r}")
            logo = o.get("logo", "")
            if not (isinstance(logo, str) and logo.startswith(SITE) and os.path.isfile(p(logo[len(SITE):]))):
                erros.append(f"{rel}: Organization.logo {logo!r} não é URL absoluta de arquivo do site")
            else:
                lados = dimensoes(p(logo[len(SITE):]))
                if lados is None:
                    erros.append(f"{rel}: Organization.logo {logo!r} não é PNG nem JPEG legível")
                elif lados[0] != lados[1] or lados[0] < regras_apps.IMAGEM_MIN:
                    erros.append(f"{rel}: Organization.logo {logo!r} com {lados[0]}×{lados[1]} — quadrado, com lado ≥ {regras_apps.IMAGEM_MIN} px")
            continue
        if o.get("operatingSystem") != "Android":
            erros.append(f"{rel}: MobileApplication.operatingSystem {o.get('operatingSystem')!r} ≠ 'Android'")
        if o.get("applicationCategory") not in CATEGORIAS:
            erros.append(f"{rel}: applicationCategory {o.get('applicationCategory')!r} fora do enum do Google (`UtilitiesApplication`, …)")
        if not isinstance(o.get("name"), str) or not o["name"].strip():
            erros.append(f"{rel}: MobileApplication sem name")
        if rel in APP_DA_PAGINA and (o.get("name"), o.get("applicationCategory")) != APP_DA_PAGINA[rel]:
            erros.append(f"{rel}: MobileApplication name/applicationCategory {o.get('name')!r}/{o.get('applicationCategory')!r} "
                         f"≠ {APP_DA_PAGINA[rel][0]!r}/{APP_DA_PAGINA[rel][1]!r} (D17)")
        m = RE_PLAY.match(o.get("installUrl") or "")
        botoes = BotoesPlay()
        botoes.feed(ler(p(rel)))
        ids = set(botoes.ids)
        if not m or o["installUrl"] != f"https://play.google.com/store/apps/details?id={m.group(1)}":
            erros.append(f"{rel}: installUrl {o.get('installUrl')!r} não é `https://play.google.com/store/apps/details?id=<id>`")
        elif ids != {m.group(1)}:
            erros.append(f"{rel}: installUrl com id {m.group(1)} ≠ id do botão da Play da página {sorted(ids)}")

# ------------------------------------------------------------ 15: desempenho
# WP-12, ADR-006. O convite fica fora (CONGELADAS, D13): ele ainda carrega Inter do Google e o pako
# do cdnjs, e só muda num WP que aceite novo tools/contrato.sha256.
RE_FONTE_GOOGLE = re.compile(r"fonts\.(googleapis|gstatic)\.com", re.I)


def urls_srcset(v):
    return [c.strip().split()[0] for c in v.split(",") if c.strip()]


class Recursos(HTMLParser):
    """`href` de cada `<link rel=preload as=font>`; recursos de outra origem; classes `fa-*`; cada
    `<img>` e `<source>` (atributos); `href` dos `<link>` de ícone; quantos `fetchpriority=high`
    e quantos deles com `loading=lazy`; `<svg>` sem nome acessível nem `aria-hidden`."""

    COM_SRC = ("script", "img", "source", "iframe", "video", "audio", "embed")

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.preload_fonte, self.externos, self.classes_fa = [], [], []
        self.imgs, self.icones, self.prioridade_alta, self.alta_lazy = [], [], 0, 0
        self.svgs, self.svgs_sem_nome = [], 0

    def handle_starttag(self, tag, attrs):
        d = {k.lower(): (v or "") for k, v in attrs}
        if tag == "link" and "preload" in d.get("rel", "").lower().split() and d.get("as", "").lower() == "font":
            self.preload_fonte.append(d.get("href", ""))
        urls = [d.get("href", "")] if tag == "link" else []
        if tag in self.COM_SRC:
            urls += [d.get("src", "")] + urls_srcset(d.get("srcset", ""))
        urls += re.findall(r"url\(\s*['\"]?([^'\")\s]+)", d.get("style", ""))
        # canonical e hreflang são do próprio site (SITE); qualquer outro absoluto é terceiro
        for url in urls:
            if re.match(r"^(https?:)?//", url, re.I) and not url.startswith(SITE):
                self.externos.append(f"<{tag}> {url}")
        self.classes_fa += [c for c in d.get("class", "").split() if c.startswith("fa-") or c in ("fa", "fas", "fab", "far")]
        if tag in ("img", "source"):
            self.imgs.append((tag, d))
        if tag == "link" and any("icon" in r for r in d.get("rel", "").lower().split()):
            self.icones.append(d.get("href", ""))
        if d.get("fetchpriority", "").lower() == "high":
            self.prioridade_alta += 1
            if d.get("loading", "").lower() == "lazy":
                self.alta_lazy += 1
        # <svg> decorativo é aria-hidden; o que tem sentido é role=img com <title> ou aria-label
        # (components/Icon.astro). O nome só se sabe no </svg>: o <title> é filho.
        if tag == "svg":
            oculto = d.get("aria-hidden", "").lower() == "true"
            self.svgs.append(oculto or (d.get("role") == "img" and bool(d.get("aria-label", "").strip())))
        elif tag == "title" and self.svgs:
            self.svgs[-1] = self.svgs[-1] or "titulo"

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag == "svg":
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == "svg" and self.svgs:
            if not self.svgs.pop():
                self.svgs_sem_nome += 1


for caminho in paginas:
    rel = os.path.relpath(caminho, raiz).replace(os.sep, "/")
    if rel in CONGELADAS:
        continue
    html = ler(caminho)
    r = Recursos()
    r.feed(html)
    # (a) a Inter é do site (astro.config.mjs, `fonts`): Google Fonts bloqueava o render (~830 ms)
    m = RE_FONTE_GOOGLE.search(html)
    if m:
        erros.append(f"{rel}: {m.group(0)} — a fonte é servida pelo site (ADR-006 §3), sem Google Fonts")
    if not r.preload_fonte:
        erros.append(f"{rel}: sem <link rel=\"preload\" as=\"font\"> — o <Font preload> do Base.astro sumiu")
    for href in r.preload_fonte:
        if not href.startswith("/") or href.startswith("//") or not os.path.isfile(p(href.lstrip("/"))):
            erros.append(f"{rel}: preload de fonte {href!r} não é arquivo de {raiz}/")
    # (b) nada de terceiro no carregamento da página; ícone é <svg> do components/Icon.astro
    for x in r.externos:
        erros.append(f"{rel}: {x} — recurso de outra origem (ADR-006 §5: nenhum terceiro em página gerada)")
    if re.search(r"cdnjs", html, re.I):
        erros.append(f"{rel}: menciona cdnjs — o Font Awesome saiu (ADR-006 §4)")
    if r.classes_fa:
        erros.append(f"{rel}: classe(s) do Font Awesome {sorted(set(r.classes_fa))} — ícone é <Icon> (SVG inline, ADR-006 §4)")
    if r.svgs_sem_nome:
        erros.append(f"{rel}: {r.svgs_sem_nome} <svg> sem aria-hidden=\"true\" nem role=\"img\" com <title>/aria-label — use <Icon> (ADR-006 §4)")
    # (c) <img> sai do <Image>/getImage() do astro:assets: WebP com o tamanho de exibição, width e
    # height (sem salto de layout) e nunca o PNG/JPEG de public/assets/ (até 736 KB cada)
    def de_public_assets(u):
        # absoluto (`/assets/x`, `https://…/assets/x`) ou relativo à página (`assets/x`, `../assets/x`)
        u = re.sub(r"^https?://[^/]+", "", u.split("#")[0].split("?")[0])
        if not u or re.match(r"^[a-z][a-z0-9+.-]*:", u, re.I):
            return False
        alvo = u.lstrip("/") if u.startswith("/") else posixpath.normpath(posixpath.join(posixpath.dirname(rel), u))
        return alvo.startswith("assets/")
    for tag, d in r.imgs:
        nome = d.get("src") or d.get("srcset") or "?"
        if tag == "img" and not (d.get("width", "").strip() and d.get("height", "").strip()):
            erros.append(f"{rel}: <img {nome}> sem width e height — use <Image> de astro:assets (ADR-006 §1)")
        for u in [d.get("src", "")] + urls_srcset(d.get("srcset", "")):
            if de_public_assets(u):
                erros.append(f"{rel}: <{tag}> com {u} — imagem exibida sai de src/assets/img/ pelo astro:assets, não de public/assets/ (ADR-006 §2)")
    for href in r.icones:
        if de_public_assets(href):
            erros.append(f"{rel}: ícone {href} — sai do getImage() do Base.astro (48 px), não de public/assets/ (ADR-006 §1)")
    if r.prioridade_alta > 1:
        erros.append(f"{rel}: {r.prioridade_alta} elementos com fetchpriority=\"high\" — no máximo um, o LCP medido (ADR-006 §1)")
    if r.alta_lazy:
        erros.append(f"{rel}: fetchpriority=\"high\" junto de loading=\"lazy\" — o LCP não pode esperar o lazy (ADR-006 §1)")

# ------------------------------------------------------------ 16: sem redirecionamento
# ADR-007 §1, regra x: a língua nunca muda sozinha — nem por script, nem por <meta refresh>. O
# convite (CONGELADAS) fica fora: é congelado byte a byte (D13).
# A expressão (com fronteira de palavra: `geolocation=` passa) é regras_i18n.RE_REDIRECT, provada
# forma a forma em tools/test_regras_i18n.py.
for rel in sorted(arquivos_dist):
    if rel in CONGELADAS or not rel.endswith((".html", ".js")):
        continue
    for trecho in i18n.redirecionamentos(ler(p(rel))):
        erros.append(f"{rel}: `{trecho}` — nada redireciona no site; a sugestão de língua é um link (ADR-007 §1/§7)")

# ------------------------------------------------------------ 17: acessibilidade estrutural
# WP-22. O Lighthouse do CI mede 9 páginas; isto vale para todas as de dist/ fora do convite
# (CONGELADAS, D13). Landmark, ordem de títulos, nome acessível que contém o rótulo visível (WCAG
# 2.5.3, como o `label-content-name-mismatch` do axe) e link para loja/rede social forçado em pt
# numa página de outra língua.
RE_LINK_PT = re.compile(r"[?&](?:amp;)?(hl|locale)=pt(?:[_-]BR)?\b", re.I)


def palavras_axe(texto):
    """Palavras como o axe as compara (`curateTokens`): NFKD, sem acento nem pontuação, sem o que
    está entre parênteses, minúsculas. `English (EN)` → ["english"]: o `EN` some."""
    texto = unicodedata.normalize("NFKD", texto)
    anterior = None
    while anterior != texto:
        anterior, texto = texto, re.sub(r"\([^()]*\)", "", texto)
    texto = "".join(" " if unicodedata.category(c)[0] not in "LN" else c for c in texto)
    return texto.lower().split()


def contem_em_sequencia(nome, rotulo):
    return any(nome[i:i + len(rotulo)] == rotulo for i in range(len(nome) - len(rotulo) + 1))


class Estrutura(HTMLParser):
    """Quantos `<main>`; níveis dos títulos na ordem; (aria-label, texto visível) de cada `<a>` e
    `<button>` com `aria-label`."""

    VAZIOS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.mains, self.titulos, self.rotulos = 0, [], []
        self.pilha = []  # (tag, oculto) de cada elemento aberto
        self.abertos = []  # [tag, aria-label, texto visível, profundidade]

    def oculto(self):
        return bool(self.pilha) and self.pilha[-1][1]

    def handle_starttag(self, tag, attrs):
        d = {k.lower(): (v or "") for k, v in attrs}
        if tag == "main":
            self.mains += 1
        if re.fullmatch(r"h[1-6]", tag):
            self.titulos.append(int(tag[1]))
        if tag in self.VAZIOS:
            return
        esconde = (self.oculto() or tag in ("svg", "script", "style", "template")
                   or d.get("aria-hidden", "").lower() == "true" or "sr-only" in d.get("class", "").split())
        self.pilha.append((tag, esconde))
        if tag in ("a", "button") and d.get("aria-label", "").strip():
            self.abertos.append([tag, d["aria-label"], "", len(self.pilha)])

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.VAZIOS:
            self.handle_endtag(tag)

    def handle_data(self, data):
        if not self.oculto():
            for a in self.abertos:
                a[2] += data

    def handle_endtag(self, tag):
        # fecha-tag sem par (um </p> que o HTML fechou implícito) não esvazia a pilha
        if tag not in (aberto for aberto, _ in self.pilha):
            return
        while self.pilha:
            aberto, _ = self.pilha.pop()
            if self.abertos and self.abertos[-1][3] == len(self.pilha) + 1:
                self.rotulos.append(tuple(self.abertos.pop()[:3]))
            if aberto == tag:
                break


for caminho in paginas:
    rel = os.path.relpath(caminho, raiz).replace(os.sep, "/")
    if rel in CONGELADAS:
        continue
    html = ler(caminho)
    e = Estrutura()
    e.feed(html)
    # (a) um <main> por página: o Lighthouse `landmark-one-main`; dois seria componente com <main>
    # dentro de página que já o tem. Conta só a tag: o site não usa `role="main"`
    if e.mains != 1:
        erros.append(f"{rel}: {e.mains} <main> — toda página tem exatamente um (WP-22)")
    # (b) título sem pular nível na descida (Lighthouse `heading-order`); subir pode pular
    for antes, depois in zip(e.titulos, e.titulos[1:]):
        if depois > antes + 1:
            erros.append(f"{rel}: <h{depois}> logo depois de <h{antes}> — título pula nível (WP-22)")
            break
    # (c) nome acessível contém o texto visível, palavra por palavra (WCAG 2.5.3)
    for tag, rotulo, visivel in e.rotulos:
        v = palavras_axe(visivel)
        if v and not contem_em_sequencia(palavras_axe(rotulo), v):
            erros.append(f"{rel}: <{tag} aria-label=\"{rotulo}\"> com texto visível {visivel.strip()!r}"
                         " — o nome acessível tem de conter o texto visível, fora de parênteses (WCAG 2.5.3, WP-22)")
    # (d) quem lê em outra língua não cai na loja ou na rede social forçada em pt
    if i18n.pagina_de(rel)[0] != "pt":
        for href in re.findall(r'\shref="([^"]*)"', html):
            if RE_LINK_PT.search(href):
                erros.append(f"{rel}: {href} — link com a língua fixa em pt numa página que não é pt (WP-22)")

# (e) estilo ancorado em título legal: o id vem da posição (ADR-007 §6, `secao-2`,
# `secao-9-1`). Um seletor por prefixo do slug antigo (`[id^='secao-91-']`) deixou de casar sem erro
# nenhum no WP-15; aqui todo `[id='secao-…']` de um `[data-doc='<página>']` tem de existir em cada
# língua da página, e prefixo de id de seção e `#secao-…` são proibidos: uma forma só, a que se confere.
# Comentário do CSS não conta; aspas simples, duplas ou nenhuma, tanto faz.
css_global = re.sub(r"/\*.*?\*/", "", ler(os.path.join(REPO, "src", "styles", "global.css")), flags=re.S)
if re.search(r"\[\s*id\s*\^=\s*['\"]?secao-", css_global):
    erros.append("src/styles/global.css: seletor por prefixo de id de seção (`[id^='secao-…']`) — o id"
                 " é da posição; use `[id='secao-N-M']` (ADR-007 §6, WP-22)")
if re.search(r"#secao-", css_global):
    erros.append("src/styles/global.css: seletor `#secao-…` — use `[data-doc='<página>'] [id='secao-N-M']`,"
                 " que o check confere (ADR-007 §6, WP-22)")
RE_DATA_DOC = r"\[\s*data-doc\s*=\s*['\"]?([^'\"\]\s]*)['\"]?\s*\]"
for doc in sorted(set(re.findall(RE_DATA_DOC, css_global))):
    if doc + ".html" not in LEGAL:
        erros.append(f"src/styles/global.css: [data-doc='{doc}'] não é página legal conhecida (LEGAL)")
ancoras = sorted(set(re.findall(
    RE_DATA_DOC + r"[^{},]*?\[\s*id\s*=\s*['\"]?(secao-[^'\"\]\s]*)['\"]?\s*\]", css_global)))
if CAIXAS_LEGAIS and not ancoras:
    erros.append("src/styles/global.css: nenhum seletor `[data-doc='<página>'] … [id='secao-…']` — CAIXAS_LEGAIS"
                 " tem caixas e o check não achou o estilo delas (WP-22)")
# Cada alvo de CAIXAS_LEGAIS tem de ter o seletor dele, e nenhum seletor de caixa fica fora da tabela:
# sem o seletor a caixa some da página e o §12, que só olha o texto, continua verde. O seletor é o
# preâmbulo de uma regra com ao menos uma declaração, partido nas vírgulas, sem aspas e sem espaço em
# volta de `+` e `>`; a forma é única (`:is()` e aninhamento são acusados). Não vê em que `@media`
# a regra está.
seletores_css = {re.sub(r"\s*([+>])\s*", r"\1", re.sub(r"['\"]", "", re.sub(r"\s+", " ", s))).strip()
                 for pre, corpo in re.findall(r"([^{};]+)\{(?=([^{}]*))", css_global) if corpo.strip()
                 for s in pre.split(",")}
caixas_esperadas = {f".legal-corpo[data-doc={doc}] {fim}": descricao
                    for doc in CAIXAS_LEGAIS for descricao, fim in seletores_caixas(doc)}
for seletor, descricao in caixas_esperadas.items():
    if seletor not in seletores_css:
        erros.append(f"src/styles/global.css: nenhum seletor `.legal-corpo{descricao}` com declaração — caixa de"
                     " destaque de CAIXAS_LEGAIS sem estilo (WP-10)")
for seletor in sorted(seletores_css):
    if re.search(r"\[data-doc=[^\]]*\].*\[id=secao-", seletor) and seletor not in caixas_esperadas:
        erros.append(f"src/styles/global.css: seletor `{seletor}` não é de nenhuma caixa de CAIXAS_LEGAIS (WP-10)")
for doc, sid in ancoras:
    if doc + ".html" not in LEGAL:
        continue  # já acusado acima
    for lang in linguas_de(doc + ".html"):
        rel = i18n.arquivo(lang, doc + ".html")
        caminho = os.path.join(raiz, rel)
        if os.path.isfile(caminho) and f'id="{sid}"' not in ler(caminho):
            erros.append(f"src/styles/global.css: [data-doc='{doc}'] [id='{sid}'] não casa — {rel}"
                         f" não tem id=\"{sid}\" (WP-22)")

# ------------------------------------------------------------ 18: CSS sem polyfill abaixo do piso
# ADR-008 §7. O plugin src/styles/sem-polyfill.mjs tira do CSS do Tailwind 4 dois polyfills que só
# valem abaixo do piso da D24. Se um upgrade do Tailwind mudar o formato, o plugin vira no-op calado
# e o CSS bloqueante volta a crescer (CSS-V4-FALLBACKS-01): aqui o marcador de cada um reprova.
RE_POLYFILL_CSS = {
    "@supports (color: color-mix(in lab, red, red))":
        re.compile(r"@supports\s*\(\s*color\s*:\s*color-mix\(\s*in\s+lab\b", re.I),
    "@layer properties { @supports (… margin-trim …) }":
        re.compile(r"@layer\s+properties\s*\{\s*@supports[^{]*margin-trim", re.I),
}
css_publicado = sorted(glob.glob(os.path.join(raiz, "_astro", "*.css")))
if not css_publicado:
    erros.append(f"{raiz}/_astro/: nenhum .css — o CSS do Tailwind não foi publicado onde o §18 procura")
for caminho in css_publicado:
    css = ler(caminho)
    for nome, padrao in RE_POLYFILL_CSS.items():
        if padrao.search(css):
            erros.append(f"{os.path.relpath(caminho, raiz)}: tem `{nome}` — src/styles/sem-polyfill.mjs não"
                         " tirou o polyfill (upgrade do Tailwind? regenere a fixture e rode `npm run test:css`,"
                         " ADR-008 §7)")

# ------------------------------------------------------------ 19: rodapé com as URLs legais de LEGAL
# WP-10 fatia 2. As políticas e os termos saíram da coluna própria e foram para a coluna de cada app
# no Footer; uma lista de app editada sem cuidado tiraria uma URL contratual (ADR-001) do rodapé de
# todas as páginas, sem link quebrado nenhum para o §3 pegar. O href esperado é o do §9: a página
# legal na língua da página, ou a da D23 quando ela não existe nessa língua.
# (RE_FOOTER definido no §14, que também lê o rodapé: sameAs do JSON-LD.)
for caminho in paginas:
    rel = os.path.relpath(caminho, raiz).replace(os.sep, "/")
    if rel in CONGELADAS:
        continue
    lang = i18n.pagina_de(rel)[0]
    rodapes = RE_FOOTER.findall(ler(caminho))
    if not rodapes:
        erros.append(f"{rel}: sem <footer> — as {len(LEGAL)} URLs legais saem do rodapé de toda página (WP-10)")
    for rodape in rodapes:
        hrefs = {h.split("#")[0].split("?")[0] for h in re.findall(r'\shref="([^"]*)"', rodape)}
        for legal in LEGAL:
            esperado = "/" + i18n.arquivo(i18n.lingua_do_link(MAPA, lang, legal), legal)
            if esperado not in hrefs:
                erros.append(f"{rel}: <footer> sem link para {esperado} — o rodapé leva as {len(LEGAL)} URLs legais"
                             " na língua da página (ADR-001, WP-10)")

# ------------------------------------------------------------ 20: Home na partição D12 de hoje
# D31. O build parte os apps com a data dele (`particionarApps`, src/i18n/apps.ts); aqui a mesma
# regra, recalculada em Python com a data de hoje, confere o que foi publicado. Um app vencido que
# ficou na grade (build velho) ou um card fora de ordem reprova.
# (apps.ts já lido antes do §14: `dados_apps`, `ordem_apps`, `erros_apps`.)
hoje, erro_hoje = regras_apps.hoje_de(os.environ)
if erro_hoje:
    erros.append(f"§20: {erro_hoje}")
elif not erros_apps:
    destaque, resto, erros_part = regras_apps.particionar(dados_apps, ordem_apps, hoje)
    erros.extend(f"src/i18n/apps.ts: {e}" for e in erros_part)
    for l in linguas_de("index.html"):
        rel_home = i18n.arquivo(l, "index.html")
        if not os.path.exists(p(rel_home)):
            continue  # ausência já é erro no §7

        def href_de(caminho, l=l):
            return "/" + i18n.arquivo(i18n.lingua_do_link(MAPA, l, caminho), caminho)
        e_home, a_home = regras_apps.confere_home_hoje(rel_home, ler(p(rel_home)), dados_apps, ordem_apps, hoje, href_de)
        erros.extend(e_home if not erros_part else [])
        avisos.extend(a_home)
    avisos.extend(regras_apps.avisos_corte(dados_apps, destaque, hoje))

# ------------------------------------------------------------ 21: atualizadoEm × tag do app
# A data do card ("Última atualização") é a do commit da tag de release no repositório do app. O
# repositório sai de ORIGENS (a tabela única de tools/sync_legal.py). Ausente (o CI): aviso.
for chave in ordem_apps:
    a = dados_apps.get(chave)
    origem = ORIGENS.get(f"{chave}-privacy")
    if not a or not a.get("tag") or not origem:
        if a and not origem:
            erros.append(f"§21: {chave} sem `{chave}-privacy` em ORIGENS de tools/sync_legal.py — de onde vem a tag?")
        continue
    repo = origem[0]
    if not repo_presente(APPS_DIR, repo):
        avisos.append(f"{repo}: origem ausente ({os.path.join(APPS_DIR, repo)}) — tag e atualizadoEm de {a['nome']} não conferidos")
        continue
    repo_dir = os.path.join(APPS_DIR, repo)
    e_tag, a_tag = regras_apps.confere_tag(a["nome"], a["tag"], a["atualizadoEm"], lambda *args, d=repo_dir: git(d, *args), repo_dir)
    erros.extend(e_tag)
    avisos.extend(a_tag)

# ------------------------------------------------------------ 22: _astro/ sem arquivo sem consumidor
# WP-36, ADR-006. O `import.meta.glob` do Base.astro e do LegalLayout.astro importa todo PNG da raiz de
# src/assets/img/ (favicons); o original que nenhuma página transforma vai inteiro para _astro/
# (GHFSOFTWARE-VOLTA-AO-SRC-01). Alcance, não citação solta: arquivo que só outro sem consumidor cita,
# ou que só cita a si mesmo, não conta. O texto é partido nos caracteres que separam nome de arquivo
# numa URL, num atributo, num srcset ou num `url()`: `a.X.png` não vale por `aa.X.png`.
RE_NOME_CITADO = re.compile(r"""[^/\\\s"'`()<>\[\]{}=,;:?#&|]+""")


def nomes_citados(caminho):
    # `errors="replace"`: texto fora de UTF-8 não derruba o relatório inteiro (o nome com hash é ASCII)
    with open(caminho, encoding="utf-8", errors="replace") as f:
        return {unquote(n) for n in RE_NOME_CITADO.findall(f.read())}


sem_consumidor, a_ler = {}, []  # caminho relativo → caminho em disco; textos por ler
for pasta, _, arqs in os.walk(raiz):
    for nome in arqs:
        c = os.path.join(pasta, nome)
        rel = os.path.relpath(c, raiz).replace(os.sep, "/")
        if rel.startswith("_astro/"):
            sem_consumidor[rel] = c
        elif nome.endswith((".html", ".css", ".js", ".xml", ".txt")):
            a_ler.append(c)
while a_ler:
    citados = nomes_citados(a_ler.pop())
    for rel in [r for r in sem_consumidor if posixpath.basename(r) in citados]:
        c = sem_consumidor.pop(rel)
        if rel.endswith((".css", ".js")):
            a_ler.append(c)
for rel, c in sorted(sem_consumidor.items()):
    erros.append(f"{rel}: {os.path.getsize(c)} bytes sem consumidor — nem as páginas nem o CSS/JS que elas citam o"
                 " citam (causa provável: original em src/assets/img/ que nenhuma página transforma; WP-36, ADR-006)")

# ------------------------------------------------------------ resultado
print(f"páginas: {len(paginas)} | links locais verificados: {n_links}")
for a in avisos:
    print(f"⚠️  {a}")
if erros:
    print(f"\n❌ {len(erros)} erro(s):\n")
    for e in erros:
        print(f"  • {e}")
    sys.exit(1)
print("✅ site consistente")
