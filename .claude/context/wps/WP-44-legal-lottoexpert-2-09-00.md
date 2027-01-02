---
id: WP-44
titulo: Política e termos do LottoExpert no site são os da 2.09.00
area: legal
status: blocked
depende_de: []
adr: [ADR-001, ADR-004, ADR-007, ADR-010]
spec: ""
decisoes: [D7, D14, D51]
tamanho: S
risco: alto
visual: true
branch: feat/wp-44-legal-lottoexpert-2-09-00
---

# WP-44 — Política e termos do LottoExpert no site são os da 2.09.00

**Depende de:** — (nem do WP-45 nem da D51) · **Achados roteados:** nenhum. `SYNC-LEGAL-REF-LOCAL-01` se
repete aqui e continua fora (ver "Fora").

**Pedido do usuário (2027-01-01):** "pode ver ser tem algo para atualizar nos termos e politica do
loto-expert. vou subir uma versao que vai permitir eu trocar o preço na loja e ja refletir no app. Pode
verificar, se tiver crir os /novo-wp para implementarmos pois a versao ja esta testada esperando subir com
a politica e termos ajustados".

**Objetivo:** as páginas de política e de termos do LottoExpert, em pt e en, publicam o texto do commit da
tag `v2.09.00` do app, de 31 de dezembro de 2026.

**Contexto** (medido em 2027-01-01, site em `8f95df9`):

- **O site está atrás.** `python3 tools/sync_legal.py lottoexpert --check --ref v2.09.00` diz "atrás" nos
  dois documentos. O site tem `lastUpdated: 2026-11-24` e `origemCommit: 9f5b67fe` (v2.08.00). A tag
  `v2.09.00` é `13801c8d49edca84f89457d787146aa54efbd6ea`, igual a `origin/master` do app.
- **Falso verde sem `--ref`.** O script lê a `master` **local** do app, parada em `520d047` (2026-12-04), e
  diz "nada a fazer". É o mesmo caso do WP-42.
- **Política, o que muda:** data; §4.3 (um item novo); §4.10 nova, "Notificações de Assinatura do Google Play
  (RTDN)"; §8 (um item); §9.1 (uma linha da tabela).
- **Termos, o que muda:** data; §1 (conferência "manual e automática; para assinantes Premium, também com resumo
  por notificação"); §4 (frase nova: "Os valores desta seção são de referência. Vale o preço exibido na Google
  Play no momento da compra."). A tabela de preços continua com R$ 7,90, R$ 34,90 e R$ 69,90.
- **A política no ar omite um tratamento que já acontece.** O RTDN recebe eventos reais de assinatura desde
  dezembro (`.claude/context/wps/WP-188-*.md` em `origin/master` do app: `apply` provado em 2026-12-05,
  "eventos reais de assinatura entre 16 e 30/12"). Em 2027-01-01, `/lottoexpert-privacy.html` no ar tem a data
  de 24 de novembro e nenhuma ocorrência de "RTDN". Por isso o WP é urgente mesmo sem a versão nova.
- **Sem `.en.md` no app** (`git ls-tree v2.09.00 docs/`): o en é traduzido aqui por `site-legal` (D7).
- **Simulado num clone fora do repositório, com a mesma tag:** a cópia sai 0 e deixa `pendente: ["en"]` nos dois
  `.pt.md`. Depois dela, a política tem 13 `###` (eram 12), 87 itens de lista (79), 19 linhas de tabela (18) e
  14 links (12). Os termos têm 34 itens de lista (33). O §12 do `check_site.py` cobra os mesmos números no en.
- **As caixas de destaque não mudam:** a §2 segue com 4 notas; `CAIXAS_LEGAIS` e `global.css` ficam como estão.
- **A landing não contradiz o texto novo.** O RTDN não envia jogos, estratégias nem histórico de apostas, que é
  do que `src/i18n/lottoexpert.ts:216` e `:405` falam. A conferência já é "Automática" nos dois planos
  (`:196`, `:385`, e a frase de `:118` e `:307`). Era o §1 antigo dos Termos que destoava dela.

**Ler antes:** `.claude/commands/legal.md` (passos 2 a 5); ADR-004 §1–4; `.claude/agents/site-legal.md`;
`git -C ../lotto-expert diff v2.08.00 v2.09.00 -- docs/PRIVACY_POLICY.md docs/TERMS_OF_SERVICE.md`.

**Arquivos-alvo:**
- `src/content/legal/lottoexpert-privacy.pt.md` e `lottoexpert-terms.pt.md` (corpo **só** por
  `tools/sync_legal.py`; à mão, só a retirada da chave `pendente`)
- `src/content/legal/lottoexpert-privacy.en.md` e `lottoexpert-terms.en.md` (`site-legal`)

**Fora:** o preço na landing e a `tag` de `apps.ts` (WP-45); `tools/sync_legal.py`
(`SYNC-LEGAL-REF-LOCAL-01`, WP próprio); qualquer arquivo de `../lotto-expert`, inclusive `git fetch`.

**Passos:**
1. **Pré-voo.** `git -C ../lotto-expert rev-parse 'v2.09.00^{commit}'` =
   `13801c8d49edca84f89457d787146aa54efbd6ea`; senão, parar. A branch sai de `develop`.
2. `python3 tools/sync_legal.py lottoexpert --ref v2.09.00`. **Sempre com `--ref` e nunca `--forca`.**
3. `site-legal` traduz só o que mudou no `git diff` dos `.pt.md`, cláusula por cláusula. Põe
   `lastUpdated: "2026-12-31"` e "December 31, 2026", e tira `pendente` dos `.pt.md`. O inglês antigo da §4.10 está em
   `git show 800cd08:src/content/legal/lottoexpert-privacy.en.md` e serve **só de vocabulário**: o pt mudou. O
   texto novo cita a fila do Pub/Sub, com o identificador da compra por até cerca de 24 horas, e o antigo não.
4. `/verify`, `gen_estado.py`, `check_plano.py`. Auditoria em paralelo (`site-qa`, `site-seo-perf`).
5. PR para `develop`; depois, `/release` (usuário).

**Critérios de aceite:**
- `python3 tools/sync_legal.py lottoexpert --check --ref v2.09.00` sai 0, "nada a fazer" nos dois.
- `grep -h origemCommit src/content/legal/lottoexpert-*.pt.md` dá
  `13801c8d49edca84f89457d787146aa54efbd6ea` nos dois; `grep -l pendente` não acha nenhum.
- `npm run build && python3 tools/check_site.py` sai 0. Com a `master` local do app atrasada há 2 avisos
  "texto da ref padrão ≠ origemCommit", esperados. "Origem ausente" do lotto-expert reprova.
- **Não é critério** o `--check` sem `--ref`, nem `--todos --check`: com a `master` local em `520d047` eles saem 1,
  "à frente/divergente", nos dois documentos do LottoExpert. Ninguém usa `--forca` para calá-los.
- `grep -l "31 de dezembro de 2026" dist/lottoexpert-privacy.html dist/lottoexpert-terms.html` acha os 2, e
  `grep -l "December 31, 2026" dist/en/lottoexpert-privacy.html dist/en/lottoexpert-terms.html` acha os 2.
- `grep -c RTDN` é maior que 0 em `dist/lottoexpert-privacy.html` e em `dist/en/lottoexpert-privacy.html`.
- `git diff --stat` contra `develop` só toca os arquivos-alvo e `.claude/context/`. Contrato byte a byte,
  `npm run test:convite` e html-validate verdes.

**Só no navegador:** (360 e 1280, pt e en)
- `/lottoexpert-privacy.html` e `/en/lottoexpert-privacy.html`: data nova no topo; §4.10 depois da §4.9; linha
  nova na tabela do §9.1, sem a página rolar de lado; trocar de idioma mantém a seção.
- `/lottoexpert-terms.html` e `/en/lottoexpert-terms.html`: data nova; §1 com a conferência automática; §4 com a
  frase dos valores de referência logo abaixo da tabela de preços.

O usuário reporta.

**Ordem com a subida do app na Play.**
- **Decidido (2027-01-01, usuário, registrado na D51): o site pode publicar antes da 2.09.00 na Play.** O que segue é o
  contexto de antes da resposta.
- **Não há regra decidida para este caso.** A D44 valia para o deploy único, já publicado. A D50 (b1) vale para a
  landing do TopoWalk. O "só com o app em produção" do WP-42 foi argumento daquele texto, não regra geral.
- **O que o usuário pediu:** a versão "esperando subir com a politica e termos ajustados". Leitura do agente: o
  site publica antes da subida, ou junto dela.
- **O que o app registra:** a H101 (2) (`humano.md` em `origin/master`) diz para republicar os Termos "quando a
  versão sair". As duas leituras diferem; o usuário confirma a ordem no `/release`.
- **Publicar antes não descreve um app que o usuário não tem.** O RTDN já roda no servidor. A 2.08.01 já confere
  sozinha na versão gratuita e dá o resumo por notificação no Premium (`PaywallBottomSheet.kt:101-102@v2.08.01`).
  A frase dos valores de referência vale para qualquer versão.
- **Custo de publicar antes:** até atualizar, quem está na 2.08.01 lê dentro do app os Termos de 24 de novembro
  (`TermsOfUseContent.kt`) e, no site, os de 31 de dezembro.
- **O `/release` deste WP não espera o WP-45.** Se o WP-45 já estiver em `develop`, os dois sobem juntos: neste
  caso, mesclar o WP-45 só depois deste `/release`.

**Irreversível:** nenhuma URL muda. Texto legal publicado vale como declaração da GHF na data, e a tradução
também. Os apps instalados abrem a mesma `/lottoexpert-privacy.html` (`AboutScreen.kt:44@v2.09.00`) e veem o
texto novo, sem redirecionamento.

**Risco:** alto (texto legal). O que pode dar errado: (a) rodar sem `--ref` e concluir "nada a fazer"; (b) usar
`--forca` na ref padrão, o que devolveria o texto antigo; (c) reaproveitar o inglês antigo da §4.10 e omitir a
retenção de 24 horas do identificador da compra.

## Veredito de arquitetura (2027-01-01, `site-arquiteto`)

**Aprovado.** (1) URL contratual: muda o conteúdo de duas páginas, não o caminho. (2) Fonte única: o pt sai do commit
do app pelo script (ADR-004). (3) Nenhuma marcação nova. (4) O deploy não muda. (5) pt e en no mesmo PR; `pendente`
reprova o `check_site.py`. (6) Sem rastreador novo no site. Sem ADR novo: `--ref` explícito já é previsto no ADR-004 §1.

## Execução (2027-01-01)

Implementado em `3cecf3e` (planejamento em `790387f`). Nada foi enviado ao remoto. Status segue `doing`: falta o
roteiro "Só no navegador" do usuário. Depois, PR para `develop` e `/release`, quando o usuário pedir.

**Verificado:**
- `gen_estado.py --check`, `check_plano.py`, `test:css`, `test:landing` e build (27 páginas) verdes.
- `check_site.py`: "site consistente", 4 avisos (2 esperados, da `master` local do app; 2 de tag em `apps.ts`).
- unittest (52), contrato byte a byte, `test:convite` e html-validate verdes.
- `sync_legal.py lottoexpert --check --ref v2.09.00`: "nada a fazer".
- `lychee` não rodou (não está instalado; o CI cobre).

**Auditoria:**
- `site-qa`: sem bloqueio; en fiel ao pt. Em Chrome headless a 360 e 1280, a tabela do §9.1 rola na própria caixa e a
  troca de idioma mantém a seção. Não substitui o roteiro do usuário.
- `site-seo-perf`: Lighthouse mobile 100/100/100/100 nas 4 páginas; LCP 1,43 s (política) e 1,28 s (termos), dentro
  do orçamento.

**Exceção ao critério de diff:** `tools/gen_estado.py` também mudou (2 linhas da `SEQUENCIA`, WP-44 e WP-45),
autorizadas pelo usuário na D51.

**Achados** (em `achados-novos.md`): 4 de texto legal, para o repositório do app; `OVERFLOW-LANDING-1PX` ampliado às
legais.

**Bloqueio (2027-01-01):** só por passos do usuário: confirmar o roteiro "Só no navegador" e pedir o `/release`. O PR #101
foi mesclado em `develop`. Nenhum trabalho do agente pendente.

**Publicado em 2027-01-02** (PR #104, `0af8246`). No ar conferido: páginas iguais ao `dist/` do commit, datas novas nas 4
legais, landing sem preço e `test_convite.mjs --producao` verde. O roteiro "Só no navegador" não foi relatado pelo usuário;
por isso segue `blocked`.
