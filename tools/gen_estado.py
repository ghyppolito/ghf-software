#!/usr/bin/env python3
"""Gera .claude/context/ESTADO.md a partir dos front-matters dos WPs.

O front-matter de cada WP é a **fonte de verdade** do status; o ESTADO.md é uma
visão gerada. Rode depois de alterar qualquer `status:` e faça commit dos dois.
`python3 tools/gen_estado.py --check` só compara e falha se o arquivo estiver
desatualizado (é o que o CI roda a partir do WP-05).

Mesmo desenho do lotto-expert e do personal-trader (D6).
"""
import glob
import os
import re
import sys

CONTEXTO = ".claude/context"

# Sequência recomendada. Escrita à mão de propósito: a ordem é decisão de produto,
# não derivável do grafo — o grafo só diz o que é *possível*. WP `done` some
# sozinho da tabela; dependência não-`done` aparece como aviso.
SEQUENCIA = [
    ("A · LottoExpert 2.05.02 — publicar política, termos e landing antes de qualquer evolução do site", [
        ("WP-01", "política de privacidade e termos de uso do LottoExpert estão em 23/07/2026 no site e em 12/10/2026 no app (`../lotto-expert/docs/`, commit b5d4ca6): Teimosinha, prestação de contas, premium 14 dias, restauração, Gson, 'Termos de Uso'. Texto legal, risco alto — espelha, não redige"),
        ("WP-02", "landing do LottoExpert não cita Teimosinha nem prestação de contas do bolão; D1 decide o que destacar. Copy sob a régua de jogo responsável (`check_site.py`)"),
        ("WP-04", "OG image do convite de bolão aponta para `logo_transp.png`, que não existe — convite sai sem imagem no WhatsApp; ampliado (2026-10-12): política do Pole Position espelhada do app (setembro/2026, `POST_NOTIFICATIONS`). S, risco alto (legal), entra na mesma publicação"),
        ("WP-03", "publicar `develop → master` (Pages): 10 commits de TopoWalk/Pole Position já esperam + WP-01/02/04. Só o usuário mescla; o agente prepara e confere"),
    ]),
    ("B · fundação — rede de segurança, build e fonte única, nesta ordem", [
            ("WP-07", "stack com build (D2, recomendada Astro): spike que prova URLs contratuais preservadas, `.well-known` e convite intactos, deploy do Pages por Actions; ADR-002. L, risco alto"),
        ("WP-08", "migração das 10 páginas para layout e componentes únicos (nav, footer, tema, i18n por rota `/en/`); conteúdo legal em markdown renderizado. L, depois do WP-07"),
        ("WP-09", "legal como fonte única: `tools/sync_legal.py` importa do repositório do app, data no front-matter, CI acusa divergência. M, depois do WP-08"),
        ("WP-14", "README e `docs/ARQUITETURA.md` refletem a stack nova; `CLAUDE.md` seção Comandos atualizada. S, fecha a trilha B"),
    ]),
    ("C · evolução — design, SEO, performance e medição; WP-06 e WP-19 podem rodar a qualquer momento (são sessões do usuário no Claude Design)", [
        ("WP-44", "política e termos do LottoExpert da 2.09.00: RTDN na política, preço de referência nos termos; origem = tag `v2.09.00` com `--ref` explícito, en traduzido. Legal, S, risco alto, visual · `/release` junto do WP-46, pode sair antes da versão na Play"),
        ("WP-46", "política e termos do LottoExpert da 2.09.01: sem valor de plano nos termos, compra e contestação na §4.10 da política; origem = tag `v2.09.01` com `--ref` explícito, en traduzido. Legal, S, risco alto, visual · `/release` junto do WP-44, antes da primeira troca de preço"),
        ("WP-45", "landing do LottoExpert sem preço fixo (D51 b): vale o preço da Google Play; textos aprovados pelo usuário antes do código. S, visual · `/release` com a 2.09.01 em produção e antes da primeira troca de preço"),
        ("WP-42", "política e termos do LottoExpert da 2.08.00 (D46): origem = tag `v2.08.00` com `--ref` explícito, en traduzido; frases da landing sobre servidores e bolão aprovadas pelo usuário antes do código. Legal, M, risco alto, visual · trava o deploy único (D13); sai de `feat/wp-08-layout-unico`"),
        ("WP-06", "brief de design (`design/BRIEF.md`) e sessão no Claude Design (D4): tokens, nav, footer, hero, card de app, seção de features, página legal; export em `design/handoff/<data>/`. Independe da stack"),
        ("WP-19", "export da rodada 3 entregue e auditado; falta o usuário: checklist de navegador da rodada 3 (visual: true)"),
        ("WP-22", "a11y e i18n sem redesign: 26 achados da varredura de 2026-10-16 (360 px nas legais primeiro, <main>, headings, foco/alvo, contraste do rodapé, rótulos pt na /en/); M, visual, antes do WP-10 e do deploy único (D13)"),
        ("WP-25", "dependências sem aviso do npm audit: Astro 7.4.7, Node 22.23.4, satteri 0.4.7; S, risco alto (deploy); entre as fatias 1 e 2 do WP-10 (usuário, 2026-11-21)"),
        ("WP-30", "revisão visual antes do deploy único (D33): direção + Home do estúdio → LottoExpert → propagação; pausa as fatias 7/8/9/10b do WP-10. L, visual"),
        ("WP-10", "redesign da home e das landings de app com o handoff: hierarquia por app, anatomia única de landing, página legal legível; aceite final feito (CI do #37 verde, a11y 100 em 27 páginas, contraste AA, navegador A a E aprovado), Safari e Firefox só depois do deploy. L, `visual`"),
        ("WP-32", "lab do Lighthouse com gzip, como o Pages (emenda da D20); recalibra `bytes_total` com o transferido comprimido antes da fatia 10b do WP-10. S, risco médio (gate de CI); sai de `feat/wp-08-layout-unico`"),
        ("WP-33", "copy do LottoExpert na régua de publicidade do app 2.07.02 (D36 decidida: literal do app, 'Pro'): conferência deixa de ser vendida como paga, sem ROI; regra `COPY_PUBLICIDADE_LOTTO` no `check_site.py`. M, visual; sai de `feat/wp-08-layout-unico`, vai no deploy único"),
        ("WP-27", "termos de uso do EclipseGo (UE, D28 B) e `origemCommit` da política apontando para a `main` do app. Pré-condição cumprida (`docs/TERMS_OF_USE.md`, app `5cd6b83`); EclipseGo ainda sem ficha na Play (D19 e). Legal, risco alto, URL nova"),
        ("WP-26", "termos de uso do TopoWalk (exigência da UE para comerciante, prazo 2027; D28 B: vai no deploy único). Pré-condição: `TERMS_OF_SERVICE.md` na `master` do app, escrito pelo humano. Legal, risco alto, URL nova"),
        ("WP-28", "termos de uso do Pole Position (UE, D28 B). Pré-condição: texto na `master` do app; corrige a origem `../pole-position-app` (PP-ORIGEM-CAMINHO-01). Legal, risco alto, URL nova"),
        ("WP-11", "SEO técnico: sitemap, robots, canonical, hreflang pt/en, JSON-LD (Organization, MobileApplication), OG por página. M, depois do WP-08"),
        ("WP-34", "capturas da landing do LottoExpert em tema claro, app 2.07.02 (D35): troca hero, fechamento e bolão. S, visual; capturas do emulador feitas e auditadas, checklist do navegador ok, CI do #37 verde"),
        ("WP-20", "imagens de compartilhamento 1200×630 (D16 A): marca para home e legais, uma por app, `twitter:card` e `og:image:alt`; 5 JPEG aprovadas (a 360 px também), CI do #37 verde. M, `visual`; prévias no WhatsApp/X/LinkedIn só no deploy único (D13)"),
        ("WP-35", "logo da GHF inteiro, sem 'since 1996' e legível no escuro (D37): símbolo recortado inteiro, logo quadrado do JSON-LD e favicon, `image` do EclipseGo (emenda ao ADR-009 §2); arte e navegador aprovados, CI do #37 verde. M, `visual`; resultados avançados do Google só no deploy único (D13)"),
        ("WP-36", "arquivo de `dist/_astro` sem consumidor não vai ao ar: regra no `check_site.py` (original que nenhuma página transforma, como `eclipse-go.*.png`, e `GHFSoftware.png` de volta a `src/assets/img/`); CI do #37 verde. S, risco baixo"),
        ("WP-21", "title e description de compartilhamento vêm da ficha da Play, em pt e en (copy de produto, passa pelo usuário). M, antes do deploy único (D13)"),
        ("WP-39", "teste automático do link do convite do bolão (D40): tokens do código do app, 1.x à 2.08.00, sobre `dist/` sem rede, no `pr.yml` e no `deploy.yml`; 9 ícones em `contrato.sha256`; roteiro no aparelho. M, risco alto (URL contratual, deploy), visual · trava o deploy único (D13); sai de `feat/wp-08-layout-unico`"),
        ("WP-41", "imagem nova na prévia do convite atual (D42, D43): só os bytes do mockup, 1024×1024, tela do bolão da 2.08.00 em tema claro; o agente compõe, o usuário aprova. M, risco alto (URL fixa, contrato), visual · no deploy único se pronta, sem travá-lo; senão `/release` próprio"),
        ("WP-38", "nome do plano pago do LottoExpert na landing, pt e en (D38: Premium, e Filtros Avançados no lugar de Filtros Pro). S, visual; antes do WP-37 para não mexer duas vezes na mesma copy"),
        ("WP-37", "scanner livre na Mega-Sena e na Lotofácil na landing do LottoExpert, pt e en (D39): textos do WP-225 do app, aprovados no passo 2. M, visual · código entra na integração já (D45); o `/release` exige a 2.08.00 na Play a 100% do rollout, confirmada pelo usuário (D44, D45)"),
        ("WP-43", "landing do TopoWalk na régua da 4.6.1 (D50 decidida: UTM grátis e Perímetro, FAQ \"Camadas importadas\" corrigida, versão em `apps.ts`; sem captura nova). M, visual; PR para `develop`, `/release` só com a versão a 100% na Play"),
        ("WP-31", "conteúdo para SEO (D34): 2 páginas do LottoExpert em pt (fechamento da Lotofácil, bolão), rascunho do agente com origem e aprovação do usuário. M, visual · ⏳ depois do deploy único, `/release` próprio"),
        ("WP-15", "i18n N-línguas: mapa único página → línguas (`src/i18n/idiomas.ts`), pt na raiz e demais em `/<lang>/`, seletor só com as línguas da página, hreflang/x-default das existentes, check_site compara data, seções e tokens entre versões legais; não publica língua nova. D8, ADR-003. M, risco alto, depois do WP-11"),
        ("WP-16", "política do Pole Position em pt/en/es/fr/it/de, traduzida do pt de origem; pré-condição: cláusula de prevalência do pt no app (D8 b1, `PREVALENCIA-PT-NOS-APPS-01`); o espelho pt fica em dia no WP-04. Texto legal, risco alto — prova o processo na política menor"),
        ("WP-17", "política do TopoWalk em pt/en/es/fr/it/de/ru (5.842 palavras × 6 línguas além do pt); PR por língua. L, risco alto, depois do WP-16"),
        ("WP-18", "landings TopoWalk (7 línguas) e Pole Position (6) com copy das fichas da Play; só se D8 (a2/a3), depois do WP-10 para não traduzir duas vezes"),
        ("WP-12", "performance: fontes self-hosted, ícones SVG inline no lugar do Font Awesome, imagens WebP/AVIF com dimensões, Lighthouse ≥ 90 nas 4 categorias em todas as páginas. M, depois do WP-08"),
        ("WP-13", "medição com consentimento ou sem cookie (D3: Plausible/Umami vs GA4 Consent Mode); evento de clique na Play por app. M, depois do WP-08"),
        ("WP-40", "página nova `convite.html` (D41, ADR-060 do app): lê `#d=` e `?d=`, já sem terceiros, ADR-011 antes do código; a antiga não muda. M, risco alto (URL contratual), visual · ⏳ depois do deploy único (D13), branch de `develop`, `/release` próprio, no ar antes do WP-209 do app na Play"),
        ("WP-23", "convite sem terceiros: pako 2.1.0 (sha256 do tarball do npm) e Inter servidos ao lado do convite, `<main>`, `contrato.sha256` novo, convite entra no §15 (a)/(b) e §17 do check_site e no Lighthouse; teste com `?d=` real v1 e v2. M, risco alto (URL contratual), visual · ⏳ só depois do deploy único (D13), branch de `develop`, `/release` próprio"),
        ("WP-29", "imagem da prévia do convite do bolão (D32: caminho novo, 1200×630, tela do bolão da 2.06.00, arte no Claude Design). M, risco alto (URL contratual), visual · ⏳ depois do deploy único e do WP-23, `/release` próprio"),
    ]),
]

# Bloqueios ativos: (WP, motivo, desde). Lista escrita à mão; entrada de WP `done`
# é filtrada, para a tabela seguir o front-matter.
BLOQUEIOS = [
    ("WP-44", "usuário: roteiro do navegador e `/release` (PR #101 já em `develop`)", "2027-01-01"),
    ("WP-46", "usuário: roteiro do navegador, merge do PR e `/release` junto do WP-44", "2027-01-01"),
    ("WP-45", "usuário: roteiro do navegador e LottoExpert 2.09.01 em produção na Play, antes de mesclar o PR (que já inclui o WP-46)", "2027-01-01"),
]

wps = []
for caminho in glob.glob(f"{CONTEXTO}/wps/WP-*.md"):
    fm = open(caminho, encoding="utf-8").read().split("---", 2)[1]

    def g(k, d=""):
        m = re.search(rf"^{k}: (.*?)\s*(#.*)?$", fm, re.M)
        return m.group(1).strip().strip('"') if m else d

    def lista(k):
        return [x.strip() for x in g(k, "[]").strip("[]").split(",") if x.strip()]

    wps.append({
        "id": g("id"), "n": int(g("id").split("-")[1]), "tit": g("titulo"),
        "area": g("area"), "status": g("status"), "tam": g("tamanho"),
        "risco": g("risco"), "visual": g("visual") == "true",
        "dep": lista("depende_de"), "adr": lista("adr"),
        "arq": os.path.basename(caminho),
    })
wps.sort(key=lambda r: r["n"])
por_id = {r["id"]: r for r in wps}

L = [
    "# Estado da execução", "",
    "> **Gerado por `tools/gen_estado.py`.** A fonte de verdade do status é o",
    "> front-matter de cada WP em `wps/` — altere lá e regenere este arquivo.",
    "> Status: `todo` · `doing` · `blocked` · `done` · `adiado`", "",
    f"**{len(wps)} WPs** · {sum(1 for r in wps if r['status'] == 'done')} concluídos · "
    f"{sum(1 for r in wps if r['status'] == 'doing')} em andamento", "",
    "## Sequência recomendada", "",
    "Próximo WP = o primeiro da trilha A cujas dependências estejam `done`. "
    "Reordenar é decisão do usuário (`SEQUENCIA` em `tools/gen_estado.py`).", "",
]
for trilha, itens in SEQUENCIA:
    L += [f"**{trilha}**", "", "| # | WP | Status | Nota |", "|---|---|---|---|"]
    n = 0
    for wid, nota in itens:
        r = por_id[wid]
        if r["status"] == "done":
            continue
        n += 1
        pend = [d for d in r["dep"] if d in por_id and por_id[d]["status"] != "done"]
        if pend:
            nota += f" · ⏳ aguarda {', '.join(pend)}"
        L.append(f"| {n} | [{wid} — {r['tit']}](wps/{r['arq']}) | `{r['status']}` | {nota} |")
    L.append("")

L += ["## Todos os WPs", "",
      "| WP | Título | Área | Tam | Risco | Visual | Depende de | ADR | Status |",
      "|---|---|---|---|---|---|---|---|---|"]
for r in wps:
    L.append(f"| [{r['id']}](wps/{r['arq']}) | {r['tit']} | {r['area']} | {r['tam']} | {r['risco']} | "
             f"{'🖥️' if r['visual'] else ''} | {', '.join(r['dep']) or '—'} | "
             f"{', '.join(r['adr']) or '—'} | `{r['status']}` |")

L += ["", "## Bloqueios ativos", "", "| WP | Bloqueado por | Desde |", "|---|---|---|"]
for wid, motivo, desde in BLOQUEIOS:
    if por_id.get(wid, {}).get("status") == "done":
        continue
    L.append(f"| {wid} | {motivo} | {desde} |")
L.append("")

novo = "\n".join(L)
destino = f"{CONTEXTO}/ESTADO.md"
if "--check" in sys.argv:
    atual = open(destino, encoding="utf-8").read() if os.path.exists(destino) else ""
    if atual != novo:
        print(f"❌ {destino} desatualizado — rode `python3 tools/gen_estado.py` e commite")
        sys.exit(1)
    print(f"✅ {destino} em dia ({len(wps)} WPs)")
else:
    open(destino, "w", encoding="utf-8").write(novo)
    print(f"ESTADO.md: {len(wps)} WPs")
