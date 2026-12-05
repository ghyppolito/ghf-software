// Teste do link do convite de bolão do LottoExpert (WP-39, D40): o publicado em dist/ abre com os
// tokens que cada versão do app emitiu. `npm run test:convite` (= node --test tools/test_convite.mjs),
// sem rede: o `pako` do cdnjs vira o arquivo do lockfile, conferido por sha256.
//
// Os tokens estão em tools/fixtures/convite/vetores.json, gerados pelo codec do app (regenerar.md);
// aqui só se montam os casos adulterados. A página roda em `node:vm` com um DOM mínimo que nasce do
// HTML publicado. HTML, CSS, API do documento e globais que ele conhece e não cobre reprovam, mesmo
// dentro de um try/catch da página. Limites conhecidos, que só o Chrome e o aparelho provam: global
// fora de GLOBAIS_NAO_COBERTOS (um `typeof` dá undefined, e um try/catch da página engole o
// ReferenceError); elemento coberto por outro, fora da tela, de tamanho zero ou escondido por animação,
// clip ou transform; CSS que mostra (não esconde) por seletor composto, pseudo-classe ou @media.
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
/** Conteúdo inerte, outro documento ou base de URL: o DOM mínimo não os representa. */
const NAO_COBERTAS = new Set([
  'base', 'details', 'dialog', 'embed', 'frameset', 'iframe', 'noembed', 'noframes', 'object', 'plaintext',
  'script', 'select', 'style', 'template', 'textarea', 'title', 'xmp',
]);
const FONTES_GOOGLE = /^https:\/\/fonts\.googleapis\.com\/css2\?/;
const semTags = (html) => html.replace(/<[^>]*>/g, '');
const NAO_COBERTO = 'não é coberto por tools/test_convite.mjs';

function naoCobre(faltas, oque) {
  faltas.push(`DOM mínimo: ${oque} ${NAO_COBERTO}`);
  throw new Error(faltas.at(-1));
}

/**
 * Objeto que só aceita as propriedades previstas. O resto é erro **e** fica em `faltas`, que o teste
 * exige vazia: um try/catch da página não esconde o que o DOM mínimo não cobre.
 */
function estrito(alvo, nome, faltas) {
  const falha = (p) => naoCobre(faltas, `${nome}.${String(p)}`);
  return new Proxy(alvo, {
    get: (o, p) => (typeof p === 'symbol' || p in o ? o[p] : falha(p)),
    set(o, p, v) {
      if (!(p in o)) falha(p);
      o[p] = v;
      return true;
    },
    has: (o, p) => p in o || falha(p),
    deleteProperty: (_, p) => falha(p),
    defineProperty: (_, p) => falha(p),
  });
}

// --- CSS: só o que esconde um elemento ou o tira do toque

/** Propriedade → o valor esconde? (`pointer-events` não esconde, mas mata o clique.) */
const ESCONDE = {
  display: (v) => v === 'none',
  visibility: (v) => v === 'hidden' || v === 'collapse',
  opacity: (v) => Number.parseFloat(v) === 0,
  'content-visibility': (v) => v === 'hidden',
  'pointer-events': (v) => v === 'none',
};

/** Declarações das propriedades de ESCONDE, na ordem; `!important` e valor indireto são erro. */
function declaracoes(texto, onde) {
  const saida = [];
  for (const d of texto.split(';')) {
    const m = d.match(/^\s*([\w-]+)\s*:\s*([\s\S]*?)\s*$/);
    if (!m) continue;
    const [prop, valor] = [m[1].toLowerCase(), m[2].toLowerCase()];
    assert.notEqual(prop, 'all', `CSS: "all" em ${onde} ${NAO_COBERTO}`);
    if (!(prop in ESCONDE)) continue;
    assert.doesNotMatch(valor, /!\s*important/, `CSS: ${prop} com !important em ${onde} ${NAO_COBERTO}`);
    assert.doesNotMatch(valor, /^(inherit|initial|unset|revert|revert-layer)$|var\(|env\(/, `CSS: ${prop}: ${valor} em ${onde} ${NAO_COBERTO}`);
    saida.push([prop, valor]);
  }
  return saida;
}

const especificidade = (s) => ({ '#': 100, '.': 10, '*': 0 })[s[0]] ?? 1;

/** Regras `{ seletor, prop, valor }` de seletor simples (tag, `*`, `.classe`, `#id`). */
function regrasCss(css) {
  const regras = [];
  const le = (texto, condicao) => {
    let pos = 0;
    while (pos < texto.length) {
      const resto = texto.slice(pos);
      const inicio = resto.match(/^\s*([^{};]*)([{;}]|$)/);
      const cabeca = inicio[1].trim();
      pos += inicio[0].length;
      if (inicio[2] !== '{') {
        assert.notEqual(inicio[2], '}', 'CSS: "}" sobrando');
        assert.ok(cabeca === '' || /^@(charset|layer)\b/i.test(cabeca), `CSS: "${cabeca}" ${NAO_COBERTO}`);
        continue;
      }
      let nivel = 1;
      const de = pos;
      for (; pos < texto.length && nivel; pos += 1) nivel += { '{': 1, '}': -1 }[texto[pos]] ?? 0;
      assert.equal(nivel, 0, `CSS: bloco de "${cabeca}" não fechado`);
      const corpo = texto.slice(de, pos - 1);
      if (/^@(-\w+-)?(keyframes|font-face|page|property|counter-style)\b/i.test(cabeca)) continue;
      if (cabeca[0] === '@') {
        assert.match(cabeca, /^@(media|supports|layer|container)\b/i, `CSS: "${cabeca}" ${NAO_COBERTO}`);
        le(corpo, cabeca);
        continue;
      }
      assert.ok(!corpo.includes('{'), `CSS: regra aninhada em "${cabeca}" ${NAO_COBERTO}`);
      for (const [prop, valor] of declaracoes(corpo, `"${cabeca}"`)) {
        for (const seletor of cabeca.split(',').map((s) => s.trim())) {
          const simples = /^([#.]?[a-zA-Z][\w-]*|\*)$/.test(seletor);
          if (simples && !condicao) {
            regras.push({ seletor: /^[a-zA-Z]/.test(seletor) ? seletor.toLowerCase() : seletor, prop, valor });
          } else {
            assert.ok(!ESCONDE[prop](valor), `CSS: ${prop}: ${valor} em ${condicao ? `${condicao} ` : ''}"${seletor}" ${NAO_COBERTO}`);
          }
        }
      }
    }
  };
  const semComentarios = css.replace(/\/\*[\s\S]*?\*\//g, ' ');
  assert.ok(!semComentarios.includes('/*'), 'CSS: comentário não fechado');
  le(semComentarios, '');
  return regras;
}

// --- HTML

class Elemento {
  constructor(tag, atributos, pai, faltas) {
    this.tag = tag;
    this.atributos = atributos;
    this.pai = pai;
    this.texto = '';
    this.filhos = [];
    this.removido = false;
    /** O que a página escreveu por innerHTML: dado do link nunca pode passar por aqui. */
    this.innerHTMLs = [];
    this.estilo = Object.fromEntries(declaracoes(atributos.style ?? '', `style de <${tag}>`));
    const el = this;
    const nome = `<${tag} id="${atributos.id ?? ''}">`;
    const texto = (v) => (v === null || v === undefined ? '' : String(v));
    const troca = (t) => {
      el.filhos.forEach((f) => f.remove());
      el.filhos = [];
      el.texto = t;
    };
    const estilo = {
      get display() { return el.estilo.display ?? ''; },
      set display(v) {
        if (!/^(|none|block|inline|inline-block|flex|inline-flex|grid|contents)$/.test(v)) naoCobre(faltas, `style.display = "${v}"`);
        el.estilo.display = v;
      },
    };
    this.api = estrito(
      {
        id: atributos.id ?? '',
        style: estrito(estilo, `${nome}.style`, faltas),
        get className() { return el.atributos.class ?? ''; },
        set className(v) { el.atributos.class = String(v); },
        get href() { return el.atributos.href; },
        set href(v) { el.atributos.href = String(v); },
        get src() { return el.atributos.src; },
        set src(v) { el.atributos.src = String(v); },
        get textContent() { return el.textContent; },
        set textContent(v) { troca(texto(v)); },
        set innerHTML(v) { el.innerHTMLs.push(texto(v)); troca(semTags(texto(v))); },
      },
      nome,
      faltas,
    );
  }

  get classes() { return (this.atributos.class ?? '').split(/\s+/).filter(Boolean); }
  get textContent() { return this.texto + this.filhos.map((f) => f.textContent).join(''); }
  /** O elemento e os ancestrais, de dentro para fora. */
  get linha() { return [this, ...(this.pai?.linha ?? [])]; }
  remove() {
    this.removido = true;
    this.filhos.forEach((f) => f.remove());
  }
}

/** Lê o HTML publicado: elementos, scripts em ordem e o CSS que esconde. HTML que não lê é erro. */
function analisa(html, pagina, faltas = []) {
  const todos = [];
  const scripts = [];
  let css = '';
  let atual = null;
  let svg = 0;
  const ATRIBUTOS = String.raw`((?:"[^"]*"|'[^']*'|[^>"'])*)`;
  const re = new RegExp(
    [
      String.raw`<!doctype[^>]*>`,
      String.raw`(<!--[\s\S]*?-->)`,
      String.raw`<(script|style|title|noscript)\b${ATRIBUTOS}>([\s\S]*?)<\/\2\s*>`,
      String.raw`<(\/?)([a-z][\w-]*)${ATRIBUTOS}>`,
      String.raw`([^<]+)`,
    ].join('|'),
    'giy',
  );
  const atributosDe = (s, tag) => {
    const saida = {};
    for (const m of s.matchAll(/([^\s=/"'>]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+)))?/g)) {
      const nome = m[1].toLowerCase();
      assert.ok(!(nome in saida), `<${tag}>: atributo ${nome} repetido`);
      saida[nome] = m[2] ?? m[3] ?? m[4] ?? '';
      const permitido = nome === 'onerror' && tag === 'img';
      assert.ok(permitido || !/^on/.test(nome), `<${tag}>: atributo ${nome} ${NAO_COBERTO}`);
      assert.ok(!['hidden', 'inert', 'popover'].includes(nome), `<${tag}>: atributo ${nome} ${NAO_COBERTO}`);
    }
    return saida;
  };
  const folha = (a) => {
    assert.deepEqual(Object.keys(a).filter((n) => !['rel', 'href', 'type'].includes(n)), [], `<link rel="stylesheet">: atributo que ${NAO_COBERTO}`);
    if (FONTES_GOOGLE.test(a.href)) return;
    const url = new URL(a.href, `${SITE}/${pagina}`);
    assert.equal(url.origin, SITE, `stylesheet ${a.href} ${NAO_COBERTO}`);
    assert.ok(fs.existsSync(noDist(arquivoDe(url))), `stylesheet ${a.href} não existe em dist/`);
    css += `\n${ler(arquivoDe(url))}`;
  };

  for (let pos = 0; pos < html.length; pos = re.lastIndex) {
    re.lastIndex = pos;
    const m = re.exec(html);
    assert.ok(m, `HTML que o teste não lê (comentário ou tag não fechada?): ${JSON.stringify(html.slice(pos, pos + 60))}`);
    const [, comentario, bruta, atributosBruta, conteudo, fecha, nomeTag, resto, textoSolto] = m;
    if (comentario) {
      assert.ok(!/^<!--(>|->)|--!>/.test(comentario), `comentário HTML malformado: ${comentario.slice(0, 40)}`);
    } else if (bruta) {
      const tag = bruta.toLowerCase();
      const a = atributosDe(atributosBruta, tag);
      assert.ok(!conteudo.toLowerCase().includes(`</${tag}`), `</${tag}> malformado`);
      if (tag === 'style') {
        assert.deepEqual(Object.keys(a), [], `<style> com atributo ${NAO_COBERTO}`);
        css += `\n${conteudo}`;
      } else if (tag === 'script') {
        assert.ok(!conteudo.includes('<!--'), `<!-- dentro de <script> ${NAO_COBERTO}`);
        scripts.push({ atributos: a, codigo: conteudo, vistos: todos.length });
      }
    } else if (textoSolto !== undefined) {
      if (atual && textoSolto.trim()) atual.texto += textoSolto.trim();
    } else if (fecha) {
      const tag = nomeTag.toLowerCase();
      assert.equal(atual?.tag, tag, `</${tag}> fecha outra tag`);
      if (tag === 'svg') svg -= 1;
      atual = atual.pai;
    } else if (nomeTag) {
      const tag = nomeTag.toLowerCase();
      assert.ok(!NAO_COBERTAS.has(tag), `<${tag}> ${NAO_COBERTO}`);
      const a = atributosDe(resto, tag);
      const el = new Elemento(tag, a, atual, faltas);
      atual?.filhos.push(el);
      todos.push(el);
      if (tag === 'link' && a.rel?.toLowerCase().split(/\s+/).includes('stylesheet')) folha(a);
      if (tag === 'meta') {
        assert.doesNotMatch(a['http-equiv'] ?? '', /content-security-policy/i, 'CSP por <meta> bloqueia o script do convite');
      }
      if (tag === 'svg') svg += 1;
      const fechada = resto.trimEnd().endsWith('/');
      if (svg && fechada) {
        if (tag === 'svg') svg -= 1;
      } else if (!VAZIAS.has(tag)) {
        assert.ok(!fechada, `<${tag}/> não fecha a tag em HTML`);
        atual = el;
      }
    }
  }
  assert.equal(atual, null, `<${atual?.tag}> não fechada`);

  const ids = todos.map((e) => e.atributos.id).filter((id) => id !== undefined);
  for (const id of ids) assert.equal(ids.indexOf(id), ids.lastIndexOf(id), `id "${id}" repetido`);

  const regras = regrasCss(css);
  const casa = (el, s) =>
    s === '*' || (s[0] === '#' ? el.atributos.id === s.slice(1) : s[0] === '.' ? el.classes.includes(s.slice(1)) : el.tag === s);
  const acha = (seletor, ate = todos.length) => {
    if (!/^[#.][\w-]+$/.test(seletor)) naoCobre(faltas, `seletor ${seletor}`);
    return todos.slice(0, ate).find((el) => !el.removido && casa(el, seletor)) ?? null;
  };
  /** Valor em vigor no próprio elemento: style, depois especificidade, depois ordem. */
  const valor = (el, prop) => {
    if (el.estilo[prop]) return el.estilo[prop];
    let melhor = null;
    for (const r of regras) {
      if (r.prop !== prop || !casa(el, r.seletor)) continue;
      if (!melhor || especificidade(r.seletor) >= especificidade(melhor.seletor)) melhor = r;
    }
    return melhor?.valor;
  };
  const esconde = (el, prop) => {
    const v = valor(el, prop);
    return v !== undefined && ESCONDE[prop](v);
  };
  /** Propriedade herdada: vale a do ancestral mais próximo que a declara. */
  const herda = (el, prop) => {
    const dono = el.linha.find((no) => valor(no, prop) !== undefined);
    return dono !== undefined && esconde(dono, prop);
  };
  const visivel = (el) =>
    !el.removido &&
    !herda(el, 'visibility') &&
    !el.linha.some((no) => ['display', 'opacity', 'content-visibility'].some((p) => esconde(no, p)));
  const tocavel = (el) => visivel(el) && !herda(el, 'pointer-events');
  return { todos, scripts, acha, visivel, tocavel, get elementos() { return todos.filter((e) => !e.removido); } };
}

// ---------------------------------------------------------------- navegador

function pako() {
  const bytes = fs.readFileSync(path.join(raiz, 'node_modules', 'pako', 'dist', 'pako.min.js'));
  assert.equal(sha256(bytes), PAKO_SHA256, 'o pako 2.1.0 do node_modules não é o do cdnjs (sha256)');
  return bytes;
}

/** Bytes de um <script src>: o cdnjs fixo vira o arquivo do lockfile; local vira o de dist/. */
function bytesExternos(src, pagina) {
  if (src === PAKO_URL) return pako();
  const url = new URL(src, `${SITE}/${pagina}`);
  if (url.origin !== SITE) throw new Error(`${pagina}: <script src="${src}"> externo não previsto`);
  const caminho = arquivoDe(url);
  assert.ok(fs.existsSync(noDist(caminho)), `${pagina}: <script src="${src}"> não existe em dist/`);
  return fs.readFileSync(noDist(caminho));
}

/** Scripts que o navegador executa, na ordem: os de `defer` por último. Atributo não previsto é erro. */
function scriptsEmOrdem(scripts, pagina) {
  const js = scripts.filter(({ atributos: a }) => a.type !== 'application/ld+json');
  for (const { atributos: a } of js) {
    const nome = a.src === undefined ? '<script>' : `<script src="${a.src}">`;
    for (const n of Object.keys(a)) {
      assert.ok(['src', 'type', 'defer', 'integrity', 'crossorigin'].includes(n), `${pagina}: ${nome} com atributo ${n}, que ${NAO_COBERTO}`);
    }
    assert.ok(['', 'text/javascript'].includes(a.type ?? ''), `${pagina}: <script type="${a.type}"> ${NAO_COBERTO}`);
    if (a.src === undefined) {
      assert.ok(a.integrity === undefined && a.crossorigin === undefined, `${pagina}: integrity/crossorigin em script inline`);
      continue;
    }
    const bytes = bytesExternos(a.src, pagina);
    if (a.crossorigin !== undefined) {
      assert.ok(a.integrity !== undefined && ['', 'anonymous'].includes(a.crossorigin), `${pagina}: ${nome} com crossorigin, que ${NAO_COBERTO}`);
    }
    if (a.integrity === undefined) continue;
    const m = a.integrity.match(/^(sha256|sha384|sha512)-([A-Za-z0-9+/]+={0,2})$/);
    assert.ok(m, `${pagina}: integrity "${a.integrity}" ${NAO_COBERTO}`);
    assert.equal(m[2], createHash(m[1]).update(bytes).digest('base64'), `${pagina}: integrity de ${nome} não é o dos bytes`);
    assert.ok(a.src !== PAKO_URL || a.crossorigin !== undefined, `${pagina}: integrity em outro domínio exige crossorigin`);
  }
  const adiado = ({ atributos: a }) => a.defer !== undefined && a.src !== undefined;
  return [...js.filter((s) => !adiado(s)), ...js.filter(adiado)];
}

/** Globais do navegador que a página hoje não usa: tocar neles (até `typeof`) reprova. */
const GLOBAIS_NAO_COBERTOS = [
  'addEventListener', 'removeEventListener', 'alert', 'confirm', 'prompt', 'open', 'close', 'stop', 'fetch',
  'XMLHttpRequest', 'WebSocket', 'localStorage', 'sessionStorage', 'indexedDB', 'caches', 'matchMedia',
  'getComputedStyle', 'requestAnimationFrame', 'requestIdleCallback', 'setInterval', 'clearTimeout', 'clearInterval',
  'queueMicrotask', 'MutationObserver', 'IntersectionObserver', 'customElements', 'navigation', 'postMessage',
  'screen', 'performance', 'crypto', 'top', 'parent', 'frames', 'opener', 'URL',
];

/** Abre a página com `busca` (`?d=…#…`) e para antes de disparar os prazos do setTimeout. */
function abre(pagina, busca, { semExternos = false } = {}) {
  const url = new URL(`${SITE}/${pagina}${busca}`);
  const faltas = [];
  const dom = analisa(ler(pagina), pagina, faltas);
  const navegacoes = [];
  const prazos = [];
  const navega = (para) => void navegacoes.push(String(para));
  // Um script só enxerga os elementos que vêm antes dele; depois da carga, todos.
  let vistos = 0;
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
    faltas,
  );
  const janela = {
    document: estrito(
      {
        getElementById: (id) => dom.todos.slice(0, vistos).find((e) => !e.removido && e.atributos.id === String(id))?.api ?? null,
        querySelector: (s) => dom.acha(s, vistos)?.api ?? null,
        get body() { return dom.todos.slice(0, vistos).find((e) => e.tag === 'body')?.api ?? null; },
      },
      'document',
      faltas,
    ),
    navigator: estrito({}, 'navigator', faltas),
    history: estrito({}, 'history', faltas),
    console: { log() {}, warn() {}, error() {} },
    setTimeout: (fn, ms) => prazos.push({ fn, ms }),
    atob,
    URLSearchParams,
    TextDecoder,
    onload: null,
  };
  Object.defineProperty(janela, 'location', { get: () => location, set: navega, enumerable: true });
  for (const nome of GLOBAIS_NAO_COBERTOS) {
    const falha = () => naoCobre(faltas, nome);
    Object.defineProperty(janela, nome, { get: falha, set: falha, configurable: true });
  }
  janela.window = janela;
  const contexto = vm.createContext(janela);
  const exigeCoberto = () => {
    assert.deepEqual(faltas, [], 'a página usa o que o DOM mínimo não cobre');
    const manipuladores = Object.keys(janela).filter((k) => /^on[a-z]+$/.test(k) && k !== 'onload');
    assert.deepEqual(manipuladores, [], `window.on… ${NAO_COBERTO}`);
  };
  for (const { atributos, codigo, vistos: ate } of scriptsEmOrdem(dom.scripts, pagina)) {
    const externo = atributos.src !== undefined;
    if (externo && semExternos) continue;
    vistos = externo && atributos.defer !== undefined ? dom.todos.length : ate;
    const fonte = externo ? bytesExternos(atributos.src, pagina).toString('utf8') : codigo;
    vm.runInContext(fonte, contexto, { filename: atributos.src ?? pagina });
  }
  vistos = dom.todos.length;
  assert.equal(typeof janela.onload, 'function', `${pagina}: a página não registrou window.onload`);
  janela.onload();
  exigeCoberto();
  const { todos, acha, visivel, tocavel } = dom;
  return { todos, acha, visivel, tocavel, contexto, navegacoes, prazos, exigeCoberto, get elementos() { return dom.elementos; } };
}

/** Elemento por id, com a mensagem de quem falta. */
function el(p, id) {
  const e = p.acha(`#${id}`);
  assert.ok(e, `o HTML publicado não tem o id "${id}"`);
  return e;
}
const texto = (p, id) => el(p, id).textContent.replace(/\u00a0/g, ' ');

/** Link de verdade: `<a>` com texto, à vista, que recebe o toque e navega no próprio lugar. */
function exigeLink(p, e, nome) {
  assert.equal(e.tag, 'a', `${nome} não é <a>`);
  assert.notEqual(e.textContent.trim(), '', `${nome} está sem texto`);
  assert.ok(p.visivel(e), `${nome} está escondido`);
  assert.ok(p.tocavel(e), `${nome} não recebe o toque (pointer-events)`);
  for (const a of ['download', 'target']) assert.ok(!(a in e.atributos), `${nome} com atributo ${a}`);
}

/** Link da Play: o href inteiro, à vista e tocável. */
function exigePlay(p) {
  const play = p.elementos.filter((e) => /play\.google\.com/.test(e.atributos.href ?? ''));
  assert.equal(play.length, 1, 'o convite tem um link da Play');
  assert.equal(play[0].atributos.href, `https://play.google.com/store/apps/details?id=${PACOTE}`, 'href do link da Play');
  exigeLink(p, play[0], 'o link da Play');
}

/** Botão e redirecionamento: mesmo token, uma atribuição só, a 1.500 ms. */
function exigeAbertura(p, token) {
  assert.ok(p.visivel(el(p, 'open-app-btn')), 'o botão "Abrir no LottoExpert" está escondido');
  assert.equal(el(p, 'open-app-btn').atributos.href, ESQUEMA + token, 'href do botão');
  exigeLink(p, el(p, 'open-app-btn'), 'o botão "Abrir no LottoExpert"');
  exigePlay(p);
  assert.deepEqual(p.navegacoes, [], 'redirecionou antes do prazo');
  assert.deepEqual(p.prazos.map((x) => x.ms), [1500], 'o redirecionamento é um prazo só, de 1.500 ms');
  p.prazos[0].fn();
  p.exigeCoberto();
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

/** O que o token leva: lido aqui só para provar que a borda está mesmo no vetor. */
function conteudo({ token, formato }) {
  if (formato === 'v1') {
    const d = JSON.parse(zlib.gunzipSync(Buffer.from(token, 'base64url')));
    const numeros = (x) => (x === undefined ? [] : JSON.parse(x));
    return {
      l: d.l, nome: d.n, concurso: d.c, cotas: d.s, centavos: Math.round(d.cost * 100),
      jogos: d.t.map((j) => (typeof j === 'string' ? { dezenas: numeros(j), trevos: [] } : { dezenas: numeros(j.n), trevos: numeros(j.t), extra: j.extra })),
    };
  }
  const b = corpoV2(token);
  let pos = 0;
  const varint = () => {
    let r = 0;
    for (let peso = 1; ; peso *= 128) {
      const x = b[pos++];
      r += (x % 128) * peso;
      if (x < 128) return r;
    }
  };
  const str = () => {
    const n = varint();
    pos += n;
    return b.toString('utf8', pos - n, pos);
  };
  const mascara = (n) => {
    const bytes = b.subarray(pos, (pos += n));
    return [...bytes].flatMap((x, i) => [0, 1, 2, 3, 4, 5, 6, 7].filter((k) => x & (1 << k)).map((k) => i * 8 + k + 1));
  };
  const [versao, l, flags, largura] = b.subarray(0, (pos = 4));
  assert.equal(versao, 2);
  const [concurso, centavos, cotas, nome] = [varint(), varint(), varint(), str()];
  const fimDoNome = pos;
  const dicionario = Array.from({ length: varint() }, str);
  const jogos = Array.from({ length: varint() }, () => {
    const jogo = { dezenas: mascara(largura), trevos: flags & 1 ? mascara(1) : [] };
    const extra = flags & 2 ? varint() : 0;
    if (extra) jogo.extra = dicionario[extra - 1];
    return jogo;
  });
  assert.equal(pos, b.length, 'sobrou byte no v2');
  return { l, nome, concurso, cotas, centavos, jogos, dicionario, fimDoNome };
}

/** v2 cujo corpo acaba em `fim` (e, se houver, continua em `cauda`), recomprimido: gzip válido. */
const v2Cortado = (token, fim, cauda = []) => `2.${gzip64(Buffer.concat([corpoV2(token).subarray(0, fim), Buffer.from(cauda)]))}`;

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
    for (const v of vetores.filter((x) => x.caso === 'nome-acento-emoji')) assert.equal(v.esperado.nome, 'Bolão São João 🍀', v.id);
    for (const v of vetores.filter((x) => x.caso === 'nome-html')) assert.equal(v.esperado.nome, '<b>&"', v.id);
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

  test('vetores: cada borda tem a loteria e o conteúdo que o nome diz', () => {
    const dezenas = (c) => c.jogos.reduce((n, j) => n + j.dezenas.length, 0);
    const tamanhos = (c) => [...new Set(c.jogos.map((j) => j.dezenas.length))].sort((a, b) => a - b);
    const BORDA = {
      'nome-acento-emoji': [2, (c) => c.nome === 'Bolão São João 🍀'],
      'nome-html': [4, (c) => c.nome === '<b>&"'],
      'milionaria-trevos': [9, (c) => c.jogos.every((j) => j.trevos.length === 2) && new Set(c.jogos.map((j) => j.trevos.join())).size > 1],
      'timemania-times': [6, (c) => c.jogos.every((j) => j.extra) && new Set(c.jogos.map((j) => j.extra)).size === 4],
      'dia-de-sorte-marco': [8, (c) => c.jogos.every((j) => j.extra === 'Março')],
      'lotomania-dezena-100': [5, (c) => c.jogos.every((j) => j.dezenas.length === 50 && j.dezenas.includes(100))],
      'centavos-e-varint-de-2-bytes': [7, (c) => c.centavos === 123456 && c.concurso === 2750 && c.cotas === 300],
      'fronteira-lotofacil-90': [1, (c) => dezenas(c) === 90 && c.jogos.length === 6],
      'fronteira-lotofacil-105': [1, (c) => dezenas(c) === 105 && c.jogos.length === 7],
      'fronteira-timemania-100': [6, (c) => dezenas(c) === 100 && c.jogos.length === 10],
      'fronteira-timemania-101': [6, (c) => dezenas(c) === 101 && tamanhos(c).join() === '10,11'],
      'lista-de-texto': [2, (c) => c.jogos.every((j) => j.dezenas.length === 6)],
      'teste-do-app': [2, (c) => c.nome === 'Amigos' && c.concurso === 2750 && c.jogos.length === 1],
    };
    for (const max of [115, 150]) {
      BORDA[`maximo-lotomania-${max}`] = [5, (c) => c.jogos.length === max && dezenas(c) === max * 50];
      BORDA[`maior-v1-lotomania-${max}`] = [5, (c) => c.jogos.length === max && c.jogos.every((j) => j.dezenas.length === 50 && j.dezenas.includes(0))];
    }
    for (const [l] of Object.entries(LOTERIAS)) BORDA[`loteria-${l}`] = [Number(l), (c) => c.jogos.length > 0];
    for (const v of vetores.filter((x) => x.origem !== 'aparelho')) {
      assert.ok(v.caso in BORDA, `${v.id}: caso sem conteúdo declarado`);
      const [l, prova] = BORDA[v.caso];
      const c = conteudo(v);
      assert.deepEqual([v.esperado.l, c.l], [l, l], `${v.id}: loteria`);
      assert.ok(prova(c), `${v.id}: o conteúdo do token não é o da borda`);
      const centavos = Number(v.esperado.valor.replace(/\D/g, ''));
      assert.deepEqual(
        [c.nome, String(c.concurso), String(c.cotas), String(c.jogos.length), c.centavos],
        [v.esperado.nome, v.esperado.concurso, v.esperado.cotas, v.esperado.jogos, centavos],
        `${v.id}: esperado`,
      );
    }
    for (const v of vetores.filter((x) => x.formato === 'v2' && x.caso === 'timemania-times')) {
      assert.equal(conteudo(v).dicionario.length, 4, `${v.id}: dicionário`);
    }
  });

  test('vetores: token de aparelho não é cópia de outro', () => {
    for (const v of vetores.filter((x) => x.origem === 'aparelho')) {
      const iguais = vetores.filter((x) => x !== v && x.token === v.token).map((x) => x.id);
      assert.deepEqual(iguais, [], `${v.id}: token igual ao de outro vetor`);
    }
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
      // gzip íntegro, corpo curto: só a própria página percebe.
      'v2 com o corpo cortado depois do cabeçalho': v2Cortado(v2, 4),
      'v2 com o corpo cortado no meio do nome': v2Cortado(v2, conteudo({ token: v2, formato: 'v2' }).fimDoNome - 3),
      'v2 com o corpo cortado depois do nome': v2Cortado(v2, conteudo({ token: v2, formato: 'v2' }).fimDoNome),
      // Tamanho do nome num varint que estoura o número: só o "string truncada" o barra.
      'v2 com tamanho de nome impossível': v2Cortado(v2, 4, [1, 1, 1, ...Array(160).fill(0x80), 0]),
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
      const { elementos } = analisa(ler(pagina), pagina);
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

/** Argumentos da linha de comando; o que não se conhece é erro (`--base=…` rodaria contra o site errado). */
function argumentos([...args]) {
  const saida = { producao: false, base: SITE };
  while (args.length) {
    const a = args.shift();
    if (a === '--producao') saida.producao = true;
    else if (a === '--base' && saida.producao) {
      saida.base = (args.shift() ?? '').replace(/\/+$/, '');
      if (!/^https?:\/\/[^/]/.test(saida.base)) throw new Error('--base pede uma URL http(s)');
    } else throw new Error(`argumento desconhecido: ${a} (uso: --producao [--base URL])`);
  }
  return saida;
}

const { producao: emProducao, base } = argumentos(process.argv.slice(2));
if (emProducao) await producao(base);
else testes();
