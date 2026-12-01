// Teste do espelho das landings: `exigeEspelho` de src/i18n/landing.ts (ADR-007,
// LANDING-ESPELHO-SEM-TESTE-01). `npm run test:landing` (= node --test tools/test_landing.mjs).
//
// O `.ts` é carregado pelo `runnerImport` do Vite que o Astro já traz (sem dependência nova).
// Fixtures em tools/fixtures/landing/: `valido.json` é um conteúdo completo; `casos.json` muda
// partes dele, e cada caso inválido tem de falhar exatamente pelas linhas de `erros`, nenhuma a
// mais; `ordem` é a ordem das línguas no conteúdo. No fim, as landings de verdade passam, com as
// chaves de imagem lidas do componente.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';

import { runnerImport } from 'vite';

const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const ler = (...partes) => fs.readFileSync(path.join(raiz, ...partes), 'utf8');
const importa = async (arquivo) =>
  (await runnerImport(path.join(raiz, arquivo), { configFile: false, root: raiz, logLevel: 'error' })).module;

const { exigeEspelho } = await importa('src/i18n/landing.ts');
const { ORDEM_APPS } = await importa('src/i18n/apps.ts');
const valido = JSON.parse(ler('tools', 'fixtures', 'landing', 'valido.json'));
const casos = JSON.parse(ler('tools', 'fixtures', 'landing', 'casos.json'));

/** Aplica `{ em: 'en.faq.1', valor }` ou `{ em, apaga: true }`; caminho errado é erro da fixture. */
function muda(conteudo, { em, valor, apaga }) {
  const partes = em.split('.');
  const chave = partes.pop();
  const dono = partes.reduce((o, p) => o?.[p], conteudo);
  assert.ok(dono && typeof dono === 'object', `fixture: caminho ${em} não existe`);
  if (!apaga) dono[chave] = structuredClone(valor);
  else {
    assert.ok(chave in dono, `fixture: ${em} não existe`);
    if (Array.isArray(dono)) dono.splice(Number(chave), 1);
    else delete dono[chave];
  }
}

/** Linhas de erro do `exigeEspelho`, sem o cabeçalho `landing <app>:`; vazio se passa. */
function erros(conteudo, imagens) {
  try {
    exigeEspelho('teste', conteudo, imagens);
    return [];
  } catch (e) {
    const [cabecalho, ...linhas] = e.message.split('\n');
    assert.equal(cabecalho, 'landing teste:', e.stack);
    return linhas.map((l) => l.trim());
  }
}

test('fixture: o conteúdo válido passa', () => {
  assert.deepEqual(erros(valido.conteudo, valido.imagens), []);
});

for (const caso of casos) {
  test(`fixture: ${caso.nome}`, () => {
    const base = structuredClone(valido.conteudo);
    const conteudo = Object.fromEntries((caso.ordem ?? Object.keys(base)).map((l) => [l, base[l]]));
    for (const m of caso.mudancas) muda(conteudo, m);
    assert.deepEqual(erros(conteudo, caso.imagens ?? valido.imagens), caso.erros);
  });
}

// Landing = componente de src/components/ que usa o template; o `app="…"` e as chaves de
// `funcionalidades: { … }` vêm do texto dele. Formato que o teste não lê falha aqui.
const landings = fs
  .readdirSync(path.join(raiz, 'src', 'components'))
  .filter((f) => f.endsWith('.astro'))
  .map((f) => [f, ler('src', 'components', f)])
  .filter(([, texto]) => /import Landing from/.test(texto))
  .map(([arquivo, texto]) => {
    const app = texto.match(/\bapp="(\w+)"/)?.[1];
    const chaves = texto.match(/funcionalidades:\s*\{([^{}]*)\}/)?.[1];
    assert.ok(app && chaves !== undefined, `${arquivo}: não achei \`app="…"\` e \`funcionalidades: { … }\``);
    const imagens = chaves.split(',').map((c) => c.split(':')[0].trim()).filter(Boolean);
    return { app, imagens };
  });

test('as landings lidas são as dos apps', () => {
  assert.deepEqual(landings.map((l) => l.app).sort(), [...ORDEM_APPS].sort());
});

for (const { app, imagens } of landings) {
  test(`landing ${app}: é espelho`, async () => {
    const modulo = await importa(`src/i18n/${app}.ts`);
    assert.ok(modulo[app], `src/i18n/${app}.ts não exporta \`${app}\``);
    exigeEspelho(app, modulo[app], imagens);
  });
}
