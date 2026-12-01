// Teste do link do convite de bolão do LottoExpert (WP-39, D40): o publicado em dist/ abre com os
// tokens que cada versão do app emitiu. `npm run test:convite` (= node --test tools/test_convite.mjs),
// sem rede: o `pako` do cdnjs vira o arquivo do lockfile, conferido por sha256.
//
// Os tokens estão em tools/fixtures/convite/vetores.json, gerados pelo codec do app (regenerar.md);
// aqui só se montam os casos adulterados. A página roda em `node:vm` com um DOM mínimo que nasce do
// HTML publicado: o que ele não cobre falha alto, nunca passa calado.
//
// CONVITE_DIST=<dir>  testa outra pasta no lugar de dist/ (mutações).
// `node tools/test_convite.mjs --producao [--base https://ghfsoftware.com]`: à mão, com rede, compara
// o que está no ar com dist/ (só GET). Não roda no CI.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import vm from 'node:vm';
import zlib from 'node:zlib';

const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const dist = path.resolve(process.env.CONVITE_DIST || path.join(raiz, 'dist'));
if (!fs.existsSync(dist)) throw new Error(`${dist} não existe: rode \`npm run build\` antes`);

const SITE = 'https://ghfsoftware.com';
const PACOTE = 'br.com.ghfsoftware.lottoexpert';
const ESQUEMA = 'lottoexpert://sweepstake?d=';
const PAKO_URL = 'https://cdnjs.cloudflare.com/ajax/libs/pako/2.1.0/pako.min.js';
const PAKO_SHA256 = 'ede2693a4a6a5126b9d35669062b358ecab6ae7b9b86a1cf302feb45a8514907';
const FINGERPRINTS = [
  '7B:27:65:27:75:E4:BA:CA:75:14:42:7B:25:BC:D8:2F:DC:44:A8:5D:CD:A7:C8:9F:A1:51:54:D2:D3:1E:24:61',
  '9A:2A:91:68:0D:26:71:03:6D:62:8C:79:38:AC:B1:2C:78:78:F5:69:CD:5C:B4:4B:7E:2D:36:D0:04:E4:3D:3A',
];

/** Páginas do convite. O WP-40 acrescenta a `convite.html` aqui. */
const PAGINAS = ['lotto-expert/sweepstake-invite/lottoexpert-invite.html'];

const LOTERIAS = {
  1: { name: 'Lotofácil', theme: 'theme-facil', icon: 'Lotofacil.png' },
  2: { name: 'Mega-Sena', theme: 'theme-mega', icon: 'MegaSena.png' },
  3: { name: 'Super Sete', theme: 'theme-super', icon: 'SuperSete.png' },
  4: { name: 'Quina', theme: 'theme-quina', icon: 'Quina.png' },
  5: { name: 'Lotomania', theme: 'theme-mania', icon: 'Lotomania.png' },
  6: { name: 'Timemania', theme: 'theme-timemania', icon: 'Timemania.png' },
  7: { name: 'Dupla Sena', theme: 'theme-dupla', icon: 'DuplaSena.png' },
  8: { name: 'Dia de Sorte', theme: 'theme-sorte', icon: 'DiaDeSorte.png' },
  9: { name: '+Milionária', theme: 'theme-milionaria', icon: 'MaisMilionaria.png' },
};
const ICONES = Object.values(LOTERIAS).map((l) => `assets/lottoexpert/${l.icon}`);
const ICONE_APP = 'assets/lottoexpert.png';

const sha256 = (bytes) => createHash('sha256').update(bytes).digest('hex');
const noDist = (...partes) => path.join(dist, ...partes);
const ler = (caminho) => fs.readFileSync(noDist(caminho), 'utf8');
/** `https://ghfsoftware.com/a.png` → `a.png`; URL de outro site é erro. */
function arquivoDe(url, base) {
  const u = new URL(url, base);
  assert.equal(u.origin, SITE, `${url} aponta para fora do site`);
  return decodeURIComponent(u.pathname.slice(1));
}

// ---------------------------------------------------------------- vetores

const fixture = JSON.parse(fs.readFileSync(path.join(raiz, 'tools', 'fixtures', 'convite', 'vetores.json'), 'utf8'));
const vetores = fixture.vetores;
if (!Array.isArray(vetores) || !vetores.length) throw new Error('vetores.json sem nenhum vetor');

// ---------------------------------------------------------------- DOM mínimo

const VAZIAS = new Set(['area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr']);
const semTags = (html) => html.replace(/<[^>]*>/g, '');

/** Objeto que só aceita as propriedades previstas: o resto falha, para o DOM não mentir. */
const estrito = (alvo, nome) =>
  new Proxy(alvo, {
    get(o, p) {
      if (typeof p === 'symbol' || p in o) return o[p];
      throw new Error(`DOM mínimo: ${nome}.${p} não é coberto por tools/test_convite.mjs`);
    },
    set(o, p, v) {
      if (!(p in o)) throw new Error(`DOM mínimo: ${nome}.${String(p)} = … não é coberto por tools/test_convite.mjs`);
      o[p] = v;
      return true;
    },
  });

class Elemento {
  constructor(tag, atributos, pai) {
    this.tag = tag;
    this.atributos = atributos;
    this.pai = pai;
    this.texto = '';
    this.filhos = [];
    /** O que a página escreveu por innerHTML: dado do link nunca pode passar por aqui. */
    this.innerHTMLs = [];
    this.estilo = {
      display: (atributos.style ?? '').match(/(?:^|;)\s*display\s*:\s*([\w-]+)/)?.[1] ?? '',
    };
    const el = this;
    const texto = (v) => (v === null || v === undefined ? '' : String(v));
    this.api = estrito(
      {
        id: atributos.id ?? '',
        style: estrito(this.estilo, `#${atributos.id}.style`),
        get className() { return el.atributos.class ?? ''; },
        set className(v) { el.atributos.class = String(v); },
        get href() { return el.atributos.href; },
        set href(v) { el.atributos.href = String(v); },
        get src() { return el.atributos.src; },
        set src(v) { el.atributos.src = String(v); },
        get textContent() { return el.textContent; },
        set textContent(v) { el.filhos = []; el.texto = texto(v); },
        set innerHTML(v) { el.innerHTMLs.push(texto(v)); el.filhos = []; el.texto = semTags(texto(v)); },
      },
      `<${tag} id="${atributos.id ?? ''}">`,
    );
  }

  get classes() { return (this.atributos.class ?? '').split(/\s+/).filter(Boolean); }
  get textContent() { return this.texto + this.filhos.map((f) => f.textContent).join(''); }
}

/** Lê o HTML publicado: elementos, scripts em ordem e as regras `… { display: none }` do <style>. */
function analisa(html) {
  const elementos = [];
  const scripts = [];
  let css = '';
  let atual = null;
  const limpo = html.replace(/<!--[\s\S]*?-->/g, '');
  const re = /<(script|style)\b((?:"[^"]*"|'[^']*'|[^>"'])*)>([\s\S]*?)<\/\1>|<(\/?)([a-zA-Z][\w-]*)((?:"[^"]*"|'[^']*'|[^>"'])*)>|([^<]+)/g;
  const atributosDe = (s) =>
    Object.fromEntries(
      [...s.matchAll(/([^\s=/"'>]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+)))?/g)].map((m) => [
        m[1].toLowerCase(),
        m[2] ?? m[3] ?? m[4] ?? '',
      ]),
    );
  for (const m of limpo.matchAll(re)) {
    if (m[1] === 'style') css += m[3];
    else if (m[1] === 'script') scripts.push({ atributos: atributosDe(m[2]), codigo: m[3] });
    else if (m[7] !== undefined) {
      if (atual && m[7].trim()) atual.texto += m[7].trim();
    } else if (m[4]) {
      const tag = m[5].toLowerCase();
      let no = atual;
      while (no && no.tag !== tag) no = no.pai;
      if (no) atual = no.pai;
    } else {
      const el = new Elemento(m[5].toLowerCase(), atributosDe(m[6]), atual);
      atual?.filhos.push(el);
      elementos.push(el);
      if (!VAZIAS.has(el.tag) && !m[6].endsWith('/')) atual = el;
    }
  }
  const escondidosPorCss = [...css.matchAll(/([#.][\w-]+)\s*\{[^}]*\bdisplay\s*:\s*none\b[^}]*\}/g)].map((m) => m[1]);
  const casa = (el, seletor) =>
    seletor[0] === '#' ? el.atributos.id === seletor.slice(1) : el.classes.includes(seletor.slice(1));
  const acha = (seletor) => {
    assert.match(seletor, /^[#.][\w-]+$/, `DOM mínimo: seletor ${seletor} não é coberto`);
    return elementos.find((el) => casa(el, seletor)) ?? null;
  };
  const visivel = (el) => {
    for (let no = el; no; no = no.pai) {
      const display = no.estilo.display || (escondidosPorCss.some((s) => casa(no, s)) ? 'none' : '');
      if (display === 'none') return false;
    }
    return true;
  };
  return { elementos, scripts, acha, visivel };
}

// ---------------------------------------------------------------- navegador

function pako() {
  const bytes = fs.readFileSync(path.join(raiz, 'node_modules', 'pako', 'dist', 'pako.min.js'));
  assert.equal(sha256(bytes), PAKO_SHA256, 'o pako 2.1.0 do node_modules não é o do cdnjs (sha256)');
  return bytes.toString('utf8');
}

/** Código de um <script src>: o cdnjs fixo vira o arquivo do lockfile; local vira o de dist/. */
function codigoExterno(src, pagina) {
  if (src === PAKO_URL) return pako();
  const url = new URL(src, `${SITE}/${pagina}`);
  if (url.origin !== SITE) throw new Error(`${pagina}: <script src="${src}"> externo não previsto`);
  const caminho = arquivoDe(url);
  assert.ok(fs.existsSync(noDist(caminho)), `${pagina}: <script src="${src}"> não existe em dist/`);
  return ler(caminho);
}

/** Abre a página com `busca` (`?d=…#…`) e para antes de disparar os prazos do setTimeout. */
function abre(pagina, busca, { semExternos = false } = {}) {
  const url = new URL(`${SITE}/${pagina}${busca}`);
  const dom = analisa(ler(pagina));
  const navegacoes = [];
  const prazos = [];
  const navega = (para) => navegacoes.push(String(para));
  const location = estrito(
    {
      search: url.search,
      hash: url.hash,
      pathname: url.pathname,
      origin: url.origin,
      get href() { return url.href; },
      set href(v) { navega(v); },
      assign: navega,
      replace: navega,
      toString: () => url.href,
    },
    'location',
  );
  const janela = {
    document: estrito(
      {
        getElementById: (id) => dom.elementos.find((el) => el.atributos.id === String(id))?.api ?? null,
        querySelector: (s) => dom.acha(s)?.api ?? null,
        body: dom.elementos.find((el) => el.tag === 'body').api,
      },
      'document',
    ),
    console: { log() {}, warn() {}, error() {} },
    setTimeout: (fn, ms) => prazos.push({ fn, ms }),
    atob,
    URLSearchParams,
    TextDecoder,
    onload: null,
  };
  Object.defineProperty(janela, 'location', { get: () => location, set: navega, enumerable: true });
  janela.window = janela;
  const contexto = vm.createContext(janela);
  for (const { atributos, codigo } of dom.scripts) {
    const tipo = atributos.type ?? '';
    if (tipo === 'application/ld+json') continue;
    assert.ok(['', 'text/javascript'].includes(tipo), `${pagina}: <script type="${tipo}"> não é coberto`);
    if (atributos.src === undefined) vm.runInContext(codigo, contexto, { filename: pagina });
    else if (!semExternos) vm.runInContext(codigoExterno(atributos.src, pagina), contexto, { filename: atributos.src });
  }
  assert.equal(typeof janela.onload, 'function', `${pagina}: a página não registrou window.onload`);
  janela.onload();
  return { ...dom, contexto, navegacoes, prazos };
}

/** Elemento por id, com a mensagem de quem falta. */
function el(p, id) {
  const e = p.acha(`#${id}`);
  assert.ok(e, `o HTML publicado não tem o id "${id}"`);
  return e;
}
const texto = (p, id) => el(p, id).textContent.replace(/ /g, ' ');

/** Botão e redirecionamento: mesmo token, uma atribuição só, a 1.500 ms. */
function exigeAbertura(p, token) {
  assert.ok(p.visivel(el(p, 'open-app-btn')), 'o botão "Abrir no LottoExpert" está escondido');
  assert.equal(el(p, 'open-app-btn').atributos.href, ESQUEMA + token, 'href do botão');
  assert.deepEqual(p.navegacoes, [], 'redirecionou antes do prazo');
  assert.deepEqual(p.prazos.map((x) => x.ms), [1500], 'o redirecionamento é um prazo só, de 1.500 ms');
  p.prazos[0].fn();
  assert.deepEqual(p.navegacoes, [ESQUEMA + token], 'window.location do redirecionamento');
  assert.equal(p.prazos.length, 1, 'o redirecionamento se repete');
}

function exigeResumo(p, pagina, { l, nome, concurso, cotas, jogos, valor }) {
  const { name, theme, icon } = LOTERIAS[l] ?? { name: 'Loteria', theme: '', icon: 'MegaSena.png' };
  assert.ok(!p.visivel(el(p, 'error-message')), `a página mostrou erro: "${texto(p, 'error-message')}"`);
  assert.ok(p.visivel(el(p, 'main-card')), 'o card está escondido');
  assert.ok(!p.visivel(el(p, 'loading')), '"Carregando convite…" continua na tela');
  for (const e of p.elementos) {
    assert.deepEqual(e.innerHTMLs, [], `dado do link saiu por innerHTML em #${e.atributos.id}`);
  }
  assert.deepEqual(
    {
      titulo: texto(p, 'lottery-display-name'),
      selo: texto(p, 'lottery-tag'),
      tema: p.elementos.find((e) => e.tag === 'body').classes.join(' '),
      nome: texto(p, 'sweepstake-name'),
      concurso: texto(p, 'contest-number'),
      cotas: texto(p, 'total-shares'),
      jogos: texto(p, 'total-tickets'),
      valor: texto(p, 'total-cost'),
      icone: arquivoDe(el(p, 'lottery-icon').atributos.src, `${SITE}/${pagina}`),
    },
    { titulo: name, selo: name, tema: theme, nome, concurso, cotas, jogos, valor, icone: `assets/lottoexpert/${icon}` },
    'resumo do bolão',
  );
  for (const id of ['lottery-tag', 'sweepstake-name', 'contest-number', 'total-shares', 'total-tickets', 'total-cost']) {
    assert.ok(p.visivel(el(p, id)), `#${id} está escondido`);
  }
}

// ---------------------------------------------------------------- casos adulterados

const gzip64 = (bytes) => zlib.gzipSync(bytes).toString('base64url');
const corpoV2 = (token) => zlib.gunzipSync(Buffer.from(token.slice(2), 'base64url'));
const vetor = (caso, formato, origem = 'jvm') => {
  const v = vetores.findLast((x) => x.caso === caso && x.formato === formato && x.origem === origem);
  assert.ok(v, `vetores.json não tem o caso ${caso} em ${formato}`);
  return v;
};
/** Token v2 com um byte do corpo trocado (0 = versão, 1 = loteria). */
function v2Com(token, posicao, valor) {
  const corpo = corpoV2(token);
  corpo[posicao] = valor;
  return `2.${gzip64(corpo)}`;
}

function testes() {
  // -------------------------------------------------------------- cobertura dos vetores

  const BLOBS = {
    d0ec1ab1bfc8dc8aa6b9d7300bf9c9cd5f0b2cb2: 0,
    b98bac4c68d17f8c544c1874c11d5b82169d6786: 1,
    '702fca121a816c1f8e1e9988803f2bf0c01b0c60': 115,
    '51af67895920d24b654bfba1afaa6f8ee034a6b9': 150,
    bae4bf7f05168355c3493d4049b4aa544efdc098: 150,
  }; // 0 = sem tag; 1 = só v1; senão, o máximo de jogos do blob em v2
  const BORDAS = [
    'nome-acento-emoji', 'nome-html', 'milionaria-trevos', 'timemania-times', 'dia-de-sorte-marco',
    'lotomania-dezena-100', 'centavos-e-varint-de-2-bytes',
  ];
  const NOVE = Object.keys(LOTERIAS).map((l) => `loteria-${l}`);

  test('vetores: cada um tem blob, ref, formato, origem, token e esperado coerentes', () => {
    assert.equal(new Set(vetores.map((v) => v.id)).size, vetores.length, 'id repetido');
    for (const v of vetores) {
      assert.ok(['jvm', 'artesanal', 'aparelho'].includes(v.origem), `${v.id}: origem ${v.origem}`);
      assert.ok(fixture.blobs[v.blob]?.refs.includes(v.ref), `${v.id}: ref ${v.ref} não é do blob ${v.blob}`);
      assert.ok(v.origem === 'artesanal' || v.blob in BLOBS, `${v.id}: blob ${v.blob} fora da tabela`);
      assert.match(v.token, /^(2\.)?[A-Za-z0-9_-]+$/, `${v.id}: alfabeto do token`);
      assert.equal(v.formato, v.token.startsWith('2.') ? 'v2' : 'v1', `${v.id}: formato`);
      assert.deepEqual(Object.keys(v.esperado), ['l', 'nome', 'concurso', 'cotas', 'jogos', 'valor'], v.id);
    }
  });

  test('vetores: 4 blobs × 9 loterias em v1, 3 × 9 em v2, e as bordas', () => {
    const tem = new Set(vetores.filter((v) => v.origem === 'jvm').map((v) => `${v.blob} ${v.formato} ${v.caso}`));
    const exige = (blob, formato, casos) => {
      for (const c of casos) assert.ok(tem.has(`${blob} ${formato} ${c}`), `falta o vetor ${blob} ${formato} ${c}`);
    };
    for (const [blob, max] of Object.entries(BLOBS)) {
      if (!max) exige(blob, 'v1', ['lista-de-texto']);
      else exige(blob, 'v1', [...NOVE, ...BORDAS]);
      if (max < 2) continue;
      exige(blob, 'v2', [...NOVE, ...BORDAS, `maximo-lotomania-${max}`, 'fronteira-lotofacil-105', 'fronteira-timemania-101']);
      exige(blob, 'v1', ['fronteira-lotofacil-90', 'fronteira-timemania-100', `maior-v1-lotomania-${max}`]);
      for (const v of vetores.filter((x) => x.blob === blob && /^ma(ximo|ior-v1)-/.test(x.caso))) {
        assert.equal(v.esperado.jogos, String(max), v.id);
      }
    }
    assert.equal(vetores.filter((v) => v.origem === 'artesanal').length, 1, 'o token do teste do app');
    for (const v of vetores.filter((x) => x.origem === 'jvm' && NOVE.includes(x.caso))) {
      assert.equal(v.caso, `loteria-${v.esperado.l}`, v.id);
    }
    assert.equal(vetor('nome-acento-emoji', 'v2').esperado.nome, 'Bolão São João 🍀');
    assert.equal(vetor('nome-html', 'v1').esperado.nome, '<b>&"');
  });

  test('vetores: as bordas do formato estão mesmo nos tokens', () => {
    for (const formato of ['v1', 'v2']) {
      for (const c of ['-', '_']) {
        assert.ok(vetores.some((v) => v.formato === formato && v.token.includes(c)), `nenhum token ${formato} com "${c}"`);
      }
    }
    const flags = (caso) => corpoV2(vetor(caso, 'v2').token)[2];
    assert.equal(flags('milionaria-trevos') & 1, 1, 'trevos no v2');
    assert.equal(flags('timemania-times') & 2, 2, 'dicionário no v2');
    const { esperado } = vetor('centavos-e-varint-de-2-bytes', 'v2');
    assert.ok(Number(esperado.concurso) > 127 && Number(esperado.cotas) > 127, 'varint de 2 bytes');
    assert.equal(esperado.valor, 'R$ 1.234,56');
  });

  test('vetores: `aparelho` é pendente (nenhum vetor) ou presente (v1 e v2)', () => {
    const formatos = vetores.filter((v) => v.origem === 'aparelho').map((v) => v.formato);
    assert.ok(['pendente', 'presente'].includes(fixture.aparelho), `aparelho: ${fixture.aparelho}`);
    if (fixture.aparelho === 'pendente') assert.deepEqual(formatos, [], 'vetor de aparelho com "pendente"');
    else assert.deepEqual([...new Set(formatos)].sort(), ['v1', 'v2'], '"presente" exige ao menos um v1 e um v2');
  });

  // -------------------------------------------------------------- a página

  for (const pagina of PAGINAS) {
    const nomePagina = path.basename(pagina);

    for (const v of vetores) {
      test(`${nomePagina}: ${v.id}`, () => {
        for (const busca of [`?d=${v.token}`, `?d=${v.token}&utm_source=x#f`, `?utm_source=x&d=${v.token}#f`]) {
          const p = abre(pagina, busca);
          exigeResumo(p, pagina, v.esperado);
          exigeAbertura(p, v.token);
        }
      });
    }

    for (const busca of ['', '?d=', '?utm_source=x']) {
      test(`${nomePagina}: link "${busca}" mostra o erro, sem card e sem redirecionamento`, () => {
        const p = abre(pagina, busca);
        assert.ok(p.visivel(el(p, 'error-message')), 'sem mensagem de erro');
        assert.match(texto(p, 'error-message'), /Não foi possível carregar/);
        assert.ok(!p.visivel(el(p, 'loading')), '"Carregando convite…" continua na tela');
        assert.ok(!p.visivel(el(p, 'main-card')), 'o card apareceu sem token');
        assert.deepEqual([p.prazos, p.navegacoes], [[], []], 'redirecionou sem token');
      });
    }

    const v1 = vetor('nome-acento-emoji', 'v1').token;
    const v2 = vetor('nome-acento-emoji', 'v2').token;
    const degradados = {
      'lixo abc': 'abc',
      'lixo 2.abc': '2.abc',
      'v1 cortado em 8': v1.slice(0, 8),
      'v1 cortado em 40': v1.slice(0, 40),
      'v2 cortado em 8': v2.slice(0, 8),
      'v2 cortado em 40': v2.slice(0, 40),
      'v2 de outra versão binária': v2Com(v2, 0, 3),
      'JSON null': gzip64('null'),
      'v1 sem pako': v1,
      'v2 sem pako': v2,
    };
    for (const [nome, token] of Object.entries(degradados)) {
      test(`${nomePagina}: ${nome} perde o resumo e mantém o convite`, () => {
        const p = abre(pagina, `?d=${token}`, { semExternos: nome.endsWith('sem pako') });
        assert.ok(p.visivel(el(p, 'error-message')), 'sem mensagem de erro');
        assert.match(texto(p, 'error-message'), /^Não conseguimos exibir o resumo deste convite/);
        assert.ok(!p.visivel(el(p, 'loading')), '"Carregando convite…" continua na tela');
        assert.ok(p.visivel(el(p, 'main-card')), 'o card está escondido');
        assert.equal(texto(p, 'sweepstake-name'), 'Convite de Bolão');
        assert.ok(!p.visivel(el(p, 'lottery-tag')), 'o selo da loteria apareceu');
        assert.ok(!p.visivel(el(p, 'total-cost')), 'a grade de detalhes apareceu');
        for (const e of p.elementos) {
          assert.ok(!e.innerHTMLs.some((h) => h.includes(token)), `o token saiu por innerHTML em #${e.atributos.id}`);
        }
        exigeAbertura(p, token);
      });
    }

    const base = { n: 'Teste do convite', c: 3100, cost: 6, s: 20, t: [{ n: '[1]' }, { n: '[2]' }] };
    const desconhecidos = {
      v1: [gzip64(JSON.stringify({ ...base, l: 99 })), { nome: 'Teste do convite', concurso: '3100', cotas: '20', jogos: '2', valor: 'R$ 6,00' }],
      v2: [v2Com(vetor('loteria-1', 'v2').token, 1, 99), vetor('loteria-1', 'v2').esperado],
    };
    for (const [formato, [token, esperado]] of Object.entries(desconhecidos)) {
      test(`${nomePagina}: loteria desconhecida em ${formato} mostra "Loteria" e o ícone inicial`, () => {
        const p = abre(pagina, `?d=${token}`);
        exigeResumo(p, pagina, { ...esperado, l: 99 });
        exigeAbertura(p, token);
      });
    }

    // O alfabeto do app é igual com e sem encodeURIComponent; o padding que um intermediário reintroduz
    // (e o app aceita, SweepstakeCoder.unbase64) não é. O token segue como veio, sem recodificar.
    for (const formato of ['v1', 'v2']) {
      test(`${nomePagina}: padding reintroduzido em ${formato} segue no token, sem recodificar`, () => {
        const corpo = (v) => v.token.replace(/^2\./, '');
        const v = vetores.find((x) => x.origem === 'jvm' && x.formato === formato && corpo(x).length % 4);
        assert.ok(v, `nenhum token ${formato} que precise de padding`);
        const token = v.token + '='.repeat(4 - (corpo(v).length % 4));
        const p = abre(pagina, `?d=${token}`);
        exigeResumo(p, pagina, v.esperado);
        exigeAbertura(p, token);
      });
    }

    // ------------------------------------------------------------ o artefato

    test(`${nomePagina}: o caminho existe como arquivo e sem redirecionamento`, () => {
      const pasta = noDist(path.dirname(pagina));
      assert.ok(fs.readdirSync(pasta).includes(nomePagina), `${pagina} não existe em dist/`);
      assert.ok(fs.statSync(noDist(pagina)).isFile(), `${pagina} não é arquivo`);
      assert.ok(!fs.existsSync(noDist(pagina.replace(/\.html$/, ''))), `${pagina} virou pasta`);
      assert.doesNotMatch(ler(pagina), /<meta[^>]*http-equiv\s*=\s*["']?refresh/i, 'meta refresh no convite');
    });

    test(`${nomePagina}: LOTTERY_MAP tem as 9 loterias, cada uma com o seu nome, tema e ícone`, () => {
      const { contexto } = abre(pagina, '');
      assert.deepEqual(JSON.parse(vm.runInContext('JSON.stringify(LOTTERY_MAP)', contexto)), LOTERIAS);
    });

    test(`${nomePagina}: favicon, ícone substituto, og:image e link da Play`, () => {
      const url = `${SITE}/${pagina}`;
      const { elementos } = analisa(ler(pagina));
      const favicon = elementos.find((e) => e.tag === 'link' && e.atributos.rel === 'icon');
      exigePng(arquivoDe(favicon.atributos.href, url));
      const icone = elementos.find((e) => e.atributos.id === 'lottery-icon');
      const substituto = icone.atributos.onerror?.match(/this\.src='([^']+)'/)?.[1];
      assert.equal(substituto && arquivoDe(substituto, url), ICONE_APP, 'onerror do ícone');
      const og = elementos.find((e) => e.atributos.property === 'og:image').atributos.content;
      assert.ok(og.startsWith(`${SITE}/`), `og:image ${og}`);
      assert.ok(fs.statSync(noDist(arquivoDe(og))).size > 0, `og:image ${og} vazia`);
      const play = elementos.filter((e) => e.atributos.href?.startsWith('https://play.google.com/'));
      assert.ok(play.length > 0, 'sem link da Play');
      for (const a of play) assert.equal(new URL(a.atributos.href).searchParams.get('id'), PACOTE, 'package do link da Play');
    });
  }

  function exigePng(caminho) {
    const pasta = noDist(path.dirname(caminho));
    assert.ok(fs.readdirSync(pasta).includes(path.basename(caminho)), `${caminho} não existe em dist/`);
    const bytes = fs.readFileSync(noDist(caminho));
    assert.ok(bytes.length > 0, `${caminho} está vazio`);
    assert.equal(bytes.subarray(0, 8).toString('hex'), '89504e470d0a1a0a', `${caminho} não é PNG`);
  }

  for (const caminho of [...ICONES, ICONE_APP]) test(`${caminho} é PNG em dist/`, () => exigePng(caminho));

  test('assetlinks.json: uma entrada, as duas relações, o package e os dois fingerprints', () => {
    assert.deepEqual(JSON.parse(ler('.well-known/assetlinks.json')), [
      {
        relation: ['delegate_permission/common.handle_all_urls', 'delegate_permission/common.get_login_creds'],
        target: { namespace: 'android_app', package_name: PACOTE, sha256_cert_fingerprints: FINGERPRINTS },
      },
    ]);
  });
}

// ---------------------------------------------------------------- --producao

async function producao(base) {
  let falhas = 0;
  const confere = async (nome, url, prova) => {
    try {
      const r = await fetch(url, { redirect: 'manual', signal: AbortSignal.timeout(30_000) });
      assert.equal(r.status, 200, `status ${r.status}`);
      prova(Buffer.from(await r.arrayBuffer()), r);
      console.log(`ok    ${nome}`);
    } catch (e) {
      falhas += 1;
      console.log(`FALHA ${nome}: ${e.message.split('\n')[0]}${e.cause ? ` (${e.cause.message})` : ''}`);
    }
  };
  const igualAoDist = (caminho) => (bytes, r) => {
    assert.ok(bytes.equals(fs.readFileSync(noDist(caminho))), 'bytes diferentes dos de dist/');
    if (caminho.endsWith('assetlinks.json')) {
      assert.match(r.headers.get('content-type') ?? '', /application\/json/, `content-type ${r.headers.get('content-type')}`);
    }
  };
  const contrato = fs
    .readFileSync(path.join(raiz, 'tools', 'contrato.sha256'), 'utf8')
    .split('\n')
    .filter(Boolean)
    .map((linha) => linha.replace(/^[0-9a-f]{64} [ *]/, ''))
    .filter((c) => c !== 'CNAME'); // o Pages pode não servi-lo
  assert.ok(contrato.length, 'tools/contrato.sha256 sem linhas');
  for (const c of new Set([...contrato, ...ICONES, ICONE_APP])) await confere(c, `${base}/${c}`, igualAoDist(c));
  for (const pagina of PAGINAS) {
    const { id, token } = vetor('loteria-5', 'v2');
    await confere(`${pagina}?d=<${id}>`, `${base}/${pagina}?d=${token}`, igualAoDist(pagina));
  }
  await confere('pako do cdnjs', PAKO_URL, (bytes) => assert.equal(sha256(bytes), PAKO_SHA256, 'sha256 diferente'));
  console.log(falhas ? `${falhas} falha(s)` : 'tudo igual a dist/');
  process.exitCode = falhas ? 1 : 0;
}

if (process.argv.includes('--producao')) {
  const i = process.argv.indexOf('--base');
  if (i > 0 && !/^https?:\/\//.test(process.argv[i + 1] ?? '')) throw new Error('--base pede uma URL http(s)');
  await producao((i > 0 ? process.argv[i + 1] : SITE).replace(/\/+$/, ''));
} else testes();
