---
id: WP-37
titulo: A landing do LottoExpert diz que o scanner é livre na Mega-Sena e na Lotofácil, como o app 2.08.00
area: landing
status: done
depende_de: [WP-38]
adr: [ADR-006, ADR-007]
spec: ""
decisoes: [D25, D26, D35, D38, D39, D44, D45]
tamanho: M
risco: medio
visual: true
branch: feat/wp-37-scanner-livre-lottoexpert
---

# WP-37 — A landing do LottoExpert diz que o scanner é livre na Mega-Sena e na Lotofácil, como o app 2.08.00

**Depende de:** WP-38 (nome do plano: as frases daqui citam o plano pago; fazer depois evita escrever a
mesma linha da tabela duas vezes). O **app 2.08.00 na produção da Play com 100% do rollout** (WP-225 do
app) é portão do `/release`, não do código nem do merge na integração (D45). · **Achados roteados:** nenhum. Relacionados, sem mudar de dono:
`LOTTO-ASO-DESATUALIZADO-2-07-01`, `LOTTO-TAG-2-07-02-AUSENTE-01`, `COPY-PUBLICIDADE-SEM-UNITTEST-01`,
`COPY-PUBLICIDADE-FONTE-POR-LINHA-01` (todos `nota`).

**Objetivo:** a landing do LottoExpert, em pt e em en, deixa de falar em 3 capturas de teste e diz que o
scanner é livre na Mega-Sena e na Lotofácil e exclusivo do plano pago nas outras 7 loterias. O
`check_site.py` passa a reprovar a volta do texto antigo.

**Contexto** (conferido em 2026-11-30: site em `cb04b49`; app em `2cf6f1ee`, branch
`feat/wp-225-scanner-livre-na-mega-e-na-lotofacil`):

- **Pedido do usuário (2026-11-30):** a publicidade vai lançar com foco no scanner. Hoje ele é restrito,
  o que pode gerar frustração e avaliação ruim. O scanner fica livre na Mega-Sena e na Lotofácil, e a
  trava que resta é a de 10 jogos salvos. Ajustar textos e imagens da landing; "isso vai no próximo
  lançamento".
- **O app mudou na branch, ainda não publicou.** (Corrigido em 2026-12-01.) `2cf6f1ee` era só contexto; o código do scanner livre está em
  `dbce4f2d` e os textos de loja em `4871e29a` (branch `feat/wp-225-scanner-livre-na-mega-e-na-lotofacil` do app), sem tag nem publicação e
  com `app/build.gradle.kts` ainda em "2.07.02" (versão-alvo 2.08.00, D75 do app). Até a 2.08.00 chegar ao
  aparelho, "livre" é falso. A ordem que o WP-225 fixa é: versão em produção (100% do rollout), depois
  ficha e assinatura na Play, depois campanha. O site entra depois da versão, nunca antes.
- **O que a landing diz hoje** (`src/i18n/lottoexpert.ts`):
  1. `:85` (pt) e `:274` (en), destaque "Scanner de bilhetes": "O plano gratuito tem 3 capturas de teste,
     na Lotofácil e na Mega-Sena; no Pro, ilimitado." / "The free plan includes 3 test captures, for
     Lotofácil and Mega-Sena; Pro is unlimited."
  2. `:186` (pt) e `:375` (en), tabela: `['Scanner de Bilhetes (OCR)', '3 capturas de teste', 'Ilimitado']`
     e o par em inglês.
  3. `:15` e `:16-18`, cabeçalho de origens ("mais o limite do plano gratuito de FC/LT e LC:49").
- **O que cita o scanner e continua verdadeiro, logo não muda:** título e `description` (`meta`), lead do
  hero (ASO:20, que o WP-225 não altera), `resumo` do card da Home, `prova` "Leitura no aparelho", FAQ
  (nenhuma pergunta fala do scanner), JSON-LD (sem `featureList`), `aviso` de jogo responsável. `home.ts`
  e `apps.ts` não citam o scanner. O texto legal não muda: o WP-225 conferiu `TermsOfUseContent.kt` e
  `docs/PRIVACY_POLICY.md`. Se o app mudar um termo, o caminho é `/legal lottoexpert`, fora deste WP.
- **Textos do app** (tabela do WP-225 em `2cf6f1ee`). T1 a T15 aprovados pelo usuário em 2026-11-30; T16
  a T29 são documentação e **não** têm essa aprovação:
  - T13 (ASO:35, fim do parágrafo do scanner): "Grátis na Mega-Sena e na Lotofácil; nas outras 7
    loterias, exclusivo Premium."
  - T12 (ASO:67): "scanner de bilhetes livre na Mega-Sena e na Lotofácil".
  - T9 (paywall, benefício): "Scanner de bilhetes nas 9 loterias".
  - T7 (Ajuda, último parágrafo): "Conferir não exige salvar; para salvar os jogos lidos, vale o limite de
    10 jogos salvos por loteria da versão gratuita."
  - T16 (README do app, tabela; sem aprovação): "Livre na Mega-Sena e na Lotofácil" / "Todas as 9 loterias".
- **O teto de 10 salvos já é fato publicado** ("Jogos Salvos (Carteira) | Até 10 | Ilimitado", `:194`),
  sem dizer que é por loteria. No app ele é por loteria, e o lote que não cabe é recusado inteiro
  (`domain/usecase/SavedTicketsGate.kt:6-20`, D15 do app). O de 5 por concurso continua na linha seguinte.
- **Armadilha do §5, medida em 2026-11-30** (`publicidade_lotto` de `check_site.py` sobre as frases):
  T13 em pt e em en passa, porque o `;` separa "conferir" de "exclusivo". **T7 inteiro reprova** (pt,
  "conferir … exclusivo do Premium") e **o en de T6 e T8 reprova** ("checking … exclusive to Premium").
  A régua da conferência paga não distingue o scanner, e não se afrouxa (D25: a lista só cresce). Por
  isso a origem é T13; de T7 só entra a frase do teto, que passa.
- **Imagens** (abertas em 2026-11-30):
  - `src/assets/img/lottoexpert/scanner.png` (2.07.02): faixa da Lotofácil, "Alinhe um jogo por vez no
    quadro", "1 jogo(s) capturado(s) · toque para revisar", "Ver Resultados". **Não mostra** a pílula
    "MODO DE TESTE". Como o desenho do WP-225 tira só a pílula e diz que instrução, janela e controles
    não se movem, a captura deve seguir fiel à 2.08.00. O passo 3 prova; se não seguir, entra captura nova.
  - `hero.png` (Home, sem tela de scanner), `fechamento.png`, `bolao.png`, `prestacao.png` e
    `public/assets/og/lottoexpert-v1.jpg` (tela do bolão): nenhuma toca tela que o WP-225 muda. O WP-29
    (prévia do convite) é tela do bolão e não é afetado.
  - Ordem das funcionalidades, hero e og ficam (D39 (b1), 2026-12-01).
- **Emenda (2026-12-01, arquiteto; a D39 não muda):** (1) `hero.png` entra nos alvos: a 2.08.00 tirou o selo PRO dos cartões da Home (D77 do
  app) e a imagem mostra 7; captura nova da Home pela D26 e D35, com o usuário (achado `LOTTO-HERO-SELO-PRO-01`). Isso vale sobre "`hero.png` ... nenhuma toca tela que
  o WP-225 muda" acima. (2) Com o WP-38, as linhas de `lottoexpert.ts` desceram 3: `:85` é `:88` e `:274` é `:277`; reconferir as demais antes de editar.
  (3) Ficam também aqui `LOTTO-README-FILTROS-PRO-01` e `PLANOSNIVEIS-COMENTARIO-PRO-01`.
- **Emenda (2026-12-01, D45, usuário; prevalece sobre qualquer linha contrária deste arquivo):** código e PR entram na integração
  antes de a 2.08.00 estar em produção; o 100% do rollout, confirmado pelo usuário, é exigido no `/release`. A D44 segue.
- **Emenda (2026-12-01, D44, usuário; prevalece sobre a data abaixo):** não há data-limite; este WP sobe no deploy único, que espera a 2.08.00 em produção.
- **Quando vai ao ar (D39 (a1), data revogada pela D44):** se a 2.08.00 chegar a 100% do rollout na Play até 2026-12-15 e este WP
  fechar, ele sobe no deploy único, pela integração `feat/wp-08-layout-unico`. Passada a data, o deploy
  único sobe sem ele, e o WP vai num `/release` próprio: branch de `develop`, PR para `develop`.

**Ler antes:** D38 (quando decidida), D39, D25, D26 e D35 em `decisoes.md`; ADR-007 §1–2; `src/i18n/lottoexpert.ts`
(cabeçalho e as linhas citadas); `tools/check_site.py` §5; do app, a tabela de textos do WP-225 e os
arquivos da tag `v2.08.00` (por `git -C ../lotto-expert show <ref>:<arquivo>`, sem checkout).

**Arquivos-alvo:** `src/i18n/lottoexpert.ts`, `tools/check_site.py`, `src/i18n/apps.ts` (só `tag` e
`atualizadoEm` do LottoExpert), `src/assets/img/lottoexpert/hero.png` (emenda (1)),
`src/components/LottoExpert.astro` (só o comentário de origem das capturas, `:7-13`: o hero passa a ser da
2.08.00), `docs/LOTTOEXPERT_README.md` (`:13`, `:176`) e `src/components/landing/PlanosNiveis.astro` (só o
comentário de `:7`) (emenda (3)). `scanner.png` não muda (passo 3 medido em 2026-12-01).
Nada em `src/content/legal/`, no convite nem em `tools/contrato.sha256`.

**Passos:**
1. **Pré-voo, com parada.** WP-38 `done` (o que pressupõe a D38 decidida); a D39 já está. Depois:
   - `git -C ../lotto-expert fetch` e, na tag `v2.08.00` (sem tag, o commit publicado que o usuário
     indicar), `versionName "2.08.00"`, `FREE_SCAN_LOTTERY_IDS = setOf(1, 2)`, sem
     `FREE_SCAN_TRIAL_LIMIT`, e T9, T12 e T13 iguais à tabela, caractere por caractere;
   - (D45) a confirmação do usuário de que a 2.08.00 está em produção com 100% do rollout **não** é mais do
     pré-voo: é exigida no `/release`. A página pública da Play não mostra rollout parcial, então o agente
     não infere isso dela.
   Faltou um: para. Texto diferente do que está aqui: volta ao usuário (D25).
2. O usuário aprova pt e en caractere por caractere antes do código. **Aprovado em 2026-12-01** (ver
   "Pré-voo e aprovação"), as cinco linhas, pt e en exatamente como abaixo:

   | Chave | pt | en (tradução fiel) |
   |---|---|---|
   | `funcionalidades` scanner, última frase | "Grátis na Mega-Sena e na Lotofácil; nas outras 7 loterias, exclusivo Premium." (T13) | "Free for Mega-Sena and Lotofácil; for the other 7 lotteries, exclusive to Premium." |
   | idem, frase do teto | "Conferir não exige salvar; para salvar os jogos lidos, vale o limite de 10 jogos salvos por loteria da versão gratuita." (T7) | "Checking does not require saving; to save the scanned games, the free version's limit of 10 saved games per lottery applies." |
   | tabela, grátis | "Livre na Mega-Sena e na Lotofácil" (T12) | "Free for Mega-Sena and Lotofácil" |
   | tabela, pago | "Todas as 9 loterias" (T16) | "All 9 lotteries" |
   | tabela `:194`, grátis | "Até 10 por loteria" (T7) | "Up to 10 per lottery" |

   O rótulo "Scanner de Bilhetes (OCR)" fica (T13 mantém). A frase do teto e as três células
   entram: o usuário disse sim.
3. Imagem do scanner: `git -C ../lotto-expert diff c6ed3e9b v2.08.00 -- <ScanCameraOverlay.kt e
   ScanScreen.kt>`. Se o diff só tira a pílula, o paywall da tela e o estado de esgotado, `scanner.png`
   fica byte a byte. Senão, captura nova pela D26 (recorte A, volante neutro, sem marca da Caixa) e pela
   D35, com o usuário.
4. **Teste vermelho primeiro.** `check_site.py` §5 ganha uma lista própria (copy superada por versão do
   app, com a versão no comentário): `\bcapturas?\s+de\s+teste\b`, `\btest\s+captures?\b`,
   `\b3\s+capturas\b`, sobre as `FONTES_PUBLICIDADE_LOTTO` e as `PAGINAS_PUBLICIDADE_LOTTO`, com a mesma
   normalização. Falha com `arquivo:linha` nas 4 linhas de hoje; a saída vermelha fica no WP.
5. Trocar os textos, pt e en no mesmo commit; atualizar o cabeçalho de origens (`ASO:35@v2.08.00` etc.).
   Frase com "garant" ou "guarantee" numa linha só, como hoje.
6. `apps.ts`: `tag: 'v2.08.00'` e `atualizadoEm` da tag (§21). Sem a tag, não muda e
   `LOTTO-TAG-2-07-02-AUSENTE-01` segue aberta.
7. `/verify` e o roteiro de navegador. O PR pode mesclar na integração com o passo 1 provado na tag
   `v2.08.00`, antes de a versão estar em produção (D45). O portão dos 100% é do `/release`: sem a
   confirmação do usuário, o deploy único não sobe com este WP; a saída é reverter o merge dele.
8. `hero.png`: captura nova da Home (aprovação abaixo). O usuário aprova a imagem antes de publicar.

**Critérios de aceite:**
- `npm run build && python3 tools/check_site.py` verde, com a regra do passo 4; a saída vermelha anterior
  está no WP.
- **Mutações** (uma por vez, cópia de trabalho, cada uma reprova com `arquivo:linha` e volta ao verde):
  a frase antiga do destaque em pt; em en; a célula antiga em pt; em en; e "3 capturas de teste" numa
  `<meta name="description">` injetada em `dist/lottoexpert.html`.
- **A régua antiga não foi afrouxada:** `git diff tools/check_site.py` só acrescenta linhas em §5 (nenhum
  padrão de `COPY_PROIBIDA`, `COPY_PUBLICIDADE_LOTTO`, `PUBLICIDADE_FRASE` nem `EXCECOES_SORTE` muda), e
  a frase inteira de T7 injetada em `lottoexpert.ts` continua reprovada.
- `grep -niE "capturas? de teste|test captures?" src/i18n/lottoexpert.ts dist/lottoexpert.html dist/en/lottoexpert.html dist/index.html dist/en/index.html`
  vazio; a linha do scanner existe em `dist/lottoexpert.html` e em `dist/en/lottoexpert.html`.
- A tabela segue com 21 linhas em cada língua, `principais` sem mudança; `npm run test:landing` e
  `python3 -B -m unittest tools/test_regras_i18n.py tools/test_regras_apps.py` verdes (espelho pt/en).
- `(cd dist && sha256sum --quiet -c ../tools/contrato.sha256)`, `npx html-validate 'dist/**/*.html'` e
  `python3 tools/lighthouse.py` (ou o job do CI) verdes; `git diff --stat` só com arquivos-alvo.
- `sha256sum src/assets/img/lottoexpert/scanner.png` igual ao de antes
  (`768167df173e0f1660a89edbee471dba0c00be4d0cd91a74a279258b1965e801`).
- `hero.png` novo (antes: `c5d3efed7edd5ed07199f61dcc0fa43c4905d1713ec59c6db34339decff36337`): 1080×1920,
  tema claro (D35), plano gratuito, sem selo PRO, sem elemento de debug, sem dado pessoal, sem edição
  (D26); aprovação do usuário registrada aqui com o sha256 do arquivo. O `alt` continua descrevendo o que a
  captura mostra (data do próximo sorteio e estimativa em cada loteria), pt e en.

**Só no navegador:** `npm run build && python3 -m http.server 8080 -d dist`, `/lottoexpert.html` e
`/en/lottoexpert.html`, a 360, 768 e 1280 px:
- destaque do scanner: texto novo, sem estourar o cartão; a captura ao lado conta a mesma história
  (Lotofácil, sem aviso de teste);
- tabela a 360 px: a célula longa "Livre na Mega-Sena e na Lotofácil" quebra sem empurrar a coluna paga
  para fora da rolagem; "Jogos Salvos" na tabela completa;
- en sem trecho em pt; a ordem das 4 funcionalidades é a de hoje (D39 (b1)).
- hero: a captura nova inteira na moldura, sem selo PRO, sem texto cortado.

**No aparelho, depois (leitura do agente a partir da D45, não do usuário):** com a 2.08.00 da Play em plano
grátis, o que a página promete é o que o app faz (Mega-Sena e Lotofácil sem trava; Quina pede o plano). Depende da
Play, então não segura o `done` (como o roteiro B do WP-39): o `site-docs` a leva ao `handoff.md` e o usuário reporta
depois do deploy.

**Pré-voo e aprovação (2026-12-01):**
- **Medido na tag `v2.08.00` (`9f5b67fe`)** por `git show`/`git grep`, sem checkout: `versionName = "2.08.00"`,
  `versionCode = 69` (`app/build.gradle.kts:30-31`); `FREE_SCAN_LOTTERY_IDS = setOf(1, 2)`
  (`FreemiumConfig.kt:15`); `FREE_SCAN_TRIAL_LIMIT` sem ocorrência em `*.kt`; T9 (`PaywallBottomSheet.kt:161`),
  T12 (`docs/ASO_METADATA.md:67`), T13 (`docs/ASO_METADATA.md:35`), T7 (`HelpScreen.kt:178`, só o último
  parágrafo) e T16 (`README.md:180`) iguais à tabela.
- **Passo 3:** o diff `c6ed3e9b..v2.08.00` de `ScanCameraOverlay.kt` e `ScanScreen.kt` (9 linhas a mais, 89 a menos)
  só tira a pílula de teste, o paywall da tela e o estado esgotado (mais imports e comentários). `scanner.png` fica
  byte a byte.
- **Passo 2, aprovado pelo usuário (questionário; nas quatro perguntas, a opção recomendada):** as 2 frases do
  destaque, pt e en exatamente como na tabela; células "Livre na Mega-Sena e na Lotofácil" / "Free for Mega-Sena and
  Lotofácil" e "Todas as 9 loterias" / "All 9 lotteries"; "Até 10 por loteria" / "Up to 10 per lottery";
  `hero.png`: "Agente, no emulador" (build debug da tag em cópia separada, emulador só leitura), e o usuário aprova
  a imagem antes de publicar.

**Irreversível:** nenhuma URL contratual, nem texto legal. O deploy é o único (D44, sem data-limite; só o usuário).
Promessa de "livre" vista por quem chega da campanha não se desfaz; por isso o portão dos 100%, agora no
`/release` (D45).

**Risco:** médio.
- Anunciar antes da versão: o aparelho ainda trava e a landing mente. Portão no `/release` (D45): nada
  no repositório o automatiza.
- Rollout parcial: 100% confirmado pelo usuário, no `/release`.
- App atrasado com o WP-37 na integração: o deploy único fica preso; a saída é reverter o merge (D45).
- App revertido depois (D75 revista): o site volta por `/release`.
- Tradução en que reprova no §5: medida acima; não se mexe na régua.

**Fora de escopo:** ficha da Play, descrição da assinatura e Console; criativos da campanha, adkit e
anúncios; código do app; texto legal; convite (WP-23, WP-29); páginas de conteúdo (WP-31); nome do plano
(WP-38).

**Relato do passo 8 e do navegador (2026-12-01):**

- `hero.png`: Home da 2.08.00 (Sobre mostra "Versão 2.08.00" e "Conheça o Premium", plano gratuito), AVD `lotto-api34` em `-read-only`,
  porta 5590, 1080×1920, densidade 420, tema claro, barra em demo mode (10:00). Build debug da tag `9f5b67fe` num clone à parte, com o
  `google-services.stub.json` do CI do app: sem credencial, o app não sincroniza e mostra os dados embutidos. Com o relógio em 2026-12-01,
  Dupla Sena e Dia de Sorte diziam "Ainda não atualizado"; por isso o relógio foi posto em 2026-11-30 19:30. As duas mostram 30/11, as
  outras sete 01 ou 02/12. Sem os números nos cartões (instalação nova). Tudo isto foi dito ao usuário antes da aprovação.
- Aprovação, literal: "aprovo a captura e a página, pode seguir" (usuário, 2026-12-01), depois de receber a captura, a comparação com a
  atual e o endereço da prévia local (pt e en) com a lista de "Só no navegador". sha256 aprovado:
  `00a25cfc9d9c4275138ebe321353444938ef5b0ce1ea36dade097663c2d7994b`. O relato não detalhou viewport por viewport.
- Teste vermelho (passo 4), antes da troca: 12 erros, em `src/i18n/lottoexpert.ts:88`, `:189`, `:277` e `:378` e no HTML pt e en. Depois: 0.
  As 5 mutações e a frase inteira de T7 reprovaram, com `arquivo:linha`.

**Auditoria (2026-12-01, sobre o diff, em paralelo):**

- **QA:** sem bloqueador. 28 páginas, unittest, contrato byte a byte e html-validate verdes; as mutações do WP reprovam; `check_site.py` 7 avisos/0 erros. `lychee` não rodou local: a prova é o CI do #37.
- **UX:** sem bloqueador. A 360 px a célula longa do scanner ocupa 4 linhas (113 px) sem estourar; a coluna Premium rola como previsto (`TABELA-PLANOS-360-CABECALHO-01`, aceito); o destaque tem 8 linhas.
- **SEO/perf:** `tools/lighthouse.py`, orçamento cumprido; 100 em todas as categorias (404 com SEO 69, por desenho); LCP 1,65 s; landing com 214 KB (teto 242117 B). Correção medida sobre o relato do perf: o hero encolheu, 26982 para 22774 B (1x) e 44530 para 37336 B (1.5x); o "antes" do relato era o hero do TopoWalk.
- `atualizadoEm` entra na regra de destaque (D12, `particionarApps` em `apps.ts`), mas com 2026-12-01 a partição não muda: a Home difere da base só na data exibida.
- Exceção registrada: `tools/gen_estado.py` (nota da `SEQUENCIA`) e o contexto, escrituração da D45.
- Resolvidos aqui: `LOTTO-HERO-SELO-PRO-01`, `LOTTO-README-FILTROS-PRO-01`, `PLANOSNIVEIS-COMENTARIO-PRO-01`. Novos, em `achados-novos.md`: `LEGAL-LOTTO-ESPELHO-ATRASADO-01` (Alta, aguarda o usuário), `SYNC-LEGAL-REF-LOCAL-01`, `LOTTO-FAQ-SERVIDORES-BOLAO-01`, `RELEASE-SEM-CONFIRMACAO-100-01`, `WP37-BAIXOS-AUDITORIA-01`.
- Falta: PR para a integração e o CI do #37. Segue `doing`.

**Fechado (2026-12-01):** PR #85 mesclado pelo usuário (`f776e48`); CI do #37 verde (run 46713438111: `plano`, `site` com lychee, `lighthouse`).
Pós-deploy, no handoff: conferência no aparelho com a 2.08.00 da Play em plano grátis. `/release` só com os 100% do rollout confirmados (D45).

Publicado em 2026-12-05 (PR #96, `develop → master`).
