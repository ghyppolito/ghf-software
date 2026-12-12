---
id: WP-38
titulo: O plano pago do LottoExpert tem na landing o nome decidido na D38
area: landing
status: done
depende_de: []
adr: [ADR-007]
spec: ""
decisoes: [D25, D36, D38]
tamanho: S
risco: medio
visual: true
branch: feat/wp-38-nome-do-plano-lottoexpert
---

# WP-38 — O plano pago do LottoExpert tem na landing o nome decidido na D38

**Depende de:** — (D38 decidida em 2026-12-01; o WP não espera versão do app, a publicação sim: "Filtros Avançados" só existe na 2.08.00, e a D44 garante). ·
**Achados roteados:** nenhum. Relacionado: `LOTTO-APP-PRO-PREMIUM-MISTO-01` (`nota`, repositório do app).

**Objetivo:** a landing do LottoExpert, em pt e em en, usa um nome só para o plano pago, o da D38, e o
`check_site.py` reprova o outro. Se a D38 escolher (b), não há edição: o WP fecha `done` com a decisão
registrada, e o WP-37 fica livre.

**Contexto** (conferido em 2026-11-30: site em `cb04b49`; app em `2cf6f1ee`, mesmo código da 2.07.02):

- **Pedido do usuário (2026-11-30):** "a menção a Premium e Pro pode confundir"; propenso a "Premium", mas
  vai analisar no código do app. A troca para "Pro" também foi dele: 2026-11-24 (WP-10:415, "Pro, e não
  Premium, na landing") e D36 (a1). Reverter é decisão dele.
- **O que o app usa.** Os três nomes convivem, com papéis diferentes:
  - **Premium** é o nome do plano: 97 linhas Kotlin com literal "…Premium…" em `app/src/main`, o paywall
    inteiro (`PaywallBottomSheet.kt`), a ficha ("PLANOS PREMIUM", ASO) e o texto legal.
  - **PRO** é o selo do que está trancado: `res/values/strings.xml:106` (`badge_pro`), `ProBadge` em
    `VolanteBadges.kt:38`, nos cartões da Home e do painel. Com o plano ativo, o selo é "PREMIUM"
    (`LotteryDashboardScreen.kt`, KDoc de `DashboardActionCard`).
  - **"Filtros Pro"** é nome de recurso: `PaywallBottomSheet.kt:156`, `GeneratorScreen.kt:693` e `:961`,
    `GOOGLE_PLAY_POLITICAS.md:332`, README.
- **O texto legal no site (espelho) usa "Premium":** 12 linhas em `lottoexpert-privacy.{pt,en}.md` e 7 em
  `lottoexpert-terms.{pt,en}.md`. Não muda em nenhuma opção. A nota dos planos da landing linka os termos.
- **Inventário em `src/i18n/lottoexpert.ts`** (31 linhas com `Pro`: 5 de comentário, 13 pt, 13 en):

  | Chave | pt | en |
  |---|---|---|
  | `hero.meta` ("plano Pro opcional") | `:63` | `:252` |
  | `funcionalidades` fechamento, `etiqueta.texto` | `:71` | `:260` |
  | `funcionalidades` bolão, descrição "(Pro)" | `:78` | `:267` |
  | `funcionalidades` scanner, descrição (o WP-37 troca a frase) | `:85` | `:274` |
  | `todas` Teimosinha, descrição | `:104` | `:293` |
  | `todas` Conferência dos jogos, descrição (D36 a1) | `:109` | `:298` |
  | `todas` Meu Desempenho, `etiqueta.texto` | `:125` | `:314` |
  | `todas` Backup, `etiqueta.texto` | `:131` | `:320` |
  | `planos.comparacao.colPago` (alimenta o `aria-label` da tabela, `PlanosNiveis.astro:34`) | `:179` | `:368` |
  | `planos.comparacao.linhas` "Filtros Pro no Gerador" | `:193` | `:382` |
  | `privacidade` ("backup Pro") | `:208` | `:397` |
  | `faq` "Meus jogos ficam seguros" | `:218` | `:407` |
  | `faq` "plano vitalício" | `:232` | `:421` |

  Comentários a atualizar: `:18`, `:20`, `:29`, `:37`, `:38`.
- **Só rótulo, não chave:** `etiqueta.pro: true` (`src/i18n/landing.ts:18`) é um booleano visual, "etiqueta
  do plano pago, no acento do app", compartilhado pelas 4 landings. Não é renomeado. `nav_gratis_pro` e
  `freepro` ("Grátis e Pro") só aparecem em `tipo: 'gratis-pro'` (TopoWalk); o LottoExpert é `niveis`.
- **Não muda:** TopoWalk ("TopoWalk Pro" é outro produto, `topowalk.ts`), EclipseGo, Pole Position, texto
  legal, JSON-LD (sem preço nem nome do plano; `apps.ts:6-7` é comentário), `home.ts`, convite.
- **`check_site.py`:** `PUBLICIDADE_FRASE` já aceita `(pro|premium)` nos seis padrões. Trocar "Pro" por
  "Premium" em `lottoexpert.ts` dá **0 erro** em `publicidade_lotto` (medido em 2026-11-30). Nenhuma regra
  exige "Pro". `tools/fixtures/landing/valido.json` usa "Pro" como dado neutro e não muda.
- **Capturas:** `hero.png` mostra o selo **PRO** nos 7 cartões trancados (não "PREMIUM"). Nenhuma outra
  captura nem a og mostra as palavras. Com "Premium" na página, o hero segue com PRO, porque é o app real
  (D26: não se edita). Só o app muda isso.
  *(Emenda 2026-12-01, vence o item "Capturas" e o do selo PRO acima: a 2.08.00 tirou o selo PRO dos cartões da Home, D77 do app. O
  `hero.png` fica desatualizado e a captura nova é do WP-37, não deste. Os "7 cartões" e o "Com o plano ativo, o selo é PREMIUM"
  descrevem a 2.07.02.)*

**Ler antes:** D38 e D36 em `decisoes.md`; `src/i18n/lottoexpert.ts` (cabeçalho e as linhas da tabela);
`tools/check_site.py` §5; ADR-007 §1–2.

**Arquivos-alvo:** `src/i18n/lottoexpert.ts` e `tools/check_site.py`.

**Condições do arquiteto (2026-12-01, pré-código; aprovado; prevalecem sobre o texto abaixo):** sem exceção na regra (26 linhas na fonte: 24
viram "Premium", `:193` e `:382` viram "Filtros Avançados" / "Advanced Filters"); vermelho esperado 26 na fonte + 15 unidades no HTML pt + 15 no en.
*(Medido em 2026-12-01: com `\bPro\b`, 26 + 15 + 15; a etiqueta do fechamento sai colada, "01Pro", e escapava. A regra ficou
`Pro(?![a-zà-ÿ])`: vermelho 26 + 16 + 16, 58 erros; com a copy nova, 0.)*
Constante e lista próprias em `check_site.py` §5 (`\bPro\b`, sensível a caixa; fora de `COPY_PUBLICIDADE_LOTTO` e de `FONTES_PUBLICIDADE_LOTTO`;
comentários `//` fora; HTML por `publicidade_html`; páginas por `i18n`; a Home fica fora) e uma linha no JSON-LD do §14; docstring do §5.
`etiqueta.pro` intocado. Mutações a mais: "Pro" no JSON-LD da landing reprova; "Pro" na landing do TopoWalk não é acusado. No app 2.08.00 não há selo
PRO na Home (D77 do app): o `hero.png` fica desatualizado e é do WP-37 (captura nova, D26), não deste; o hero com PRO no navegador é o esperado até lá.

**Passos** (D38 (a1); (a2) e (c) mudam só a lista de chaves, conforme o registro da decisão):
1. Pré-voo: D38 decidida. Reconferir as linhas acima e o nome do plano no app (`origin/develop`).
2. **Teste vermelho primeiro.** Regra em `check_site.py` §5 sobre a fonte `src/i18n/lottoexpert.ts` (fora
   dos comentários) e os HTML da landing pt e en: `\bPro\b` reprova, exceto "Filtros Pro" e "Pro Filters".
   Sem caixa alta: "PRO" não é alvo. Registrar a saída vermelha: 24 linhas na fonte (26 menos as duas de
   "Filtros Pro").
   *(Emenda 2026-12-01, vale o registro do arquiteto: sem exceção; regra `Pro(?![a-zà-ÿ])`; vermelho 26 na fonte + 16 + 16 no HTML,
   0 depois. "26 linhas" e "24" abaixo estão superados.)*
3. Trocar o nome nas 24 linhas, pt e en no mesmo commit; o resto de cada frase fica igual. Com isso as
   frases de origem do app voltam ao literal (P2, LC §12). *(Emenda 2026-12-01: são 24 linhas "Premium" e 2 de "Filtros Avançados" /
   "Advanced Filters", ver passo 4.)* Gramática: "plano Premium opcional", "no
   Premium, até 12", "o backup Premium", "an optional Premium plan", "on Premium".
4. "Filtros Pro no Gerador" / "Pro Filters in Generator": fica, é nome de recurso do app, salvo se a D38
   disser outra coisa.
   *(Emenda 2026-12-01, D38: na `v2.08.00` o recurso é "Filtros Avançados". O usuário confirmou em
   2026-12-01: "Filtros Avançados" / "Advanced Filters". Cai a exceção da regra no passo 2; as contagens de 24 e 2 linhas passam a 26 e 0.)*
5. Comentários do cabeçalho: sai "Premium trocado por Pro"; entra a D38.
6. `/verify` e navegador.

**Critérios de aceite:**
- `npm run build && python3 tools/check_site.py` verde, com a regra; a saída vermelha está no WP.
- `grep -nw Pro src/i18n/lottoexpert.ts | grep -vE ':\s*//'` não dá linha nenhuma *(emenda 2026-12-01, D38; antes: as 2 de "Filtros Pro")*.
- **Mutações** (uma por vez, reprova e volta): `colPago: 'Pro'` em pt; em en; uma etiqueta; "acesso Pro" na
  FAQ. E "Filtros Pro no Gerador" também reprova *(emenda 2026-12-01, D38; antes tinha de passar)*.
- `git diff -U0 src/i18n/lottoexpert.ts`, com "Premium" trocado de volta por "Pro", não deixa diferença
  fora dos comentários, salvo as 2 linhas de "Filtros Avançados" / "Advanced Filters" *(emenda 2026-12-01, D38)*: nenhuma outra palavra mudou.
- `dist/topowalk.html` e `dist/en/topowalk.html` com `sha256sum` igual ao build da base, e o mesmo nas
  legais do LottoExpert.
- `npm run test:landing`, unittest de i18n e apps, `contrato.sha256`, html-validate verdes; `git diff
  --stat` só com os arquivos-alvo.

**Só no navegador:** `/lottoexpert.html` e `/en/lottoexpert.html` a 360, 768 e 1280 px: a etiqueta mais
longa nos cartões e em "Ver todas" sem quebrar o título; a coluna paga da tabela a 360 px (o cabeçalho
"Premium" é mais largo que "Pro"; a rolagem e a sombra seguem); o hero com a nova meta numa linha legível,
ao lado da captura que mostra "PRO". O usuário reporta.

**Risco:** médio: é copy de venda sob a régua de publicidade, e reverte uma resposta anterior do usuário
(D36 (a1)); sem a D38 registrada, não se faz. Regex larga demais pode pegar "Filtros Pro": caso no passo 2.
*(Emenda 2026-12-01: sem exceção, "Filtros Pro" também reprova; o risco virou regex curta demais, "01Pro" escapava de `\bPro\b`.)*

**Encadeamento com o WP-37:** este vem antes. São dois porque os portões diferem (aqui a decisão; lá a
2.08.00 na Play), como no par WP-33/WP-34. Tocam o mesmo dicionário, e só `:85`/`:274` nas duas passadas;
a linha da tabela do scanner só muda no WP-37.

**Fora de escopo:** "Filtros Pro", selo PRO e qualquer nome **no app**; ficha da Play; anúncios; texto
legal; renomear `etiqueta.pro`.

## Estado da implementação (2026-12-01)

Emenda datada; os critérios não mudaram. **`done` em 2026-12-01:** PR #82 mesclado (`cf87d5d`); CI do #37 verde em `0216970` (run 46670300706,
`plano`, `site` e `lighthouse`); navegador reportado pelo usuário: "naveguei, tudo ok", com o roteiro a 360, 768 e 1280 px, pt e en, dito a ele
antes (item 2: cabeçalho "Premi" a 360 px). No ar só no deploy único (D44).

- **Código** (`fade8d0`, `193a8e9`, branch `feat/wp-38-nome-do-plano-lottoexpert`, PR #82): `lottoexpert.ts` e `check_site.py` §5, mais a
  linha no JSON-LD do §14.
- **Vermelho antes:** 26 linhas na fonte + 16 unidades no HTML pt + 16 no en (58 erros; com `\bPro\b` eram 26 + 15 + 15, e "01Pro" da
  etiqueta do fechamento escapava, por isso `Pro(?![a-zà-ÿ])`). Depois da copy nova: 0.
- **Mutações:** todas reprovam, a do fechamento ("01Pro") incluída; "Pro" na landing do TopoWalk não é acusado.
- **`dist/`:** só `lottoexpert.html` e `en/lottoexpert.html` mudam (+67 e +65 bytes); `<head>` e JSON-LD iguais.
- **Auditoria** (`site-qa`, `site-seo-perf`): sem achado alto ou médio.
- **Medido a 360 px:** o cabeçalho da coluna paga aparece cortado ("Premi"). A coluna já era cortada na base, com "Pro" menos largo;
  `TABELA-PLANOS-360-CABECALHO-01`, aceito no relato do usuário (2026-12-01).
- **Resíduos roteados** (`achados-novos.md`): `LOTTO-HERO-SELO-PRO-01`, `LOTTO-README-FILTROS-PRO-01`, `PLANOSNIVEIS-COMENTARIO-PRO-01`
  (WP-37); `TABELA-PLANOS-360-CABECALHO-01` (este WP); `OVERFLOW-LANDING-1PX` (WP-10 é `done`: ver a tabela).

Publicado em 2026-12-05 (PR #96, `develop → master`).
