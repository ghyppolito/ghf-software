---
description: Publica o site — prepara e confere o PR develop → master (Pages serve master); o merge é do usuário
---

**`master` é o site no ar.** Mesclar `develop` nela é deploy — e deploy de texto legal que o app
em produção aponta. Por isso o merge é do usuário; o agente prepara e confere.

**Limites do agente:** nunca faz merge em `master`, nunca faz push sem pedido, nunca altera
`public/CNAME` aqui.

1. **Agente:** `git fetch` e `git log --oneline master..develop`. Liste o que vai ao ar, e
   marque o que é texto legal (urgente) e o que é landing. Se há WP `doing` cujo código está
   em `develop`, diga — vai ao ar pela metade?
   **Portões do deploy único (D13), com parada** — só valem para ele; depois dele, apague este bloco:
   - **D45/D44 (usuário):** a 2.08.00 do LottoExpert está em produção na Play com **100% do rollout**, dito pelo
     usuário nesta sessão. A página pública da Play não mostra rollout parcial: o agente não infere. Sem isso, o
     deploy único não sobe com o WP-37 (a landing diria "livre" antes do aparelho).
   - **D46:** WP-42 `done`, e `python3 tools/sync_legal.py lottoexpert --check --ref v2.08.00` diz "nada a fazer" nos
     dois documentos. A conferência na ref padrão não serve (`SYNC-LEGAL-REF-LOCAL-01`); nunca `--forca`.
   - **D40:** WP-39 `done`, com o roteiro A relatado.
2. **Agente:** na `develop`: `npm ci && npm run build && python3 tools/check_site.py` (confere o
   publicado, `dist/`) e `python3 tools/check_plano.py` verdes.
   Erro aqui **para** o release.
3. **Agente:** checklist do que só o navegador prova, acumulado dos WPs que vão ao ar
   (seção "Só no navegador" de cada WP). Peça ao usuário que olhe **antes** do merge, com
   `python3 -m http.server 8080 -d dist` na `develop` (depois do build).
4. **Usuário:** relata o checklist. Sem o relato, o ritual **não** está concluído.
5. **Usuário:** `gh pr create --base master --head develop` (ou merge direto, como preferir) e
   merge. O workflow `Deploy` (`deploy.yml`) builda e publica `dist/` (Pages em modo "GitHub
   Actions", `PAGES_VIA_ACTIONS=true` desde o WP-07). Confira que o run saiu verde.
6. **Agente, depois do merge, primeiro o deploy único (D13) e só uma vez:** acrescente `lighthouse` aos checks
   obrigatórios de `master` (D22): `gh api -X POST repos/ghyppolito/ghf-software/branches/master/protection/required_status_checks/contexts -f 'contexts[]=lighthouse'`.
   Confira com `.../required_status_checks --jq .contexts`, que deve listar `plano`, `site` e `lighthouse`.
   Depois disso, apague este passo.
7. **Agente, depois do merge:** confira no ar — `curl -sI https://ghfsoftware.com/<página>`
   com 200 e, para texto legal, `curl -s https://ghfsoftware.com/lottoexpert-privacy.html | grep -o "Última atualização: [^<]*"`
   com a data nova. Com `dist/` do commit publicado (`git switch master && git pull && npm ci && npm run build`), rode
   `node tools/test_convite.mjs --producao`: o convite, o `assetlinks.json` e os ícones no ar têm de ser iguais a `dist/`
   (WP-39). Se acusar diferença, repita em 10 min (cache do Pages); se persistir, **avise o usuário na hora**: o rollback
   é dele (D13 (5)). O roteiro B do WP-39, no aparelho, é do usuário. Registre "Publicado em AAAA-MM-DD" nos WPs e atualize o `handoff.md` §6.

Ao fim, relate o que foi publicado e o que ficou com o usuário, dizendo explicitamente se o
checklist do navegador foi **reportado** ou se ficou devendo.
