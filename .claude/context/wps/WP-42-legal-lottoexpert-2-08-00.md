---
id: WP-42
titulo: Política e termos do LottoExpert no site são os da 2.08.00
area: legal
status: done
depende_de: [WP-37]
adr: [ADR-001, ADR-004, ADR-007, ADR-010]
spec: ""
decisoes: [D7, D13, D14, D25, D44, D46]
tamanho: M
risco: alto
visual: true
branch: feat/wp-42-legal-lottoexpert-2-08-00
---

# WP-42 — Política e termos do LottoExpert no site são os da 2.08.00

**Depende de:** WP-37 (mesmo `src/i18n/lottoexpert.ts`; já mesclado na integração pelo #85, fecha com o CI do #37).
· **Achados roteados:** `LEGAL-LOTTO-ESPELHO-ATRASADO-01`, `LOTTO-FAQ-SERVIDORES-BOLAO-01`,
`LOTTO-LANDING-QR-BOLAO-01` (só se o usuário disser sim no passo 2), `LEGAL-CAIXA-NOTA-CONVITE-01`.

**Pedido do usuário (2026-12-01):** "sim, pode abrir o PR e rodar o /legal lottoexpert". À proposta (origem = tag `v2.08.00`,
primeiro da fila, trava o deploy único, inclui as frases da landing com aprovação antes do código; fora: `sync_legal.py` e
`trial_scan_used`): "confirmo o WP-42, mesclei o #85". Registrado na D46.

**Objetivo:** as páginas de política e de termos do LottoExpert, em pt e en, publicam o texto do commit da tag `v2.08.00` do app
(24 de novembro de 2026), e a landing deixa de dizer o contrário da política sobre o bolão compartilhado por link.

**Contexto** (medido em 2026-12-01, site em `f776e48`):

- **O site está atrás.** `python3 tools/sync_legal.py lottoexpert --check --ref v2.08.00` sai 1, "atrás", texto de 2026-11-24.
  Política: abertura, §1, §2, §4, §7, §8, §9, §11. Termos: abertura, §6, §7. `git -C ../lotto-expert diff ffce885d v2.08.00`
  nos dois arquivos: 70 e 8 linhas.
- **Falso verde na ref padrão.** Sem `--ref`, o script lê a `master` **local** do app (`ffce885d`, de 2026-10-12) e diz "nada a
  fazer". `v2.08.00` é tag anotada; o script a resolve com `^{commit}` para `9f5b67fe6a2d928d3f16d281776d9a278b30c12f`, igual a
  `origin/master`. `ffce885d` é ancestral, então a cópia **não** é recusada e **não** pede `--forca`.
- **Sem `.en.md` no app** (`git ls-tree v2.08.00 docs/`): o en é traduzido por `site-legal` (ADR-010 só espelha o que o app publica).
- **Simulado numa cópia fora do repositório, com a mesma tag:** a cópia sai 0 e deixa `pendente: ["en"]` nos dois `.pt.md`;
  `--check --ref v2.08.00` passa a sair 0 ("nada a fazer"); **`--check` na ref padrão e `--todos --check` passam a sair 1**, com
  "⛔ à frente/divergente — o origemCommit 9f5b67f não é ancestral de master (ffce885)". É o estado correto com a `master` local
  atrasada, não defeito do WP. No `check_site.py` §4 isso vira **2 avisos** (⚠️, um por documento), não erro. O CI não tem o app,
  então não os vê. `origemCommit` está em `origin/master`: sem aviso de remoto. O §21 não muda (a tag já é `v2.08.00`, WP-37).
- **O que a tradução tem de acompanhar** (o §12 acusa, medido na simulação): na política, 12 `###` (a 4.10 RTDN saiu), 79 itens de
  lista, 12 links, 116 crases, e `ghfsoftware.com` uma vez. Conferir também a tabela do §9.1 (linha nova do convite, RTDN removida,
  Remote Config renomeada), o título novo da §4.8 e o e-mail `support@ghfsoftware.com`.
- **Caixa de destaque, armadilha calada.** A §2 da política ganha uma **4ª** nota ("Nota sobre o link de convite de bolão"). Hoje
  `src/styles/global.css:272-274` põe caixa em 3 parágrafos e `CAIXAS_LEGAIS` (`tools/check_site.py:873`) confere 3: com 4 notas, a
  do Backup no Google Drive **perde a caixa** e o §12 continua verde (compara só o prefixo da sequência).
- **Frases da landing.** `src/i18n/lottoexpert.ts:214` e `:403` (bloco de privacidade) e `:224` e `:413` (FAQ) dizem que jogos e
  bolões nunca são enviados a servidores do desenvolvedor. A política da tag diz que os dados do bolão compartilhado por link
  "chegam à página do convite hospedada pelo desenvolvedor quando o link é aberto no navegador" (§1, nota da §2, §4.8).
- **A origem D25 dessas frases não foi corrigida.** `docs/LottoExpertContent.md:35` (bloco), `:562` (FAQ) e
  `docs/ASO_METADATA.md:61` são iguais na tag, em `origin/master` e em `origin/develop` do app. Não há texto de produto pronto: as
  opções abaixo usam o vocabulário da política (§1, §2, §4.8) e só entram como **resposta do usuário registrada aqui** (D25).
  A frase antiga da ficha (ASO:61) é do app: achado `LOTTO-APP-COPY-SERVIDORES-01`.
- **Sem conflito, não mudam:** `home.ts`, `legal.ts`, `ui.ts` e o convite congelado (nenhuma frase sobre servidor); JSON-LD (não há
  `FAQPage`, a FAQ não entra nele); `lottoexpert.ts:68` ("processamento local no seu celular", par da §1), `:91`/`:150`/`:339`
  (foto do scanner, política §6, que não mudou), `:145` (offline), `:153` (sem anúncios).
- **Conflito achado ao comparar, fora do pedido:** `lottoexpert.ts:206` e `:395`, "Compartilhar Link Mágico + QR Code". A política
  (§4.8) e os termos (§6) da tag **tiraram** o QR code do convite, e no código da tag `QrCodeGenerator.kt` só codifica a URL da Play. A
  origem (`LottoExpertContent.md:109`, `:209`) ainda cita o QR. Entra neste WP só se o usuário disser sim (passo 2, frase Q).

**Ler antes:** `.claude/commands/legal.md` (passos 2 a 5); ADR-004 §1–4; D25 e D46; `git -C ../lotto-expert diff ffce885d v2.08.00
-- docs/PRIVACY_POLICY.md docs/TERMS_OF_SERVICE.md`; `.claude/agents/site-legal.md`.

**Arquivos-alvo:**
- `src/content/legal/lottoexpert-privacy.pt.md` e `lottoexpert-terms.pt.md` (**só** por `tools/sync_legal.py`)
- `src/content/legal/lottoexpert-privacy.en.md` e `lottoexpert-terms.en.md`; nos `.pt.md`, só a retirada da chave `pendente` (`site-legal`)
- `src/i18n/lottoexpert.ts` (as 4 frases, o comentário de origem de `privacidade` e de `faq`; a linha Q nas 2 línguas, se aprovada)
- `src/styles/global.css` (só o seletor da 4ª nota no bloco da §2 e o comentário "as 3 notas")
- `tools/check_site.py` (só a linha `secao-2` de `lottoexpert-privacy` em `CAIXAS_LEGAIS`)

**Fora:** `tools/sync_legal.py` (`SYNC-LEGAL-REF-LOCAL-01`, WP próprio), o evento `trial_scan_used` da política (`WP37-BAIXOS-AUDITORIA-01`
(3), repositório do app), qualquer arquivo de `../lotto-expert`, o convite, `assetlinks.json`, `tools/contrato.sha256`, `apps.ts`.

**Passos:**
1. **Pré-voo.** `git -C ../lotto-expert rev-parse 'v2.08.00^{commit}'` = `9f5b67fe6a2d928d3f16d281776d9a278b30c12f`; senão, **parar**. Árvore do
   site limpa nos `.pt.md` (o script recusa arquivo modificado). Sem aviso de hotfix legal em `master`; se houver, `legal.md`.
2. **Parada: aprovação do usuário** das frases P, F e Q abaixo, pt e en, caractere por caractere, antes de qualquer código da
   landing. O espelho (passos 3 a 5) não espera por ela. Registrar a resposta literal neste arquivo.
3. `python3 tools/sync_legal.py lottoexpert --ref v2.08.00`. **Sempre com `--ref v2.08.00` e nunca `--forca`.**
4. `site-legal` traduz o en dos dois documentos, só o que mudou no `git diff` dos `.pt.md`, cláusula por cláusula (D7): nomes, prazos,
   e-mail, evento em crase e artigos da LGPD literais; `lastUpdated: "2026-11-24"` e "November 24, 2026". Tira `pendente`.
5. Caixa da 4ª nota: em `global.css`, mais um seletor `… + p + ul + p + p + p + p` na mesma regra; em `CAIXAS_LEGAIS`,
   `("secao-2", ["p", "ul", "p", "p", "p", "p"], [2, 3, 4, 5], …)`. O en começa a nota nova por "Note on".
6. `site-dev` aplica as frases aprovadas e troca o comentário de origem por "política do app §1/§2/§4.8 @v2.08.00, texto aprovado pelo
   usuário em <data> (WP-42)".
7. `/verify`. `gen_estado.py`, `check_plano.py`. Auditoria em paralelo.

**Opções de texto (passo 2).** Todas passaram em `COPY_PROIBIDA`, `publicidade_lotto` e `NOME_PLANO_PROIBIDO` de `check_site.py`
(rodadas em 2026-12-01). Origem de P e F: as do começo da frase são `LottoExpertContent.md:35` e `:562` @v2.08.00; a exceção é a política @v2.08.00.

*P — bloco de privacidade (`:214` pt, `:403` en)*
- **P1 (recomendada; exceção da política §1, quase literal).**
  pt: "Seus jogos, estratégias e histórico de apostas ficam no seu celular (ou no Google Drive da sua própria conta, se você ativar o backup Premium) e não são enviados para servidores do desenvolvedor. A exceção são os dados de um bolão que você decide compartilhar por link de convite, que chegam à página do convite hospedada pelo desenvolvedor quando o link é aberto no navegador."
  en: "Your tickets, strategies and bet history stay on your phone (or in your own Google Drive account, if you turn on Premium backup) and are not sent to the developer's servers. The exception is the data of a sweepstake you choose to share by invite link, which reaches the invite page hosted by the developer when the link is opened in a browser."
- **P2 (curta).**
  pt: "Seus jogos, estratégias e histórico de apostas ficam no seu celular (ou no Google Drive da sua própria conta, se você ativar o backup Premium) e não são enviados para servidores do desenvolvedor, exceto os dados de um bolão que você decide compartilhar por link de convite."
  en: "Your tickets, strategies and bet history stay on your phone (or in your own Google Drive account, if you turn on Premium backup) and are not sent to the developer's servers, except for the data of a sweepstake you choose to share by invite link."
- **P3 (primeira frase literal da política §1; perde a menção ao celular e ao Drive).**
  pt: "Nenhuma informação pessoal, estratégia de aposta ou jogo criado por você é enviada aos servidores do desenvolvedor para o funcionamento do app. As exceções, entre elas o bolão que você decide compartilhar por link de convite, estão na política de privacidade."
  en: "No personal information, betting strategy or game you create is sent to the developer's servers for the app to work. The exceptions, among them a sweepstake you choose to share by invite link, are in the privacy policy."

*F — FAQ "Meus jogos ficam seguros no app?" (`:224` pt, `:413` en)*
- **F1 (recomendada; lista da nota da §2 e da §4.8).**
  pt: "Sim. Tickets, bolões e histórico de apostas ficam no seu celular (ou na sua própria conta do Google Drive, se você ativar o backup Premium). O app não envia esses dados para servidores do desenvolvedor, com uma exceção: quando você compartilha um bolão por link de convite e o link é aberto no navegador, o nome do bolão, a loteria, o concurso, o custo, as cotas e as dezenas dos jogos chegam ao servidor da página do convite. O link não contém nomes de participantes."
  en: "Yes. Tickets, sweepstakes and bet history stay on your phone (or in your own Google Drive account, if you turn on Premium backup). The app does not send this data to the developer's servers, with one exception: when you share a sweepstake by invite link and the link is opened in a browser, the sweepstake name, the lottery, the draw, the cost, the shares and the numbers of the games reach the server of the invite page. The link does not contain participants' names."
- **F2 (curta, par da P2).**
  pt: "Sim. Tickets, bolões e histórico de apostas ficam no seu celular (ou na sua própria conta do Google Drive, se você ativar o backup Premium). O app não envia esses dados para servidores do desenvolvedor, exceto os dados de um bolão que você decide compartilhar por link de convite."
  en: "Yes. Tickets, sweepstakes and bet history stay on your phone (or in your own Google Drive account, if you turn on Premium backup). The app does not send this data to the developer's servers, except for the data of a sweepstake you choose to share by invite link."
- **F3 (remete à política).**
  pt: "Sim. Tickets, bolões e histórico de apostas ficam no seu celular (ou na sua própria conta do Google Drive, se você ativar o backup Premium). O que pode chegar a servidores do desenvolvedor, como os dados de um bolão que você decide compartilhar por link de convite, está na política de privacidade."
  en: "Yes. Tickets, sweepstakes and bet history stay on your phone (or in your own Google Drive account, if you turn on Premium backup). What may reach the developer's servers, such as the data of a sweepstake you choose to share by invite link, is in the privacy policy."

*Q — linha da tabela de planos (`:206` pt, `:395` en), só se o usuário quiser neste WP*
- **Q1 (recomendada; "link de convite" é o termo da política §4.8 e dos termos §6).** pt: "Compartilhar Link de Convite" · en: "Share Invite Link"
- **Q2.** pt: "Compartilhar Link Mágico" · en: "Share Magic Link"
- **Q3.** não mexe aqui; o achado vira `nota` e a landing segue prometendo um QR code do convite que o app não gera.

O en de "link de convite", "cotas" e "página do convite" tem de ser o mesmo da tradução da política (passo 4). Se `site-legal` usar
outro termo, a frase en volta ao usuário.

**Critérios de aceite:**
- `python3 tools/sync_legal.py lottoexpert --check --ref v2.08.00` sai 0, "nada a fazer" nos dois documentos.
- `grep -h origemCommit src/content/legal/lottoexpert-*.pt.md` = `9f5b67fe6a2d928d3f16d281776d9a278b30c12f` nos dois; nenhum `pendente`.
- **Não é critério** o `--check` na ref padrão nem `--todos --check`: com a `master` local do app em `ffce885d` saem 1 por
  "à frente/divergente", e só por isso (as outras 6 linhas seguem "nada a fazer"). Ninguém usa `--forca` para calá-los.
- `npm run build && python3 tools/check_site.py` sai 0. Os únicos avisos novos são os 2 da `master` local ("texto da ref padrão ≠ origemCommit");
  somem se o usuário atualizar a `master` local do app. `origem ausente` de lotto-expert reprova o critério.
- `grep -l "24 de novembro de 2026" dist/lottoexpert-privacy.html dist/lottoexpert-terms.html` acha os 2 e `grep -l "November 24, 2026"` nos 2 de `dist/en/`.
- Mutação: com a caixa da 4ª nota fora de `global.css`, `check_site.py` reprova; desfeita, verde.
- `grep -c "nunca são enviados para servidores\|nunca envia esses dados\|never sent to the developer\|never sends this data" src/i18n/lottoexpert.ts` = 0; as frases são as aprovadas, literais.
- `git diff --stat` contra a base só toca os arquivos-alvo e `.claude/context/`; contrato byte a byte, `npm run test:landing`,
  `npm run test:convite` e html-validate verdes.

**Só no navegador:** (360 e 1280, pt e en)
- `/lottoexpert-privacy.html` e `/en/…`: data no topo (24 de novembro de 2026), sumário com 11 seções, §2 com **quatro** notas em caixa, §4.8 com o
  título novo e sem §4.10, tabela do §9.1 sem estourar, e-mail de contato; trocar de idioma mantém a seção.
- `/lottoexpert-terms.html` e `/en/…`: data, §6 sem QR code, caixa do 188 no mesmo item, linha das fontes no §7.
- `/lottoexpert.html` e `/en/…`: bloco de privacidade e FAQ com as frases aprovadas; tabela se a Q entrar.

O usuário reporta.

**Irreversível:** nenhuma URL muda. Texto legal publicado vale como declaração da GHF na data; a tradução en também. O texto vai
ao ar **só** no deploy único (D13, D44), junto da 2.08.00 em produção: publicá-lo antes descreveria um app que o usuário da Play não tem.
Até lá, fica no ar o de 12 de outubro. Apps instalados abrem a mesma URL e veem o texto novo, sem redirecionamento.

**Risco:** alto (texto legal). Específicos: (a) rodar sem `--ref` e concluir "nada a fazer"; (b) alguém ler o "⛔ divergente" da ref padrão e usar
`--forca`, o que devolveria o texto de outubro; (c) tradução que amacia a §4.8 ou a §4.6 (o Crashlytics continua ativo com a
opção desligada); (d) a caixa da 4ª nota (passo 5); (e) a ficha da Play continuar com "Nunca enviamos esses dados para nenhum servidor".

**Master local do app atrasada.** Onde aparece: ⛔ e saída 1 no `sync_legal.py --check` sem `--ref`; 2 ⚠️ no `check_site.py`. Não fica vermelho no CI. O
agente não toca `../lotto-expert`. O usuário pode zerar com `git -C ../lotto-expert fetch origin master:master` (avanço
rápido; `master` não está em checkout em nenhum worktree, medido em 2026-12-01). Corrigir o script é `SYNC-LEGAL-REF-LOCAL-01`.

**Relação com o WP-40, passo 7:** continua. Aquele `/legal lottoexpert` é outro, para a versão do app com o WP-209 (fragmento `#d=`), que
muda de novo a §4.8; as frases P e F voltam a ser conferidas lá.

## Veredito de arquitetura (2026-12-01, `site-arquiteto`)

**Aprovado.** (1) URL contratual: conteúdo muda em `lottoexpert-privacy.html` e `lottoexpert-terms.html`, caminho não; `check_site.py --raiz dist` prova.
(2) Fonte única: o pt sai do commit do app pelo script (ADR-004); as frases da landing não têm origem de produto corrigida, então só entram
por resposta do usuário registrada aqui (D25). (3) Um lugar só: nenhuma marcação copiada; a caixa segue no par `global.css` e `CAIXAS_LEGAIS`.
(4) Deploy: nada muda; sai de `feat/wp-08-layout-unico` e o PR mira essa branch. (5) i18n: pt e en no mesmo PR; `pendente` reprova o `check_site.py`.
(6) Régua de jogo responsável e de publicidade: opções conferidas. Sem ADR novo: `--ref` explícito já é exceção do ADR-004 §1.

**Passo 2, aprovado (usuário, questionário, 2026-12-01):** P1, F1 e Q1 ("P1, exceção explicada", "F1, lista os dados", "Compartilhar Link de
Convite"), pt e en como na lista acima; a Q entra neste WP e fecha `LOTTO-LANDING-QR-BOLAO-01`.

## Execução e auditoria (2026-12-01)

**Commits:** `5de7049` (espelho pt v2.08.00, en, caixa, frases P1/F1/Q1) e `e1985e0` (3 termos do en fiéis ao pt, mais 1 do QA).
**Provas:** pt = v2.08.00 byte a byte; `check_site.py` verde com os 2 avisos esperados (master local do app); convite 173; contrato, html-validate, unittest, `test:css`, `test:landing` verdes; mutação da caixa reprova. `lychee` não rodou local (CI).
**QA:** nenhuma cláusula nova amaciada. Médio corrigido em `e1985e0`: 4 trocas em `lottoexpert-privacy.en.md` (failure diagnostics, linking of shares, shares, no games), em linhas antigas fora do diff do pt: fora do escopo literal "só o que mudou", registrado.
**UX:** 4 caixas, 11 seções, nada novo estoura. O agente viu só 4 capturas pt-360; o resto por medida.
**SEO/perf** (base construída de verdade): orçamento cumprido, CSS +69 B, HTML +1,2%.
**Exceção de alvo:** `tools/gen_estado.py` (SEQUENCIA), escrituração.
**Relato do usuário (2026-12-01),** depois da prévia local com a lista de páginas e viewports: "naveguei, tudo ok, pode abrir o PR" (sem detalhar viewport).
**Achados:** resolvidos aqui os 4 roteados; novos: `README-SITE-LOTTO-SERVIDORES-QR-01`, `LEGAL-APP-POLITICA-CRAWLER-01`, `LEGAL-EN-LOTTO-TICKET-GAME-01`, `LEGAL-TABELA-360-SEM-INDICACAO-01`.
**Status:** segue `doing` até o merge do PR e o CI do #37.

**Fechado (2026-12-01):** PR #86 mesclado pelo usuário (`d4849c3`); CI do #37 verde (run 46719279110: `plano`, `site` com lychee, `lighthouse`).

Publicado em 2026-12-05 (PR #96, `develop → master`).
