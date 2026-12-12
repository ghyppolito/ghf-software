---
id: WP-33
titulo: A landing do LottoExpert vende o que o app 2.07.02 vende, sem conferência paga, ROI nem Algoritmo Especialista
area: landing
status: done
depende_de: []
adr: [ADR-007]
spec: ""
decisoes: [D25, D36]
tamanho: M
risco: medio
visual: true
branch: feat/wp-33-copy-lottoexpert-2-07-02
---

# WP-33 — A landing do LottoExpert vende o que o app 2.07.02 vende, sem conferência paga, ROI nem "Algoritmo Especialista"

**Depende de:** — · **Achados roteados:** nenhum (os desta escrita vão para o repositório do app:
`LOTTO-ASO-DESATUALIZADO-2-07-01`, `LOTTO-PRIVACY-RESUMO-NOME-ANTIGO-01`)

**Base:** a branch sai de `feat/wp-08-layout-unico`, a integração do deploy único (D13), como o
WP-32. Hoje o `master` serve a página antiga (D36 (d)), e a landing nova só existe na integração. O PR
mira `feat/wp-08-layout-unico`. A posição na `SEQUENCIA` é do usuário.

**Par:** este WP cuida da **copy**. As capturas em tema claro são do WP-34. A divisão e o motivo estão
no fim deste arquivo.

**Objetivo:** a landing do LottoExpert, em pt e em en, deixa de dizer que a conferência é do plano
pago, deixa de prometer ROI e passa a chamar o benefício pago de "Resumo do sorteio", como o app
2.07.02. O `check_site.py` passa a reprovar a volta dessas frases.

**Contexto** (medido em 2026-11-29, branch `docs/handoff-2026-11-25`, que contém
`feat/wp-08-layout-unico`):

- **Pedido do usuário (2026-11-29):** "rever as páginas do LottoExpert no site contra as mudanças que
  ele fez no app por recomendação dos agentes de compliance de publicidade". Versão-alvo: **2.07.02**,
  correção do usuário. O app é `../lotto-expert` em `origin/develop`, que está em `223f5ffb`. O
  `versionName "2.07.02"` vem de `c6ed3e9b` (`app/build.gradle.kts:31`), e o merge é `54759a2f` (PR #370).
  Não existe tag `v2.07.01` nem `v2.07.02`; a última tag é `v2.07.00` (`5dc792d7`). O checkout local do
  app está atrás: leia por `git -C ../lotto-expert show <commit>:<arquivo>`, sem checkout nem pull.
- **A régua do app, extraída dos commits e das guardas:**
  - **2.07.00: a conferência é de todos, e o Premium vende o resumo.** Commits `9ce488c3` (WP-216),
    `336e6a9a` (WP-218), `04033ed4` (WP-219) e `346c3dbb`. A guarda é
    `app/src/test/java/br/com/ghfsoftware/lottoexpert/ui/components/ConferenciaGratuitaCopyTest.kt`:
    - `formasProibidas` reprova "premium confere", "no premium, o app confere", "só/apenas (no) premium"
      e "Conferência automática" como título ou começo de um benefício;
    - `NOMES_ANTIGOS_DO_RESUMO` reprova "resumo da conferência" e "resumo de acertos";
    - `TERMO_CONFERENCIA` reprova "conferência automática" como nome de benefício. No meio de um texto,
      o termo é aceito: é o O1 do onboarding.
    - Textos aprovados no app (2.07.02, `c6ed3e9b`):
      - `PaywallBottomSheet.kt:101` (P1): "Resumo do sorteio por notificação".
      - `:102` (P2): "O app já confere seus jogos sozinho, também na versão gratuita. No Premium, após
        cada sorteio chega uma notificação por loteria com os acertos e o valor do prêmio das suas
        participações, sem precisar abrir o app."
      - `:157` (P3): "Resumo do sorteio: notificação com acertos e valor do prêmio".
      - Perk `domain/journey/PremiumJourney.kt:61-62`: "Resumo do sorteio".
    - O aviso sem prêmio não chama para a próxima aposta (WP-219). O site não tem esse aviso.
  - **2.07.01: o paywall e as telas de anúncio saem do vocabulário de aposta.** O commit `175fdb1a` é
    só o bump. O conteúdo está em `50cea9e2` (WP-220, D68–D71 do app) e `8696060c` (WP-221, D72). A
    guarda é `app/src/test/java/br/com/ghfsoftware/lottoexpert/ui/screens/AdScreensCopyComplianceTest.kt`
    (em `c6ed3e9b`, `:606-618`):
    - `TERMOS_TRECHO`: "qual sua aposta", "jogar agora", "apostador", "fezinha", "boa sorte", "divida a
      sorte", "especialista", "dezenas quentes", "retorno simulado" (só no painel; o Simulador mantém o
      termo pela D69) e "lucro";
    - `TERMOS_PALAVRA`: `roi` e `sorte`, como palavra inteira;
    - exceções: "Dia de Sorte" e "Mês de Sorte";
    - fora da lista, por decisão: `garant`, `acumul`, `estimativa`, "prêmio estimado" e valor em reais
      (D68, D70 e D71 do app).
    - O paywall trocou "Algoritmo Especialista completo" por "Todas as 9 loterias" (`:46`) e "total
      apostado × prêmios, ROI" por "Quanto você gastou e recebeu: evolução mensal e desempenho por
      loteria — cresce a cada concurso registrado." (`:117`) e por "Meu desempenho: gastos, prêmios e
      evolução" (`:158`).
  - **2.07.02: os PDFs se apresentam como utilitário.** O commit `c6ed3e9b` é o bump, e o conteúdo está
    em `9e7fcc22` (WP-222, D73). Nas saídas do app entram também `TERMOS_SAIDA_EXTRA`: "algoritmo" e
    "para apostas". A tagline passou a ser "Conferência e organização de jogos das loterias brasileiras".
- **O que o site diz hoje e a régua reprova** (`src/i18n/lottoexpert.ts`; o `dist/` de 2026-11-25
  confirma o que é publicado):
  1. `:94` (pt) e `:280` (en), cartão "Conferência dos jogos": "No plano gratuito você confere
     manualmente; no Pro, a conferência é automática após o sorteio, com notificação do resultado". É
     falso desde a 2.07.00, porque o grátis também confere sozinho.
  2. `:172` (pt) e `:358` (en), tabela: "Conferência das Participações | Manual | Automática
     pós-sorteio" e "Participation Verification | Manual | Automatic post-draw". Publicado em
     `dist/lottoexpert.html`.
  3. `:109` (pt) e `:295` (en), Meu Desempenho: "total apostado, prêmios, saldo real e ROI" e "total
     wagered, prizes, real balance and ROI". Publicado.
  4. `:173` (pt) e `:359` (en), tabela: `Dashboard "Meu Desempenho" (ROI & Saldo)` e `"My Performance"
     Dashboard (ROI & Balance)`. Publicado.
  5. `:44` (pt) e `:230` (en), `resumo.descricao`: "simulação de ROI histórico". Não é publicado: o card
     da Home lê só `tag` e `curta` (`:8`, `src/i18n/landing.ts:86`). Mesmo assim é fonte, e a regra nova
     a lê.
  6. `:49` (pt) e `:235` (en), lead: "conferência automática" e "automatic result checking". A frase é
     **verdadeira** pela régua nova (LC:17; P2), não é vendida como paga e tem o termo no meio do
     texto, o que a guarda do app aceita. A D36 (a1) a mantém.
  - Sem ocorrência na landing nem na Home (varredura normalizada em `lottoexpert.ts`, `home.ts`,
    `apps.ts`, `Home.astro`, `LottoExpert.astro` e `PaginaLottoExpert.astro`): "especialista", "expert
    algorithm", "algoritmo", "apostador", "fezinha", "boa sorte", "dezenas quentes", "jogar agora" e
    "resumo da conferência/de acertos". "sorte" só aparece em "Dia de Sorte". Há "lucro" e "profit" em
    `:57` e `:243`, numa ressalva de jogo responsável (D36 (b)), e "estilo de aposta" em `:138` e
    `:324` (D36 (c)).
- **A origem da copy nova é o código do app, não o ASO.** `../lotto-expert/docs/ASO_METADATA.md` está
  em `c7f11f0a` (2026-08-08), com "Conferência Automática" em `:31` e `:43` e ROI em `:47`. Isso é risco
  de deriva: a próxima revisão da landing contra o ASO traria de volta o texto antigo. O achado
  `LOTTO-ASO-DESATUALIZADO-2-07-01` vai para o repositório do app. O cabeçalho de `lottoexpert.ts`
  (`:1-29`) passa a citar o commit do app como origem das frases trocadas (D25).
- **Nome do plano.** O site diz "Pro", e o app diz "Premium". A troca foi resposta do usuário em
  2026-11-24 (`WP-10:405`; `lottoexpert.ts:18`, `:24-27`). As guardas novas não falam do nome do plano,
  e este WP não o muda. Os textos de origem entram com "Premium" trocado por "Pro", como o resto da
  página. O texto legal não muda e não é deste WP.
- **Régua no `check_site.py`.** O §5 (`tools/check_site.py:233-240`, `COPY_PROIBIDA`; laço em
  `:567-578`) só cobre jogo responsável e lê também o texto legal (`FONTES_LOTTO`, `:247-251`). O
  legal espelhado tem "conferência automática" e "algoritmo" (`lottoexpert-privacy.pt.md:34`, `:47`,
  `:157`; `lottoexpert-terms.pt.md:84`), e o site não o redige. Por isso a regra nova é uma **lista à
  parte**, que só vale para a copy de produto. Ela lê `FONTES_LOTTO` sem `src/content/legal/` e o HTML
  publicado da landing e da Home em pt e en, sem as legais e sem o convite, que é `CONGELADAS` e não tem
  nenhum dos termos.

**Ler antes:** a D36 decidida e a D25 em `decisoes.md`; o ADR-007 §1–2 (en é espelho completo);
`src/i18n/lottoexpert.ts:1-29` (origens) e as linhas citadas acima; `tools/check_site.py` §5; e,
de `../lotto-expert` em `c6ed3e9b`, `ConferenciaGratuitaCopyTest.kt:591-640`,
`AdScreensCopyComplianceTest.kt:1-40` e `:602-630` e `PaywallBottomSheet.kt:44-165`.

**Arquivos-alvo:** `src/i18n/lottoexpert.ts`, `tools/check_site.py` e `src/i18n/apps.ts` (só `tag` e `atualizadoEm` do LottoExpert, achado `APPS-TAG-LOTTO-01`: usar a tag mais recente existente no pré-voo). Se a D36 (a1) acrescentar uma
linha à tabela, também os índices `principais` do mesmo arquivo (`:166` pt, `:352` en). Nada em `src/content/legal/`,
`public/` ou `tools/contrato.sha256`.

**Passos:**
1. Pré-voo: a D36 está decidida. `git -C ../lotto-expert log -1 origin/develop` ainda tem
   `versionName "2.07.02"`. Se houver versão nova, reler as duas guardas e parar se a régua mudou.
2. **Teste vermelho primeiro.** O `check_site.py` §5 ganha `COPY_PUBLICIDADE_LOTTO`, sem tocar em
   `COPY_PROIBIDA`. A comparação ignora caixa e acento, e a lista só cresce, como a outra. Ela cobre:
   - `\broi\b`;
   - "especialista" e "expert algorithm";
   - "apostador" e "bettor";
   - "fezinha";
   - "boa sorte" e "good luck";
   - "dezenas quentes" e "hot numbers";
   - "resumo da conferência" e "resumo de acertos";
   - "conferência"/"checking" vendida como do plano pago: "Pro"/"Premium" e "confer…/check…
     autom…/automatic" na mesma frase, e a célula "Manual" ao lado de "Automátic…" na linha de
     conferência da tabela.
   A regra vale para as fontes e para o HTML publicado dos itens descritos no contexto. Rode o
   `check_site.py` antes do passo 3 e registre a saída: ele precisa falhar nos itens 1–5 do contexto
   e não pode falhar no lead (item 6), no `:57`/`:243` (se a D36 (b1)) nem no legal.
3. Trocar os textos pela D36 (a), em pt e en no mesmo commit (ADR-007), e atualizar o cabeçalho de
   origens com `arquivo:linha@c6ed3e9b` de cada frase.
4. `/verify`. Depois, o roteiro do navegador.

**Critérios de aceite:**
- `npm run build && python3 tools/check_site.py` verde, com a regra nova. A saída do passo 2 (vermelha,
  com os itens 1–5 de pt e en) está colada no WP.
- Prova da regra: reintroduzir uma por vez, numa cópia de trabalho, as frases antigas dos itens 1–4
  (pt e en) faz o `check_site.py` falhar com `arquivo:linha`. Desfeito, ele volta a passar. Os comandos
  e as saídas ficam no WP.
- `grep -niE "\bROI\b|Automática pós-sorteio|Automatic post-draw|confere manualmente|check manually" src/i18n/lottoexpert.ts dist/lottoexpert.html dist/en/lottoexpert.html`
  não acha nada.
- Cada frase trocada tem origem no cabeçalho (`arquivo:linha@c6ed3e9b`), e o en de cada uma existe
  (`python3 -B -m unittest tools/test_regras_i18n.py tools/test_regras_apps.py` verde).
- `cd dist && sha256sum --quiet -c ../tools/contrato.sha256` verde, `npx html-validate 'dist/**/*.html'`
  verde e `git diff --stat` só com os arquivos-alvo.

**Só no navegador:** `python3 -m http.server 8080 -d dist`, em `/lottoexpert.html` e
`/en/lottoexpert.html`:
- a 360 e a 1280 px, o cartão "Conferência dos jogos" e o "Meu Desempenho" com o texto novo, sem
  estourar o cartão;
- a tabela de planos a 360 px, com as linhas novas legíveis e as linhas `principais` certas (sem a
  linha errada promovida ou escondida pelo deslocamento do índice);
- em en, nenhum trecho em pt.
O usuário reporta. Sem o relato, o WP não fecha.

**Risco:** médio. Não é texto legal nem URL contratual, mas é copy de produto sob uma régua de
publicidade.
- Se o índice de `principais` deslocar, uma linha errada aparece no resumo da tabela.
- Uma regex larga demais pode reprovar o lead verdadeiro ou o legal espelhado. Os casos que precisam
  passar estão no passo 2.
- O site em produção (`master`) segue com a copy antiga até o deploy único (D36 (d)).

**Por que dois WPs (WP-33 e WP-34):**
- As dependências diferem. A copy pode ser feita agora, com origem no código do app. As capturas
  esperam o aparelho do usuário.
- Num WP só, a correção de compliance esperaria as fotos.
- Os critérios também diferem: a copy se prova por `check_site.py`; o tema claro se prova pela
  luminância e pelo olho do usuário.
- Os dois tocam `src/i18n/lottoexpert.ts`: o WP-34 só nos `alt`. Quem entrar depois rebaseia.

---

## Estado (2026-11-29): done

Commits: `57ae4dd` (início), `d92332b` (implementação), `feaaacf` (correções da auditoria). Status
`doing` porque `visual: true` e o usuário ainda não reportou o que viu. Vai ao ar no deploy único (D36 (d)).

**Veredito do `site-arquiteto`:** APROVADO. Origem `@c6ed3e9b` (2.07.02, ancestral de `origin/develop`
`223f5ffb`, sem diff em `app/src/main`): `PaywallBottomSheet.kt:101`, `:102`, `:117`, `:158`,
`PremiumJourney.kt:61` e `LottoExpertContent.md:17@7826e93e`. `site-ux` (DESENHAR) dispensado: sem
componente nem token novo.

**Prova vermelho para verde:**
- Com a copy antiga, a regra deu 18 erros (pt e en: `lottoexpert.ts:44,94,109,172,173,230,280,295,358,359`
  e o HTML de pt e en). Depois da troca, verde.
- Mutação frase a frase: todas as frases antigas falham.
- Após o endurecimento da auditoria: a mutação dá 8 erros (fonte `:108`/`:295` frase, `:186`/`:373` tabela,
  HTML pt e en). A injeção no `dist` de `<p>No <strong>Pro</strong>, a conferência é automática</p>` e a
  de uma meta description reprovam. A sondagem de frases legítimas deu 0 falhas.
- `PUBLICIDADE_FRASE`: as duas regex antigas foram trocadas por lookaheads, que são superconjunto (qualquer
  ordem, sem limite de distância na frase). A cobertura só cresceu.

**Tabela de planos:** 21 linhas em pt e en; `principais` = [0,1,2,3,4,5,6,15,19]; 9 na principal e 12 em
"Ver tabela completa", sem repetição nem ausência.

**Decisões do usuário durante a auditoria (2026-11-29, complemento da D36):**
1. As linhas da tabela vindas do app usam Title Case como as demais, com o mesmo nome do item de `todas`:
   "Conferência dos Jogos"/"Ticket Checking", "Resumo do Sorteio por Notificação"/"Draw Summary by
   Notification", "Meu Desempenho (Gastos, Prêmios e Evolução)"/"My Performance (Spending, Prizes and Evolution)".
2. O rótulo "Resumo do sorteio" fica (nome do app, WP-216), sem explicação no rótulo.
3. "aposta(s)" no lugar de venda fica neste WP (nota para o app: `LOTTO-VOCAB-APOSTA-VENDA-01`).

**`apps.ts`:** tag `v2.07.00`, `2026-11-26` (tag anotada, a mais nova; não há `v2.07.01` nem `v2.07.02`).

**`/verify`:** build, `check_site.py` (28 páginas, 808 links), contrato, html-validate, unittest 43 e
`test:css` 21/0 passaram. `lychee` não está instalado: **não verificado** (o CI cobre).

**Auditoria:** `site-qa`, `site-seo-perf` e `site-ux` sem achado alto. SEO: `head` e JSON-LD idênticos à
base; `/lottoexpert.html` +355 B cru / +184 B gzip (12033); en +73 B gzip; orçamento folgado.

**Triagem:** `APPS-TAG-LOTTO-01` resolvido (`d92332b`); cinco notas em `achados-novos.md`
(`LOTTO-VOCAB-APOSTA-VENDA-01`, `LOTTO-TAG-2-07-02-AUSENTE-01`, `COPY-PUBLICIDADE-SEM-UNITTEST-01`,
`COPY-PUBLICIDADE-LACUNAS-01`, `COPY-PUBLICIDADE-FONTE-POR-LINHA-01`).

**Falta (usuário), depois de `npm run build` e `python3 -m http.server 8080 -d dist`:**
1. `/lottoexpert.html` e `/en/lottoexpert.html`, a 360 e 1280 px: em "Ver todas as funcionalidades",
   "Conferência dos jogos"/"Ticket checking" e "Meu Desempenho"/"My Performance" com o texto novo, legíveis,
   sem estourar.
2. Tabela de planos a 360 px: 9 linhas na ordem Loterias, Gerador, Fechamento, Scanner, Conferência dos
   Jogos (Automática/Automática), Resumo do Sorteio por Notificação (Não incluído/Incluído), Meu Desempenho
   (Gastos, Prêmios e Evolução), Bolões Simultâneos, Backup; rolagem lateral com foco visível; "Ver tabela
   completa" com 12 linhas.
3. Home `/` e `/en/`: card do LottoExpert com "Atualizado: 26 de nov. de 2026" (en: Nov 26, 2026). A Home
   não mostra a versão; `tag` em `apps.ts` só ancora a data.
4. en sem nenhum trecho em pt.

**Fechamento (2026-11-29):** PR #63 mesclado (`c917459`); CI do #37 verde (run 46320473400: `plano`,
`site` com `lychee`, `lighthouse`). O usuário navegou o site todo servido de `dist/` no `c917459` e reportou o
checklist acima ok. WP fechado (`done`).

Publicado em 2026-12-05 (PR #96, `develop → master`).
