---
id: WP-34
titulo: As capturas da landing do LottoExpert mostram o app 2.07.02 em tema claro
area: landing
status: todo
depende_de: []
adr: [ADR-006, ADR-007]
spec: ""
decisoes: [D26, D33, D35]
tamanho: S
risco: medio
visual: true
branch: feat/wp-34-capturas-lottoexpert-tema-claro
---

# WP-34 — As capturas da landing do LottoExpert mostram o app 2.07.02 em tema claro

**Depende de:** as capturas do usuário. É dependência externa e não é WP: o pré-voo confere que os
arquivos chegaram e passam no checklist de entrega abaixo. Antes disso, o WP não começa.
**Achados roteados:** nenhum. Os desta escrita foram para `WP-10` (`LOTTO-CAPTURAS-PENDENTES-TEMA-CLARO-01`),
`WP-20` (`LOTTO-OG-TEMA-CLARO-01`) e `WP-29` (`LOTTO-CONVITE-CAPTURA-TEMA-CLARO-01`).

**Base:** a branch sai de `feat/wp-08-layout-unico` (integração do deploy único, D13), como o WP-32.
O PR mira a integração. A posição na `SEQUENCIA` é do usuário. O par de copy é o WP-33 (a divisão está
justificada no fim do WP-33).

**Objetivo:** as três capturas da landing do LottoExpert (hero, fechamento e bolão), em pt e em en, são
do app 2.07.02 em tema claro (D35). O conteúdo de cada uma é a tela real, sem edição (D26), e o `alt`
de cada uma descreve a tela nova.

**Contexto** (medido em 2026-11-29):
- **Pedido do usuário (2026-11-29), decidido na D35:** "usar capturas do app em tema claro, não escuro,
  porque é o que a maioria dos usuários usa".
- `src/assets/img/lottoexpert/hero.png`, `fechamento.png` e `bolao.png` são PNG de 1080×1920, com
  luminância média de **51, 53 e 58** em 255 (PIL, `ImageStat` em `L`). São tema escuro, da 2.06.00
  (`src/components/LottoExpert.astro:5-8`). O componente importa as três em `:11-13` e as passa ao
  template em `:27`. O `astro:assets` redimensiona e converte (ADR-006, `check_site.py` §13).
- **As landings em en usam as mesmas imagens.** `LottoExpert.astro` é comum a `/lottoexpert.html` e a
  `/en/lottoexpert.html` (`:1-2`). Trocar os arquivos troca as duas, e o `alt` en continua dizendo
  "(app interface in Portuguese)" (`src/i18n/lottoexpert.ts:237`).
- **Os `alt` descrevem a tela.** Ficam em `src/i18n/lottoexpert.ts:51`, `:60` e `:67` (pt) e em
  `:237`, `:246` e `:253` (en). A Home da 2.07.01 mudou texto (WP-220, `50cea9e2`, `HomeScreen.kt`), e
  o `alt` só muda se a tela nova divergir dele. A frase nova segue a D25 e não fala em ganho.
- **Fora deste WP, com destino:**
  - o `og:image` da landing, `public/assets/lottoexpert_app_mockup.png` (luminância 46), está congelado
    em `tools/contrato.sha256:3` até o deploy único; ele vai para o WP-20;
  - a captura da prévia do convite vai para o WP-29;
  - as capturas do scanner e da prestação de contas, que ainda faltam, vão para a fatia 9 do WP-10.
  As três seguem a D35.
  A régua de tema vale só para o LottoExpert, e as landings dos outros apps não mudam.

**O que o usuário entrega** (do aparelho dele, como o scanner do WP-10):
1. **Telas, uma por arquivo, nos mesmos enquadramentos de hoje:**
   - Início (as loterias com a data do próximo sorteio e a estimativa de prêmio);
   - fechamento da Lotofácil (a explicação da garantia de pontos e a lista de matrizes);
   - um bolão lacrado (valor da cota, total arrecadado, compartilhar, bolão recorrente e a lista de
     participantes com a situação do pagamento).
2. **App 2.07.02** (Configurações → Sobre mostra a versão) em **tema claro**.
3. **Retrato, PNG, 1080×1920 ou maior em 9:16.** Sem moldura de terceiros, sem edição e sem anotação.
   A barra de status pode vir: o agente recorta só ela, como no precedente da fatia 9 do WP-10
   (`handoff.md` §2).
4. **Sem dado pessoal visível:** nome, e-mail, telefone e localização (D26). No bolão, participantes
   com nome fictício, como o bolão de exemplo "Turma do Trabalho" (D32). Captura com dado pessoal volta
   ao usuário.

**Ler antes:** a D26, a D33 (b) e a D35 em `decisoes.md`; `src/components/LottoExpert.astro`; os
`alt` citados; e `design/REVISAO-VISUAL.md` §7 (moldura de aparelho e fundo da landing).

**Arquivos-alvo:** `src/assets/img/lottoexpert/hero.png`, `fechamento.png` e `bolao.png`, substituídos
no mesmo caminho; `src/i18n/lottoexpert.ts`, só os seis `alt` e as linhas do cabeçalho que citam a
2.06.00 como versão das capturas; e o comentário de `src/components/LottoExpert.astro:5-8`. Nada em
`public/`, nem `tools/contrato.sha256`.

**Passos:**
1. Pré-voo: os três arquivos passam no checklist de entrega. Medir a luminância média de cada um e
   registrar o número no WP.
2. Recortar só a barra de status, se houver, e substituir os três PNG. Nada além disso no conteúdo.
3. Revisar os seis `alt` contra as telas novas: pt e en no mesmo commit (ADR-007), com a D25 para
   frase nova.
4. Atualizar a versão (2.06.00 → 2.07.02) nos comentários de origem.
5. `/verify`. Depois, o roteiro do navegador e o `site-ux` (AUDITAR) sobre o contraste da tela clara
   na moldura e no fundo da landing.

**Critérios de aceite:**
- Luminância média de cada uma das três ≥ 150/255, com o comando do passo 1 e a saída colada no WP.
  O limiar é a linha de corte entre as escuras (51–58) e uma tela clara. Se uma captura clara real
  medir abaixo, o número e o motivo vão para o WP, e o usuário decide.
- `file src/assets/img/lottoexpert/*.png`: PNG em retrato, 9:16, com largura ≥ 1080.
- `npm run build && python3 tools/check_site.py` verde: §13 imagem exibida e §14 metadados. Também
  `cd dist && sha256sum --quiet -c ../tools/contrato.sha256` e `npx html-validate 'dist/**/*.html'`.
- `python3 tools/lighthouse.py` dentro do orçamento (`tools/orcamento-lighthouse.json`) na landing pt
  e en. A captura clara pode pesar mais depois de convertida.
- `git diff --stat` só com os arquivos-alvo.

**Só no navegador:** `python3 -m http.server 8080 -d dist`, em `/lottoexpert.html` e
`/en/lottoexpert.html`, a 360, 768 e 1280 px:
- as três capturas em tema claro, dentro da moldura de aparelho (D33 (b)), sem corte do conteúdo
  da tela;
- o contraste da tela clara com o fundo e o acento da landing (`design/REVISAO-VISUAL.md` §7), sem
  área estourada;
- o `alt` coerente com a tela (inspecionar o elemento);
- nenhum dado pessoal visível.
O usuário reporta. Sem o relato, o WP não fecha.

**Risco:** médio.
- A tela clara num fundo pensado para captura escura pode mudar o equilíbrio visual da landing. Isso
  só o navegador e o `site-ux` provam; por isso não é S + baixo, que pularia o desenho.
- PNG claro com mais detalhe pode estourar o orçamento de bytes.
- Captura com dado pessoal ou de versão errada volta ao usuário e atrasa o WP.
