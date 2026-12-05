---
id: WP-34
titulo: As capturas da landing do LottoExpert mostram o app 2.07.02 em tema claro
area: landing
status: done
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

**Depende de:** ~~as capturas do usuário~~ (texto original: "as capturas do usuário. É dependência externa e não é WP:
o pré-voo confere que os arquivos chegaram e passam no checklist de entrega abaixo. Antes disso, o WP não começa.").
**Atendida em 2026-11-29** por decisão do usuário nesta sessão ("pode usar o emulador"): as capturas vêm do emulador,
não do aparelho do usuário (ver "Origem das capturas" abaixo). Precedente: a D32 (3) já aceitou captura real feita
pelo agente no emulador, com bolão de exemplo.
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
  "(app interface in Portuguese)" (`src/i18n/lottoexpert.ts:252`).
- **Os `alt` descrevem a tela.** Ficam em `src/i18n/lottoexpert.ts:65`, `:74` e `:81` (pt) e em
  `:252`, `:261` e `:268` (en) (linhas conferidas em 2026-11-29, depois do WP-33). A Home da 2.07.01 mudou texto (WP-220, `50cea9e2`, `HomeScreen.kt`), e
  o `alt` só muda se a tela nova divergir dele. A frase nova segue a D25 e não fala em ganho.
- **Fora deste WP, com destino:**
  - o `og:image` da landing, `public/assets/lottoexpert_app_mockup.png` (luminância 46), está congelado
    em `tools/contrato.sha256:3` até o deploy único; ele vai para o WP-20;
  - a captura da prévia do convite vai para o WP-29;
  - as capturas do scanner e da prestação de contas, que ainda faltam, vão para a fatia 9 do WP-10.
  As três seguem a D35.
  A régua de tema vale só para o LottoExpert, e as landings dos outros apps não mudam.

**O que o usuário entrega** (texto original: "do aparelho dele, como o scanner do WP-10"; **substituído em 2026-11-29**
pela origem emulador, abaixo; o checklist continua sendo a régua de aceite das capturas):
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

**Origem das capturas (2026-11-29, decisão do usuário: "pode usar o emulador"):** emulador `lotto-api34`
(`../lotto-expert/scripts/emulador.sh`, serial `emulator-5580`), app 2.07.02 (versionCode 68; Configurações → Sobre
mostra 2.07.02; build debug, billing mock). O emulador não tem dado de ninguém (D26). Enquadramento idêntico às
capturas atuais: `wm size 1080x1920`, densidade 420, barra de status em demo mode (10:00, wifi cheio, bateria 100,
sem notificações); a barra fica, como nas capturas atuais, e o passo 2 não recorta nada.
- hero: Home em plano gratuito (toggle de debug Premium desligado), tema claro, selos PRO.
- fechamento: Lotofácil → Gerador de Fechamentos → aba Fechamento. O título da tela agora é "Montar jogos" (antes
  "Algoritmo Especialista").
- bolão: o "Turma do Trabalho" original (concurso #3092) está sorteado e não lacrado (7/10) e **não foi alterado**:
  fica reservado à prestação de contas da fatia 9 do WP-10, **mas isso não foi verificado**: não se sabe se a prestação de contas aparece num bolão sorteado sem lacre (ver `LOTTO-BOLAO-SORTEADO-SEM-LACRE-01`; a cópia #3093 sorteia em 01/12 e pode servir). Foi copiado (Premium de debug ligado para copiar) para o
  #3093, as 4 cotas marcadas pagas e o bolão lacrado: "Bolão Lacrado · Aguardando sorteio", 10/10, Compartilhar
  Bolão, recorrente, participantes fictícios Eu (Organizador), Ana, Bruno, Carla (D32). O emulador ficou com
  Premium ligado, como estava antes.

**Medição (PIL `ImageStat` em `L`; bytes), 2026-11-29:**

| Arquivo | Atual (luminância / bytes) | Novo (luminância / bytes) |
|---|---|---|
| `hero.png` | 50.9 / 222132 | 219.8 / 227542 |
| `fechamento.png` | 52.8 / 187477 | 198.2 / 192159 |
| `bolao.png` | 58.1 / 205830 | 204.9 / 183155 |

Os três novos: PNG 1080×1920 RGBA. Critério de luminância (≥ 150) cumprido.

**Validação do `site-arquiteto` (2026-11-29): APROVADO.** Não toca URL contratual, `public/`, `contrato.sha256`
nem deploy; imagem sai de `src/assets/img/` pelo `astro:assets` (ADR-006); `LottoExpert.astro` é comum a pt e en,
então a troca vale para as duas línguas no mesmo commit (ADR-007). Os seis `alt` continuam corretos para as telas
novas e não mudam: o do fechamento descreve o conteúdo (garantia e matrizes), não o título da tela, então "Montar
jogos" não o invalida. O cabeçalho de `src/i18n/lottoexpert.ts:3-5` cita v2.06.00 como origem do ASO e do
`FreemiumConfig`, não das capturas, e fica. Muda só o comentário de `src/components/LottoExpert.astro:5-8`
(2.06.00 → 2.07.02, tema claro, D35, origem emulador). Condições: (1) nenhum elemento exclusivo do build debug
(toggle de Premium, menu ou faixa de debug) visível nas três capturas, conferido antes do commit; build debug com
billing mock é aceitável só porque a tela é a mesma do release; (2) `git diff --stat` só com os 3 PNG e o
comentário, mais a escrituração do WP.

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

## Estado (2026-11-29)

Commits `e539a86` (capturas) e o seguinte, HEAD (alt do bolão e orçamento). Status segue `doing`: `visual: true` e o usuário ainda não olhou o navegador. A implementação (cópia dos PNG, comentário, `alt`, JSON do orçamento) foi do agente principal, sem `site-dev`.

- **Auditoria:** `site-qa`, `site-seo-perf` e `site-ux` sem achado alto. As três imagens conferidas sem elemento de debug e sem dado pessoal (condição 1 do arquiteto). Diff conforme a condição 2, mais dois arquivos por decisão do usuário (abaixo).
- **Luminância** (critério ≥ 150): `python3 -c "from PIL import Image, ImageStat; print(round(ImageStat.Stat(Image.open(P).convert('L')).mean[0],1))"` por arquivo. Saída: hero 219.8, fechamento 198.2, bolao 204.9 (antes 50.9, 52.8, 58.1).
- **/verify no HEAD:** `gen_estado`, `check_plano`, build, `check_site` (28 páginas, 808 links), contrato e `html-validate` passaram. O unittest (`test_regras_i18n`/`apps`) passou em `e539a86` e não foi repetido no HEAD. `lychee` não verificado (não instalado; o CI cobre).
- **Lighthouse no HEAD:** "orçamento cumprido". `/lottoexpert.html`: performance 100, LCP 1,65 s, 194 KB, imagens 130 KB (antes 197 e 133 KB). `/en/lottoexpert.html` não é medida pelo lab (usa as mesmas variantes webp; `LH-EN-LOTTOEXPERT-NAO-MEDIDA-01`).
- **Decisões do usuário (2026-11-29):**
  - (a) origem emulador;
  - (b) `alt` do bolão passa a "cotas arrecadadas"/"shares collected" (`src/i18n/lottoexpert.ts:81,268`), porque a tela mostra "Arrecadado 10 / 10" = cotas pagas. Isto **supera** o "os seis `alt` não mudam" do arquiteto;
  - (c) `bytes_imagem` da coluna inteira = medido+20% em `tools/orcamento-lighthouse.json`: `/` 20528, `/lottoexpert` 159366, `/topowalk` 151445, `/poleposition` 188888, `/eclipsego` 53302, legais do LottoExpert 11635, `/eclipsego-privacy` 10393, `/404` 17521; `bytes_total` inalterado. Fecha `ORCAMENTO-LH-IMG-01`.
- **Achados novos:** `LOTTO-BOLAO-SORTEADO-SEM-LACRE-01` (WP-10), `APARELHO-MOLDURA-TELA-CLARA-01` (nota), `LH-EN-LOTTOEXPERT-NAO-MEDIDA-01` (aceito).

**Checklist do usuário** (`python3 -m http.server 8080 -d dist`): `/lottoexpert.html` e `/en/lottoexpert.html` a 360, 768 e 1280 px:
- três capturas claras inteiras na moldura, sem corte nem estouro;
- em 1280, a tela clara do hero não ofusca o botão do Google Play;
- moldura e halo sem borda suja;
- texto das telas legível nos destaques;
- nenhum dado pessoal;
- `alt` do bolão em "cotas".

**Relato do usuário (2026-11-29):** "validei a tela do lotto expert e esta ok", com `dist/` do `a4de650` servido
localmente. Falta o CI do #37 depois do merge do PR do WP para fechar (`done`).

**Fechamento (2026-11-29):** PR #65 mesclado (`5232a5f`); CI do #37 verde nesse commit (run 46333944071: `plano`,
`site`, `lighthouse`). WP fechado (`done`).

Publicado em 2026-12-05 (PR #96, `develop → master`).
