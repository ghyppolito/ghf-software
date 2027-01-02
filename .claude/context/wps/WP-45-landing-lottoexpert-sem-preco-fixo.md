---
id: WP-45
titulo: A landing do LottoExpert não afirma um preço que a Play pode mudar
area: landing
status: blocked
depende_de: []
adr: [ADR-007]
spec: ""
decisoes: [D51]
tamanho: S
risco: medio
visual: true
branch: feat/wp-45-landing-lottoexpert-preco
---

# WP-45 — A landing do LottoExpert não afirma um preço que a Play pode mudar

**Depende de:** — · **D51 decidida: (b)** (2027-01-01) · **Achados roteados:** nenhum.

**Pedido do usuário (2027-01-01):** "vou subir uma versao que vai permitir eu trocar o preço na loja e ja
refletir no app". O pedido citava só política e termos (WP-44); a landing é consequência achada na verificação.

**Objetivo:** depois de uma troca de preço na Play, `/lottoexpert.html` e `/en/lottoexpert.html` não dizem um valor
errado como se fosse o cobrado.

**Contexto** (medido em 2027-01-01, site em `8f95df9`):

- **O app deixou de ter preço fixo.** Na 2.09.00 o paywall mostra o preço da Play (WP-135 do app,
  `PaywallOfferCopy.kt@v2.09.00`) e os Termos dizem que os valores são de referência (WP-136, §4).
- **A landing tem preço fixo, em pt e en.** `src/i18n/lottoexpert.ts:164-176` (pt) e `:353-365` (en): R$ 7,90,
  R$ 34,90 e R$ 69,90. Quem exibe é `src/components/landing/PlanosNiveis.astro:56-59`.
- **"Menos de R$ 3 por mês" é a frase mais frágil** (`:169` pt, `:358` en). Ela fica falsa com o Anual a partir de
  R$ 36,00, ou seja, com R$ 1,10 a mais. O "(~R$ 2,91/mês)" fica falso com qualquer mudança no Anual.
- **A fonte ainda tem os valores:** `docs/ASO_METADATA.md:68-70@v2.09.00`. A H101 (3) do app pede revisar a ficha
  da Play na troca de preço. O texto deste WP sai da resposta do usuário registrada aqui (D25), não do ASO.
- **Há precedente no site:** a landing do TopoWalk não cita preço, por resposta do usuário ("o preço fica na Play",
  `src/i18n/topowalk.ts:39`).
- **Nenhum outro lugar publicado repete o preço do Premium,** fora os Termos (WP-44). Conferidos: FAQ, Home, JSON-LD (`offers`
  com preço 0, `src/i18n/apps.ts:180-183`), a imagem de compartilhamento e as 5 capturas (os R$ que aparecem nelas são
  custo de jogo, cota e prêmio). `docs/LOTTOEXPERT_README.md:164-166` e `design/handoff/` têm os valores, mas não vão ao ar.
- **Nenhuma regra depende do formato do preço:** `check_site.py` só olha o preço do JSON-LD. As opções (a) e (b)
  foram simuladas num clone: build, `check_site.py`, `npm run test:landing` (65 casos) e html-validate das 2 páginas verdes.
- **A versão da landing também está atrás:** `src/i18n/apps.ts:56` diz `v2.08.01`, `2026-12-04`. O
  `check_site.py` §21 avisa da `v2.09.00` (commit de 2026-12-31).

**Ler antes:** D51; `src/i18n/lottoexpert.ts:160-182`; `src/components/landing/PlanosNiveis.astro`.

**Arquivos-alvo:**
- `src/i18n/lottoexpert.ts` (`planos.lead`, `planos.niveis` e o comentário de origem em `:30`, nas 2 línguas)
- `src/i18n/apps.ts` (só `tag` e `atualizadoEm` do LottoExpert)
- só na opção (b): `src/i18n/landing.ts` (tipo `niveis`, `:63`, e o espelho, `:184`), `tools/fixtures/landing/` (`casos.json`, `valido.json`), `src/components/landing/PlanosNiveis.astro` e o
  comentário de `src/components/landing/Planos.astro:3`

**Fora:** a tabela de preços dos Termos (texto legal, nasce no app); a ficha da Play e o `ASO_METADATA.md` (H101, no
app); a tabela de comparação dos planos.

**Passos:**
1. **Pré-voo:** D51 decidida; senão, parar.
2. **Parada: aprovação do usuário** do texto da opção escolhida, pt e en, caractere por caractere, antes do código.
   Registrar a resposta literal aqui.
3. `site-dev` aplica. O comentário de origem passa a citar os Termos §4 @v2.09.01 e a aprovação do usuário.
   Em (b), saem os campos `preco` e `periodo`, que só `PlanosNiveis.astro` lê, e a função `sep`.
4. `apps.ts`: `tag: 'v2.09.01'`, `atualizadoEm: '2027-01-01'`. A Home mostra essa data como a da última atualização,
   então só vai ao ar com a 2.09.01 em produção, confirmada pelo usuário.
5. `/verify`; auditoria em paralelo (`site-qa`, `site-seo-perf`, `site-ux`).

**Texto proposto.** Derivado dos Termos §4 @v2.09.00. O inglês usa os termos que o WP-44 fixar na tradução dos Termos;
se divergir, a frase volta ao usuário.

*Opção (a), valores com nota*
- `lead` pt: "Planos flexíveis para se adequar ao seu estilo de aposta. Cancele quando quiser. Disponível para compra no app. Os preços são de referência: vale o exibido na Google Play no momento da compra."
- `lead` en: "Flexible plans to fit your betting style. Cancel anytime. Available for purchase in-app. Prices are for reference: the price shown on Google Play at the time of purchase applies."
- Anual pt: "Acesso completo por um ano inteiro." · en: "Full access for a whole year."
- Os três valores ficam. Mensal e Vitalício não mudam.

*Opção (b), sem valores: **escolhida e aprovada*** (2027-01-01). O agente mostrou os textos abaixo, pt e en, com "displayed"
no lugar de "shown" para igualar os Termos do WP-44, e pediu aprovação; resposta literal do usuário: "do lado de ca pode deixar
turo pronto ja vou criar o wp la".
- `lead` pt: "Planos flexíveis para se adequar ao seu estilo de aposta. Cancele quando quiser. Disponível para compra no app: o preço de cada plano é o exibido na Google Play no momento da compra."
- `lead` en: "Flexible plans to fit your betting style. Cancel anytime. Available for purchase in-app: the price of each plan is the one displayed on Google Play at the time of purchase."
- Mensal pt: "Assinatura mensal. Acesso completo. Cancele quando quiser." · en: "Monthly subscription. Full access. Cancel anytime."
- Anual pt: "Assinatura anual. Acesso completo por um ano inteiro." · en: "Annual subscription. Full access for a whole year."
- Vitalício não muda: "Pague uma vez. Use para sempre. Sem renovação automática." · "Pay once. Use forever. No automatic renewal."

*Opção (c), como está:* não há texto novo. Este WP fica só com o passo 4, e cada troca de preço vira um WP.

**Critérios de aceite:**
- As frases de `src/i18n/lottoexpert.ts` são as aprovadas, literais.
- Em (a) e (b), `grep -cE "Menos de R|Under R|2,91|2\.91" dist/lottoexpert.html dist/en/lottoexpert.html` dá 0 nos dois.
- Em (b), `grep -cE "7[,.]90|34[,.]90|69[,.]90"` nas mesmas páginas dá 0.
- `npm run build && python3 tools/check_site.py` sai 0, sem o aviso de tag do LottoExpert. `npm run
  test:landing`, html-validate e contrato byte a byte verdes.
- Em (b), `npm run test:landing` passa com 64 casos: sai "niveis.periodo só no pt", que só testava o campo removido.
- `git diff --stat` contra `develop` só toca os arquivos-alvo e `.claude/context/`.

**Só no navegador:** `/lottoexpert.html` e `/en/lottoexpert.html`, seção de planos, a 360, 768 e 1280. Em (b), ver se os três
cartões sem o valor grande não parecem vazios e se o Anual segue em destaque. Na Home, a data do LottoExpert. O
usuário reporta.

**Quando vai ao ar:** `/release` depois de a 2.09.01 estar em produção (passo 4) e **antes** da primeira troca de
preço. A H100 do app já manda esperar a maioria atualizar para mudar o preço, então há folga. Não segura o
WP-44, que vai antes.

**Risco:** médio. Página de venda: em (a), o valor antigo continua à vista depois da troca, com a nota; em (b), o cartão
perde o elemento de maior peso visual e o `site-ux` precisa olhar a hierarquia.

## Veredito de arquitetura (2027-01-01, `site-arquiteto`)

**Aprovado, sem ADR novo** (D51 e ADR-007 cobrem). Nenhuma URL, rota, língua ou deploy muda; sitemap e JSON-LD também não.
Na Home muda só a data do LottoExpert. **Ordem:** o PR só é mesclado em `develop` depois do `/release` do WP-44 e da 2.09.00
em produção, confirmada pelo usuário, porque todo release leva `develop` inteira. Se a 2.09.00 demorar, `apps.ts` sai do PR
e o texto sem preço pode ir antes.

## Desenho (2027-01-01, `site-ux`)

Sem referência no handoff para cartão de nível sem preço: adaptação com tokens existentes, no molde do `PlanosGratisPro.astro`.
Nome em `<h3>` com `text-h2`; descrição em `text-body text-text-2 text-pretty`. Padding, gap, grid e o destaque do Anual não
mudam. Se os cartões parecerem vazios no navegador, a decisão volta ao usuário.

## Execução (2027-01-01)

Implementado em `0afda52`, mais o ajuste de dois comentários de origem (`src/i18n/lottoexpert.ts:30-32`, `Planos.astro:2-4`) pedido pela auditoria.

**Verificação:** build com 27 páginas; `check_site.py` consistente, com 3 avisos (2 da `master` local do app, 1 do TopoWalk, já em
`TOPO-TAG-4-6-3-01`); `test:landing` 64, `test:convite` 175, `test:css` 21, unittest 52; contrato byte a byte e html-validate verdes.
`lychee` não rodou (o CI cobre).

**Auditoria:** `site-ux` sem bloqueio (contraste de 6,52:1 ou mais; os cartões não parecem vazios); `site-qa` sem bloqueio, com os dois
comentários corrigidos; `site-seo-perf`: Lighthouse 100/100/100/100 em `/lottoexpert.html`, LCP 1,65 s, 219237 bytes de 242117.

**Residuais, para decisão do usuário:**
- destaque discreto do Anual sem o valor grande: o `site-ux` recomenda manter como está;
- a nota "18" e as tabelas ficam sob o h3 "Vitalício" na navegação por headings (baixa; corrigir exigiria heading com texto novo).
  Registrado em `achados-novos.md`.

**Por que `blocked`:** restam só passos do usuário: o roteiro "Só no navegador", o `/release` do WP-44 e a 2.09.00 em produção na Play,
tudo antes de mesclar. Push e PR ainda não autorizados.

## Emenda (2027-01-01): a versão é a 2.09.01

O app gerou a 2.09.01 (tag `v2.09.01`, `3a499cb`) antes de este WP ser enviado. `apps.ts` e o comentário de origem passam
para ela; nenhum texto da landing muda, e nenhum contradiz os Termos novos. Onde o veredito e a execução acima dizem 2.09.00,
vale 2.09.01. A branch foi rebaseada sobre a do WP-46, então o PR deste WP leva também os Termos e a Política. Push e PR
autorizados pelo usuário: "pode montar a versao completa vou subir a versao atualizada agora". O merge espera a 2.09.01 em
produção na Play.

**Publicado em 2027-01-02** (PR #104, `0af8246`). No ar conferido: páginas iguais ao `dist/` do commit, datas novas nas 4
legais, landing sem preço e `test_convite.mjs --producao` verde. O roteiro "Só no navegador" não foi relatado pelo usuário;
por isso segue `blocked`.
