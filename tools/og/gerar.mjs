#!/usr/bin/env node
// Imagens de compartilhamento 1200×630 (WP-20, D16; composições aprovadas pelo usuário em 2026-11-29).
//
//   node tools/og/gerar.mjs [--saida <dir>]
//
// Preenche tools/og/modelo.html, fotografa com o Chrome do sistema (`google-chrome`, ou o caminho em
// $CHROME) e grava <nome>-v1.jpg com o `sharp` do lockfile (dependência do astro). A saída padrão é
// uma pasta nova do diretório temporário, nunca public/: quem publica copia para public/assets/og/
// depois da aprovação, e arte nova é -v2, nunca sobrescrita (a prévia fica em cache pela URL).
// Não roda no build nem no CI: o raster muda com a versão do Chrome, e o JPEG commitado é o artefato.
// Falha se faltar arquivo, token ou Chrome, se uma imagem for ampliada ou se o JPEG não couber.
import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, statSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { parseArgs } from 'node:util';
import sharp from 'sharp';

const LARGURA = 1200;
const ALTURA = 630;
const BYTES_MAX = 307200; // o mesmo teto do tools/check_site.py §14
const QUALIDADE = 88;
const QUALIDADE_MIN = 80;
const AQUI = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(AQUI, '..', '..');
const ASSETS = path.join(REPO, 'src', 'assets');

function falha(mensagem) {
  console.error(`gerar.mjs: ${mensagem}`);
  process.exit(1);
}

function arquivo(...partes) {
  const caminho = path.join(...partes);
  if (!existsSync(caminho)) falha(`arquivo ausente: ${path.relative(REPO, caminho)}`);
  return caminho;
}

/** URL da imagem de src/assets/img/; falha se `largura`×`altura` (a exibida) passar da nativa. */
async function imagem(nome, largura, altura = 0) {
  const caminho = arquivo(ASSETS, 'img', nome);
  const nativa = await sharp(caminho).metadata();
  if (largura > nativa.width || altura > nativa.height) {
    falha(`${nome}: exibida a ${largura} px, nativa ${nativa.width}×${nativa.height} — nada é ampliado`);
  }
  return pathToFileURL(caminho).href;
}

// Larguras exibidas: as mesmas de modelo.html (ícone .t 96, .m.linha 120, símbolo .s 677).
async function comCaptura(nome, icone, captura, largura = 280) {
  return `<div class="t"><img src="${await imagem(icone, 96, 96)}"><h1>${nome}</h1></div>`
    + `<div class="d"><div class="f"><img width="${largura}" src="${await imagem(captura, largura)}"></div></div>`;
}

async function soIcone(nome, icone) {
  return `<div class="m linha"><img src="${await imagem(icone, 120)}"><h1>${nome}</h1></div>`;
}

async function marca() {
  return `<div class="m"><div class="s"><img src="${await imagem('GHFSoftware.png', 677)}"></div>`
    + '<h1>GHF Software</h1><div class="l">Kotlin · Flutter · Google Cloud · Firebase</div></div>';
}

const ARTES = {
  ghf: { acento: '--color-brand', centro: '50%', corpo: marca },
  lottoexpert: {
    acento: '--color-app-lotto',
    centro: '82%',
    corpo: () => comCaptura('LottoExpert', 'lottoexpert_favicon_v3.png', 'lottoexpert/bolao.png'),
  },
  topowalk: {
    acento: '--color-app-topo',
    centro: '82%',
    corpo: () => comCaptura('TopoWalk', 'topo-walk.png', 'topowalk/hero.png'),
  },
  poleposition: {
    acento: '--color-app-pole',
    centro: '82%',
    corpo: () => comCaptura('Pole Position', 'poleposition.png', 'poleposition/painel.png'),
  },
  eclipsego: {
    acento: '--color-app-eclipse',
    centro: '50%',
    corpo: () => soIcone('EclipseGo', 'eclipse-go.png'),
  },
};

const { values } = parseArgs({ options: { saida: { type: 'string' } } });
const saida = values.saida ? path.resolve(values.saida) : mkdtempSync(path.join(tmpdir(), 'ghf-og-'));
const publico = path.join(REPO, 'public');
if (saida === publico || saida.startsWith(publico + path.sep)) {
  falha('--saida não pode ser public/: gere fora, confira e copie');
}
mkdirSync(saida, { recursive: true });

const css = readFileSync(arquivo(REPO, 'src', 'styles', 'tokens.css'), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '');
const modelo = readFileSync(arquivo(AQUI, 'modelo.html'), 'utf8');
const fonte = pathToFileURL(arquivo(ASSETS, 'fonts', 'inter-latin-wght.woff2')).href;
const chrome = process.env.CHROME ?? 'google-chrome';

/** Declarações das `--color-*` que o HTML usa, com o valor de tokens.css. */
function tokens(html) {
  return [...new Set(html.match(/--color-[\w-]+/g))].filter((nome) => nome !== '--color-').map((nome) => {
    const valor = css.match(new RegExp(`(?<![\\w-])${nome}:\\s*([^;]+);`))?.[1];
    if (!valor) falha(`token ${nome} ausente de src/styles/tokens.css`);
    return `${nome}: ${valor.trim()};`;
  }).join(' ');
}

const tmp = mkdtempSync(path.join(tmpdir(), 'ghf-og-chrome-'));
process.on('exit', () => rmSync(tmp, { recursive: true, force: true }));

for (const [nome, arte] of Object.entries(ARTES)) {
  const corpo = await arte.corpo();
  // sem os comentários, que citam nomes de marcador e de token
  let html = modelo.replace(/<!--[\s\S]*?-->|\/\*[\s\S]*?\*\//g, '')
    .replace('{{fonte}}', fonte).replace('{{acento}}', arte.acento)
    .replace('{{centro}}', arte.centro).replace('{{corpo}}', corpo);
  html = html.replace('{{tokens}}', tokens(html));
  const sobra = html.match(/\{\{\w+\}\}/);
  if (sobra) falha(`${nome}: marcador ${sobra[0]} sem valor`);
  const pagina = path.join(tmp, `${nome}.html`);
  const foto = path.join(tmp, `${nome}.png`);
  writeFileSync(pagina, html);
  try {
    execFileSync(chrome, [
      '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
      '--force-device-scale-factor=1', '--virtual-time-budget=5000',
      // janela maior que a arte: o headless novo desconta a moldura da janela
      '--window-size=1200,800', `--user-data-dir=${path.join(tmp, 'perfil')}`,
      '--no-first-run', '--host-resolver-rules=MAP * ~NOTFOUND', // nenhuma requisição de rede
      `--screenshot=${foto}`, pathToFileURL(pagina).href,
    ], { stdio: 'pipe', timeout: 60000 });
  } catch (erro) {
    falha(erro.code === 'ENOENT' ? `Chrome não encontrado (${chrome}); defina $CHROME` : `Chrome: ${erro.message}`);
  }
  if (!existsSync(foto)) falha(`${nome}: o Chrome não gravou a captura`);
  const recorte = await sharp(foto).extract({ left: 0, top: 0, width: LARGURA, height: ALTURA })
    .removeAlpha().toBuffer();
  // q88, a qualidade das imagens que o usuário aprovou (2026-11-29); desce só se não couber no teto
  let jpeg;
  let qualidade = QUALIDADE;
  for (; qualidade >= QUALIDADE_MIN; qualidade -= 1) {
    jpeg = await sharp(recorte).jpeg({ quality: qualidade, chromaSubsampling: '4:4:4', progressive: true }).toBuffer();
    if (jpeg.length <= BYTES_MAX) break;
  }
  if (jpeg.length > BYTES_MAX) falha(`${nome}: ${jpeg.length} bytes com qualidade ${QUALIDADE_MIN} (máximo ${BYTES_MAX})`);
  const destino = path.join(saida, `${nome}-v1.jpg`);
  writeFileSync(destino, jpeg);
  console.log(`${destino}  ${LARGURA}×${ALTURA}  q${qualidade}  ${statSync(destino).size} bytes`);
}
