#!/usr/bin/env node
// Arte do logo da GHF (WP-35, D37 a2/b1): derivada do PNG atual, sem redesenho e sem texto.
//
//   node tools/logo/gerar.mjs [--saida <dir>]
//
// Lê public/assets/GHFSoftware.png e os tokens de src/styles/tokens.css e grava, com o `sharp` do
// lockfile (dependência do astro):
//   ghf-simbolo.png  312×132: o recorte do Logo.astro com a cor fixada para fundo escuro
//                    (min(255, round(1,9·v)) em R, G e B, alfa intacto: o `brightness(1.9)` do handoff);
//   ghf-logo-v1.png  336×336: o símbolo nativo (296×118, sem escala) centrado sobre `--color-bg`,
//                    cantos retos e fundo até a borda.
// A saída padrão é uma pasta nova do diretório temporário, nunca public/: quem publica copia depois da
// aprovação, e arte nova na URL fixa é -v2, nunca sobrescrita. Não roda no build nem no CI.
// Falha se faltar arquivo ou token, ou se a caixa do símbolo na origem não for a esperada.
import { existsSync, mkdirSync, mkdtempSync, readFileSync, realpathSync, renameSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { parseArgs } from 'node:util';
import sharp from 'sharp';

const RECORTE = { left: 182, top: 89, width: 312, height: 132 }; // 52:22 exato
const SIMBOLO = { left: 190, top: 96, width: 296, height: 118 }; // caixa do alfa > 0
const TEXTO_Y = 228; // linha vazia entre o símbolo e o texto do logo
const GANHO = 1.9;
const LADO = 336; // 48×7
const REPO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');

function falha(mensagem) {
  console.error(`gerar.mjs: ${mensagem}`);
  process.exit(1);
}

function arquivo(...partes) {
  const caminho = path.join(...partes);
  if (!existsSync(caminho)) falha(`arquivo ausente: ${path.relative(REPO, caminho)}`);
  return caminho;
}

/** Caminho real (symlinks resolvidos), mesmo que as últimas pastas ainda não existam. */
function real(caminho) {
  return existsSync(caminho) ? realpathSync(caminho) : path.join(real(path.dirname(caminho)), path.basename(caminho));
}

function recusaPublico(caminho) {
  const publico = realpathSync(path.join(REPO, 'public'));
  const destino = real(caminho);
  if (destino === publico || destino.startsWith(publico + path.sep)) {
    falha('--saida não pode ser public/ (nem um link para lá): gere fora, confira e copie');
  }
}

const { values } = parseArgs({ options: { saida: { type: 'string' } } });
if (values.saida !== undefined && !values.saida.trim()) falha('--saida vazio');
if (values.saida !== undefined) recusaPublico(path.resolve(values.saida));

const css = readFileSync(arquivo(REPO, 'src', 'styles', 'tokens.css'), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '');

/** Valor #rrggbb da `--color-*` em tokens.css. */
function token(nome) {
  const valor = css.match(new RegExp(`(?<![\\w-])${nome}:\\s*(#[0-9a-f]{6})\\s*;`, 'i'))?.[1];
  if (!valor) falha(`token ${nome} ausente de src/styles/tokens.css (ou não é #rrggbb)`);
  return valor;
}

const fundo = token('--color-bg');
const origem = arquivo(REPO, 'public', 'assets', 'GHFSoftware.png');
const { data, info } = await sharp(origem).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
if (info.channels !== 4 || info.width < RECORTE.left + RECORTE.width || info.height < TEXTO_Y) {
  falha(`GHFSoftware.png: ${info.width}×${info.height}, ${info.channels} canais — não é a arte esperada`);
}

let [x0, y0, x1, y1] = [info.width, info.height, -1, -1]; // caixa real do alfa > 0, acima do texto
for (let y = 0; y < info.height; y += 1) {
  for (let x = 0; x < info.width; x += 1) {
    const i = (y * info.width + x) * 4;
    if (data[i + 3] > 0 && y < TEXTO_Y) {
      [x0, y0, x1, y1] = [Math.min(x0, x), Math.min(y0, y), Math.max(x1, x), Math.max(y1, y)];
    }
    for (let c = 0; c < 3; c += 1) data[i + c] = Math.min(255, Math.round(GANHO * data[i + c]));
  }
}
if (x0 !== SIMBOLO.left || y0 !== SIMBOLO.top
  || x1 !== SIMBOLO.left + SIMBOLO.width - 1 || y1 !== SIMBOLO.top + SIMBOLO.height - 1) {
  falha(x1 < 0 ? 'GHFSoftware.png: símbolo todo transparente'
    : `GHFSoftware.png: símbolo em x ${x0}–${x1}, y ${y0}–${y1}, diferente da caixa esperada`);
}

const recorta = (area) => sharp(data, { raw: info }).extract(area).png().toBuffer();
const simbolo = await recorta(RECORTE);

const quadrado = await sharp({ create: { width: LADO, height: LADO, channels: 3, background: fundo } })
  .composite([{
    input: await recorta(SIMBOLO),
    left: (LADO - SIMBOLO.width) / 2,
    top: (LADO - SIMBOLO.height) / 2,
  }]).removeAlpha().png().toBuffer();

// Só aqui, com as duas prontas, algo é gravado no destino. O rename troca um link no lugar do arquivo
// em vez de escrever no alvo dele.
const saida = values.saida === undefined ? mkdtempSync(path.join(tmpdir(), 'ghf-logo-')) : path.resolve(values.saida);
mkdirSync(saida, { recursive: true });
recusaPublico(saida);
for (const [nome, png] of [['ghf-simbolo.png', simbolo], ['ghf-logo-v1.png', quadrado]]) {
  const destino = path.join(saida, nome);
  const parcial = mkdtempSync(path.join(saida, '.parcial-'));
  writeFileSync(path.join(parcial, 'arte.png'), png);
  renameSync(path.join(parcial, 'arte.png'), destino);
  rmSync(parcial, { recursive: true });
  const { width, height } = await sharp(png).metadata();
  console.log(`${destino}  ${width}×${height}  ${png.length} bytes`);
}
