---
id: WP-46
titulo: Política e termos do LottoExpert no site são os da 2.09.01
area: legal
status: blocked
depende_de: []
adr: [ADR-001, ADR-004, ADR-007, ADR-010]
spec: ""
decisoes: [D7, D14, D51]
tamanho: S
risco: alto
visual: true
branch: feat/wp-46-legal-lottoexpert-2-09-01
---

# WP-46 — Política e termos do LottoExpert no site são os da 2.09.01

**Depende de:** — · **Achados que este texto resolve** (marcar `resolvido` no fechamento):
`LOTTO-TERMOS-TESTE-GRATIS-PRECO-01`, `LOTTO-TERMOS-PRECO-REMETE-APOSTAS-01`, `LOTTO-POLITICA-EXCECOES-SEM-RTDN-01`,
`LOTTO-POLITICA-RTDN-ALCANCE-01`.

**Objetivo:** as páginas de política e de termos do LottoExpert, em pt e en, publicam o texto da tag `v2.09.01` do
app, de 1 de janeiro de 2027. A versão citada na landing vai pelo WP-45 (ver "A versão na landing").

**Contexto** (medido em 2027-01-01, site em `8cd54c9`):

- **A origem é a tag `v2.09.01`**, commit `3a499cb63d882fcd8593b733a049c7fd43ec0920`, igual a `origin/master` do app
  (PR #424; `versionCode` 72). Tag e commit já estão no clone local.
- **`c3d75ded` (topo de `release/2.09.01`) não serve de ref.** A árvore é a mesma, mas o `origemCommit` atual,
  `13801c8` (merge da `v2.09.00`), não é ancestral dele. O script recusa, com saída 2: "à frente/divergente".
- **Sem `--ref`, também não:** a `master` local do app está em `520d047` (`SYNC-LEGAL-REF-LOCAL-01`).
- **Termos, o que muda:** data e §4. A tabela perde a coluna de valor. O preço de cada plano é o exibido na Google
  Play no momento da compra. O fim do teste grátis deixa de citar R$ 34,90. O último item se divide em dois: preço dos
  planos e estimativas de custo das apostas.
- **Política, o que muda:** data; §1 (as notificações da Google Play entram nas exceções); §4.3 (sai o "apenas");
  §4.10 (título, compra única, compra anulada, contestação, número do pedido); §8 (um item); §9.1 (uma linha).
- **O texto foi aprovado pelo usuário no app** (WP-248 e D89 de lá). Não há `.en.md` no app: o en é traduzido aqui (D7).
- **Simulado num clone, com `--ref` no commit da tag:** a cópia sai 0 e deixa `pendente: ["en"]` nos dois `.pt.md`. Os
  termos passam de 34 para 35 itens de lista. A política mantém 13 `###`, 87 itens, 19 linhas de tabela e 14 links.
  Trocando só as datas no en, o build passa e o único erro do `check_site.py` é o item que falta nos termos em en.
  **Por isso o `check_site.py` não acusa as outras frases atrasadas no en:** a auditoria compara cláusula por cláusula.
- **A landing do WP-45 não contradiz o texto novo.** O `lead` dos planos (`src/i18n/lottoexpert.ts:164`, `:349`) diz o
  mesmo que o primeiro item da §4. As frases sobre servidores (`:215`, `:225`, `:400`, `:410`) falam de jogos, estratégias
  e histórico, que as notificações não levam.
- **A landing no ar ainda tem preços fixos** até o WP-45 sair. Eles só ficam errados na primeira troca de preço.

**Ler antes:** `.claude/commands/legal.md` (passos 2 a 5); ADR-004 §1–4; `.claude/agents/site-legal.md`;
`git -C ../lotto-expert diff v2.09.00 v2.09.01 -- docs/PRIVACY_POLICY.md docs/TERMS_OF_SERVICE.md`.

**Arquivos-alvo:**
- `src/content/legal/lottoexpert-privacy.pt.md` e `lottoexpert-terms.pt.md` (corpo **só** por `tools/sync_legal.py`; à
  mão, só a retirada da chave `pendente`)
- `src/content/legal/lottoexpert-privacy.en.md` e `lottoexpert-terms.en.md` (`site-legal`)
- `tools/gen_estado.py` (só a linha da `SEQUENCIA` e a dos bloqueios, com a ordem aprovada pelo usuário)

**Fora:** `src/i18n/apps.ts` e `src/i18n/lottoexpert.ts` (WP-45); `tools/sync_legal.py`; qualquer arquivo de
`../lotto-expert`, inclusive `git fetch`; `docs/LOTTOEXPERT_README.md:164-166`, que ainda tem os valores e não vai ao ar.

**Passos:**
1. **Pré-voo.** `git -C ../lotto-expert rev-parse 'v2.09.01^{commit}'` = `3a499cb63d882fcd8593b733a049c7fd43ec0920`; senão,
   parar. A branch sai de **`origin/develop`**, que já tem o WP-44, e não da branch do WP-45. A `develop` local está atrás.
2. `python3 tools/sync_legal.py lottoexpert --ref v2.09.01`. **Sempre com `--ref` e nunca `--forca`.** Se recusar, parar.
3. `site-legal` traduz só o que mudou no `git diff` dos `.pt.md`, cláusula por cláusula. Põe `lastUpdated: "2027-01-01"` e
   "January 1, 2027", e tira `pendente` dos `.pt.md`. O primeiro item da §4 usa a frase já aprovada na landing (WP-45):
   "The price of each plan is the one displayed on Google Play at the time of purchase."
4. `/verify`, `gen_estado.py`, `check_plano.py`. Auditoria em paralelo (`site-qa`, `site-seo-perf`).
5. PR para `develop`; depois, `/release`. Os dois só quando o usuário pedir.

**Critérios de aceite:**
- `python3 tools/sync_legal.py lottoexpert --check --ref v2.09.01` sai 0, "nada a fazer" nos dois.
- `grep -h origemCommit src/content/legal/lottoexpert-*.pt.md` dá `3a499cb63d882fcd8593b733a049c7fd43ec0920` nos dois;
  `grep -l pendente` nos mesmos arquivos não acha nenhum.
- `grep -nE "R\\$ ?[0-9]|[0-9]+[.,]90" src/content/legal/lottoexpert-terms.*.md` não acha nada.
- `npm run build && python3 tools/check_site.py` sai 0. São esperados 2 avisos "texto da ref padrão ≠ origemCommit" e os
  avisos de tag de `apps.ts`. "Origem ausente" do lotto-expert reprova.
- `grep -l "1 de janeiro de 2027"` acha `dist/lottoexpert-privacy.html` e `dist/lottoexpert-terms.html`;
  `grep -l "January 1, 2027"` acha os dois em `dist/en/`.
- `grep -ci chargeback` é maior que 0 em `dist/lottoexpert-privacy.html` e em `dist/en/lottoexpert-privacy.html`.
- O relatório do `site-qa` confere, no en, cada frase mudada da §4 dos termos e das §1, §4.3, §4.10, §8 e §9.1 da política.
- `git diff --stat` contra `origin/develop` só toca os arquivos-alvo e `.claude/context/`. Contrato byte a byte,
  `npm run test:convite` e html-validate verdes.
- **Não é critério** o `--check` sem `--ref`: com a `master` local em `520d047`, ele sai 1, "à frente/divergente".

**Só no navegador:** (360 e 1280, pt e en)
- `/lottoexpert-terms.html` e `/en/lottoexpert-terms.html`: data nova no topo; §4 com a tabela de duas colunas, sem
  nenhum valor em R$, e sem a página rolar de lado.
- `/lottoexpert-privacy.html` e `/en/lottoexpert-privacy.html`: data nova; §4.10 "de Assinatura e de Compra", com a
  contestação de cobrança; tabela do §9.1 sem a página rolar de lado; trocar de idioma mantém a seção.

O usuário reporta. Este roteiro cobre o do WP-44 se os dois saírem juntos.

**Ordem de publicação.**
- **O texto pode ir ao ar antes da 2.09.01 na Play.** A D51 cita só o texto da 2.09.00, mas o motivo dela vale aqui. A
  §4.10 descreve o servidor, que já recebe essas notificações, e `infra/` não mudou entre as duas tags. A §4 vale para
  qualquer versão: "Se o app mostrar um valor diferente, vale o exibido na Google Play".
- **Falta a confirmação do usuário, no `/release`.** A D51 não cobre este texto pela letra, e a H104 (3) do app manda
  espelhar "depois da versão publicada". A confirmação não trava o código.
- **Custo de publicar antes:** até atualizar, quem tem uma versão anterior lê no app termos com outra data e com valores.
- **WP-44 e WP-46 num só `/release`, recomendado.** O WP-44 está em `develop` e não foi ao ar, e todo release leva
  `develop` inteira. Juntos, os termos mudam uma vez só para o público. Se este WP atrasar, o WP-44 sai antes, porque a
  política no ar ainda não cita as notificações da Google Play.
- **Antes da primeira troca de preço**, este WP e o WP-45 precisam estar no ar.

**A versão na landing (WP-45).** O portão é outro: só vai ao ar com a 2.09.01 em produção, confirmada pelo usuário.
Commits separados na mesma branch não bastam, porque o release leva `develop` inteira. `apps.ts` e o comentário já são
arquivos-alvo do WP-45, que tem o mesmo tipo de portão e ainda não foi enviado. **Emenda proposta ao WP-45, a aprovar
pelo usuário:**
- `src/i18n/apps.ts:56`: `tag: 'v2.09.01'`, `atualizadoEm: '2027-01-01'` (data do commit da tag, que o §21 confere).
- `src/i18n/lottoexpert.ts:31`: "Termos §4 @v2.09.00" passa a "@v2.09.01", onde a frase do `lead` é literal. A linha
  citada para a nota de idade (pt:34, en:33) não muda. Nenhum texto publicado muda.
- O portão, o passo 4 e os critérios do WP-45 passam de 2.09.00 para 2.09.01.

Se o usuário quiser a landing no ar já com a 2.09.00 em produção, o WP-45 fica como está e a 2.09.01 vira WP próprio.

**Irreversível:** nenhuma URL muda. Texto legal publicado vale como declaração da GHF na data, e a tradução também. Os
apps instalados abrem a mesma `/lottoexpert-privacy.html` e veem o texto novo, sem redirecionamento.

**Risco:** alto (texto legal). O que pode dar errado: (a) usar `c3d75ded`, ver a recusa e contornar com `--forca`; (b)
deixar no en uma frase da 2.09.00 que o `check_site.py` não acusa; (c) sair da branch do WP-45 e levar a landing junto.

## Veredito de arquitetura (2027-01-01, `site-arquiteto`)

**Aprovado para o texto legal, sem ADR novo. Reprovada a versão da landing neste WP**, por ter outro portão de
publicação: vai pelo WP-45. (1) URL contratual: muda o conteúdo de duas páginas, não o caminho. (2) Fonte única: o pt sai
do commit do app pelo script (ADR-004). (3) Nenhuma marcação nova. (4) O deploy não muda. (5) pt e en no mesmo PR. (6) Sem
rastreador novo.

## Execução (2027-01-01)

**Autorização do usuário.** O agente propôs: este WP entre o WP-44 e o WP-45; o WP-45 passa para a 2.09.01; push das duas
branches e dois PRs para `develop`; texto legal no ar antes da 2.09.01 na Play. Resposta literal: "pode montar a versao
completa vou subir a versao atualizada agora".

**Verificação:** build, `check_site.py` (4 avisos: 2 da `master` local do app, 2 de tag em `apps.ts`), `test:css`,
`test:landing`, `test:convite`, unittest, contrato byte a byte, html-validate e `sync_legal --check --ref v2.09.01`
verdes. `lychee` não rodou (o CI cobre).

**Auditoria:** `site-qa` sem bloqueio, en fiel ao pt em todas as frases mudadas; corrigido "with a 3-day free trial" na
tabela da §4. `site-seo-perf` sem achados, Lighthouse mobile 100 nas quatro categorias nas 4 páginas. Dois achados no texto
do app foram para `achados-novos.md`.

**Por que `blocked`:** restam só passos do usuário: o roteiro "Só no navegador", o merge e o `/release`.

**Publicado em 2027-01-02** (PR #104, `0af8246`). No ar conferido: páginas iguais ao `dist/` do commit, datas novas nas 4
legais, landing sem preço e `test_convite.mjs --producao` verde. O roteiro "Só no navegador" não foi relatado pelo usuário;
por isso segue `blocked`.
