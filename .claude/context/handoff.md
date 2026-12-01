# Handoff

> Reescrito do zero a cada sessão por `/handoff` (`site-docs`). Não acumule histórico aqui —
> histórico é o git, `ESTADO.md` e os ADRs.

**Sessão de 2026-12-01.** Branch `chore/fecha-wp-41` sobre `0a4abb3` (PR #90 aberto para `feat/wp-08-layout-unico`, só docs). Este handoff está em commit local por cima, sem push: o #90 não o tem até o usuário pedir o push. O PR #37 (integração → `develop`) **nunca se mescla antes do deploy único** (D13).

## 1. Onde parei

O usuário mesclou na integração os PRs #81 a #89 (WP-39 código, WP-38, WP-37, WP-42, `release.md` #88, WP-41 #89). Integração em `5c066d7`, CI do #37 verde (run 46731468281). 32 de 42 WPs `done`; na rota do deploy só o **WP-39 está `blocked`**. Decisões novas: D42 a D47, todas em `decisoes.md`.

## 2. Quebrado ou pela metade agora

- Nada quebrado no site. `test_convite.mjs --producao` acusa só o mockup até o deploy (esperado).
- **WP-39 `blocked`** no front-matter, mas o motivo e a data **não estão em `BLOQUEIOS`** do `gen_estado.py` (fora do meu escopo; o usuário não respondeu). Proposta: `("WP-39", "roteiro A do usuário: link real do convite, v1 e v2, no aparelho, e o passo 5 contra o site atual", "2026-12-01")`.
- Os links do emulador (build debug, sem R8) **não valem** para o roteiro A (D47).
- `lychee` não está instalado localmente (o CI cobre). Servidores 8080/8081 parados; emulador 5590 desligado. Outros emuladores e o worktree `../lotto-expert-wp225` são de outras sessões.
- **Sem resposta do usuário:** `OVERFLOW-LANDING-1PX` (nota ou WP); `CONVITE-LINK-PRE-TAG-404-01`; trocar `unshare -rn` por `bwrap`; D13 "2.06.00" valer como "ou posterior"; WP-24 fora da `SEQUENCIA`; arte do WP-29; termos de TopoWalk e Pole Position nas outras línguas (nenhum WP cobre).
- Onboarding do app escondeu o convite recebido na 1ª abertura: `LOTTO-ONBOARDING-ESCONDE-CONVITE-01` (repositório do app).
- Cuidado: `git merge` do agente foi negado; o usuário atualizou a branch com `!`. Não contornar.

## 3. O que só o navegador prova (pendente)

- **WP-39, roteiro A**, no celular com a 2.08.00 do teste interno ou da Play: um link Mega-Sena (2 jogos) e um Lotomania (3 jogos) de "Teste do convite", com concurso, cotas, dezenas e valor (bolão lacrado, cotas pagas); `adb shell pm get-app-links br.com.ghfsoftware.lottoexpert`; 2 fingerprints no Play Console; versão antiga; PC. Depois o B (WhatsApp com link nunca enviado, também do WP-41).
- **WP-37:** landing no aparelho com a 2.08.00 grátis.
- **Card do convite no Firefox:** não provado (print saiu transparente, provável animação; HTML igual ao `master`). **360 px do card** e os viewports não detalhados nos avais do usuário: não provados.
- Grupo F (Safari no iPhone, Firefox), seletor com 3+ línguas (WP-16), itens não medidos do WP-10 (contraste a 768, hover, impressão, `prefers-contrast`): seguem pendentes.
- **Só depois do deploy único:** resultados avançados do Google, prévias do WhatsApp/X/LinkedIn, 404 em subcaminho, Search Console (WP-11, WP-21), URLs dos termos na Play (WP-26 a 28).

## 4. Próxima ação

**Do agente:** nada antes do roteiro A. Depois: `"aparelho": "presente"` em `vetores.json` e fechar o WP-39.

**Do usuário, para o deploy único (intenção: soltar o app nesta semana, sem data-limite):**
1. roteiro A do WP-39 (dois links do app);
2. dizer quando a 2.08.00 estiver a 100% na produção (D44/D45);
3. `/release` com os portões novos de `release.md`, tag `pre-modernizacao`, política de tag, ensaio do rollback e checklist de navegador (D13);
4. `git -C ../lotto-expert fetch origin master:master` (zera os 2 avisos do `check_site.py`);
5. responder a §2. Recusado por ele: WP-31 antes do deploy.

## 5. Decisões não registradas

Nenhuma. D42 a D47 estão em `decisoes.md`. Fica só no WP o que é parâmetro local.

## 6. Esperando publicação

Não há `develop` local. Contagens contra a origem:
- `origin/master..origin/develop`: **8 commits**, só docs; sem texto legal.
- `origin/master..origin/feat/wp-08-layout-unico`: **377 commits** (com merges).

**Texto legal na integração:** o diff de `src/content/legal` contra `origin/master` traz 16 arquivos (8 documentos em pt e en: política e termos de LottoExpert, TopoWalk, Pole Position e EclipseGo). `lastUpdated` pt: eclipsego-privacy 2026-07-13; eclipsego-terms 2026-11-24; lottoexpert-privacy 2026-11-24; lottoexpert-terms 2026-11-24; poleposition-privacy 2026-10; poleposition-terms 2026-11; topowalk-privacy 2026-11; topowalk-terms 2026-11. **Política e termos do LottoExpert de 24/11/2026 esperam o deploy por descreverem a 2.08.00.** Conferido com o diff, não com `sync_legal.py --check`.

Deploy só pelo usuário, via `/release`. Espera o WP-39 `done` (D40) e a 2.08.00 a 100% (D44).
