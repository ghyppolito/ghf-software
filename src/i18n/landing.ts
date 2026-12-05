// Formato único do conteúdo de uma landing de app (WP-10, fatia 5; D29). Template em
// src/components/landing/ (`Landing App.dc.html` da rodada 3); cada app tem um dicionário
// `src/i18n/<app>.ts` com `{ pt, en } satisfies Record<Idioma, ConteudoApp>`.
//
// Copy (D25): cada frase do conteúdo vem do dicionário publicado, do README/ASO do app ou de uma
// resposta do usuário registrada no WP; nunca do export. Os rótulos de interface de
// `rotulosLanding` são os de `content/i18n.js` do export.
//
// Espelho (ADR-007): `exigeEspelho` falha o build se uma língua tem bloco, item ou imagem que a
// outra não tem, ou texto vazio. Não há faixa de "língua parcial" (`LA:13-20` do export).
import { rota, type Idioma } from './idiomas';
import type { ChaveUi } from './ui';
import type { ChaveApp } from './apps';

export interface Etiqueta {
  texto: string;
  /** etiqueta do plano pago: no acento do app */
  pro?: boolean;
}

export interface Funcionalidade {
  titulo: string;
  descricao: string;
  etiqueta?: Etiqueta;
  /** chave em `imagens.funcionalidades` do `Landing`, igual em todas as línguas */
  imagem?: string;
  /** obrigatório se há imagem */
  alt?: string;
  /** como a imagem sai (WP-10, fatia 7): `captura` (tela do app na moldura de aparelho, o padrão),
   *  `documento` (página de um arquivo gerado pelo app, ex.: o laudo PDF do TopoWalk, em papel com
   *  borda e brilho do acento; landing/Documento.astro) ou `imagem` (fatia 8: imagem que o app gera
   *  para tela, ex.: o card PNG de compartilhamento do Pole Position; a mesma figura do documento,
   *  em superfície escura em vez de papel); igual em todas as línguas */
  imagemTipo?: 'captura' | 'documento' | 'imagem';
  /** ícone (nome em src/icons/fa/solid/) do destaque sem imagem, que sai em cartão (WP-30, fatia 2);
   *  igual em todas as línguas */
  icone?: string;
}

export interface GrupoTodas {
  titulo: string;
  itens: { nome: string; descricao: string; etiqueta?: Etiqueta }[];
}

export interface Fato {
  titulo: string;
  texto: string;
}

export interface Pergunta {
  pergunta: string;
  resposta: string;
}

export type Planos = {
  lead: string;
  /** nota do plano; `selo` é o círculo ao lado (o "18" do LottoExpert); `termos` é o caminho pt da
   *  página de termos, ex.: 'lottoexpert-terms.html' */
  nota?: { texto: string; selo?: string; termos?: string };
} & (
  | {
      tipo: 'niveis';
      niveis: { nome: string; preco: string; periodo?: string; descricao: string; destaque?: boolean }[];
      comparacao: {
        colRecurso: string;
        colGratis: string;
        colPago: string;
        colPagoSub: string;
        linhas: [string, string, string][];
        /** índices (0-based) de `linhas` que ficam na tabela principal; as outras vão para "Ver
         *  tabela completa" (WP-30, fatia 2). Iguais em todas as línguas. */
        principais: number[];
      };
    }
  | {
      tipo: 'gratis-pro';
      gratis: { titulo: string; sub: string; itens: string[] };
      pro: { titulo: string; sub: string; itens: { nome: string; descricao: string }[]; nota?: string };
    }
);

export interface ConteudoApp {
  /** <head>; og e twitter repetem (WP-21) */
  meta: { title: string; description: string };
  /** lido pela Home (fatia 6) */
  resumo: { tag: string; descricao: string; curta: string };
  hero: { kicker?: string; titulo: string; lead: string; meta?: string; alt: string };
  /** 1 a 4 (Kit v3: no máximo 4 destaques) */
  funcionalidades: Funcionalidade[];
  todas?: GrupoTodas[];
  /** 2 a 4 */
  prova?: Fato[];
  planos?: Planos;
  /** uma frase; o link da política vem do rótulo */
  privacidade: string;
  faq: Pergunta[];
  /** aviso no fim da página (jogo responsável do LottoExpert, fatia 9) */
  aviso?: string;
}

interface RotulosLanding {
  cta: string;
  features: string;
  seeAll: string;
  proof: string;
  faq: string;
  plans: string;
  freepro: string;
  privacy: string;
  privacyPolicy: string;
  /** com `{app}` no lugar do nome */
  ctaH: string;
  terms: string;
  /** `<summary>` das linhas da comparação fora da tabela principal (WP-30, fatia 2) */
  fullTable: string;
  /** nome (só leitor de tela) da região rolável da tabela dentro do "Ver tabela completa" (WP-30, fatia 2) */
  fullTableRegion: string;
}

// `cta`, `features`, `seeAll`, `proof`, `faqH`, `plans`, `freepro`, `privacy`, `privacyPolicy`,
// `ctaH` e `terms` de `content/i18n.js` do export (rodada 3). `fullTable` e `fullTableRegion`: rótulos
// aprovados pelo usuário em 2026-11-24 (WP-30, fatia 2).
export const rotulosLanding: Record<Idioma, RotulosLanding> = {
  pt: {
    cta: 'Baixar na Google Play',
    features: 'Funcionalidades',
    seeAll: 'Ver todas as funcionalidades',
    proof: 'Como o app trabalha',
    faq: 'Perguntas frequentes',
    plans: 'Planos',
    freepro: 'Grátis e Pro',
    privacy: 'Privacidade',
    privacyPolicy: 'Política de privacidade',
    ctaH: 'Baixe o {app}',
    terms: 'Termos de uso',
    fullTable: 'Ver tabela completa',
    fullTableRegion: 'Demais funcionalidades',
  },
  en: {
    cta: 'Get it on Google Play',
    features: 'Features',
    seeAll: 'See all features',
    proof: 'How the app works',
    faq: 'Frequently asked questions',
    plans: 'Plans',
    freepro: 'Free & Pro',
    privacy: 'Privacy',
    privacyPolicy: 'Privacy policy',
    ctaH: 'Get {app}',
    terms: 'Terms of use',
    fullTable: 'See full table',
    fullTableRegion: 'Other features',
  },
};

/** Todo texto (string) de um valor, com o caminho, para achar o vazio. */
function textos(valor: unknown, caminho: string, saida: [string, string][]): [string, string][] {
  if (typeof valor === 'string') saida.push([caminho, valor]);
  else if (Array.isArray(valor)) valor.forEach((v, i) => textos(v, `${caminho}[${i}]`, saida));
  else if (valor && typeof valor === 'object') {
    for (const [k, v] of Object.entries(valor)) textos(v, caminho ? `${caminho}.${k}` : k, saida);
  }
  return saida;
}

/** Forma de um conteúdo sem o texto: blocos presentes, contagens, chaves de imagem e flags `pro`.
 *  Duas línguas com a mesma forma são espelho uma da outra. */
function forma(c: ConteudoApp): unknown {
  return {
    hero: { kicker: c.hero.kicker !== undefined, meta: c.hero.meta !== undefined },
    funcionalidades: c.funcionalidades.map((f) => ({
      imagem: f.imagem ?? null,
      imagemTipo: f.imagemTipo ?? null,
      etiqueta: f.etiqueta ? { pro: !!f.etiqueta.pro } : null,
      icone: f.icone ?? null,
    })),
    todas: c.todas?.map((g) => g.itens.map((i) => (i.etiqueta ? { pro: !!i.etiqueta.pro } : null))) ?? null,
    prova: c.prova?.length ?? null,
    planos: c.planos
      ? {
          tipo: c.planos.tipo,
          nota: c.planos.nota ? { selo: c.planos.nota.selo !== undefined, termos: c.planos.nota.termos ?? null } : null,
          ...(c.planos.tipo === 'niveis'
            ? { niveis: c.planos.niveis.map((n) => ({ d: !!n.destaque, p: n.periodo !== undefined })), linhas: c.planos.comparacao.linhas.length, principais: c.planos.comparacao.principais }
            : { gratis: c.planos.gratis.itens.length, pro: c.planos.pro.itens.length, notaPro: c.planos.pro.nota !== undefined }),
        }
      : null,
    faq: c.faq.length,
    aviso: c.aviso !== undefined,
  };
}

/** Falha o build se as línguas de uma landing não são espelho (ADR-007) ou se o conteúdo sai do
 *  template: texto vazio, imagem sem `alt`, sem arquivo ou sem destaque que a use, destaque com
 *  `icone` e `imagem`, mais de 4 destaques ou fatos. Teste: tools/test_landing.mjs. */
export function exigeEspelho(app: string, c: Record<Idioma, ConteudoApp>, chavesImagem: string[] = []): void {
  const erros: string[] = [];
  const linguas = Object.keys(c) as Idioma[];
  // pt é o idioma primário (CLAUDE.md): a base do espelho não depende da ordem das chaves.
  const base: Idioma = 'pt' in c ? ('pt' as Idioma) : linguas[0];
  for (const l of linguas) {
    const x = c[l];
    for (const [onde, texto] of textos(x, '', [])) {
      if (texto.trim() === '') erros.push(`[${l}] ${onde}: texto vazio`);
    }
    if (x.funcionalidades.length < 1 || x.funcionalidades.length > 4) {
      erros.push(`[${l}] funcionalidades: ${x.funcionalidades.length} (1 a 4)`);
    }
    if (x.prova && (x.prova.length < 2 || x.prova.length > 4)) erros.push(`[${l}] prova: ${x.prova.length} (2 a 4)`);
    if (x.planos?.tipo === 'niveis') {
      const { linhas, principais } = x.planos.comparacao;
      const unicos = new Set(principais);
      if (unicos.size !== principais.length || principais.some((n) => !Number.isInteger(n) || n < 0 || n >= linhas.length)) {
        erros.push(`[${l}] planos.comparacao.principais: índice repetido ou fora de 0..${linhas.length - 1}`);
      }
    }
    // Imagem passada ao Landing que nenhum destaque usa: o arquivo iria a dist/_astro/ sem aparecer.
    for (const chave of chavesImagem) {
      if (!x.funcionalidades.some((f) => f.imagem === chave)) {
        erros.push(`[${l}] imagens.funcionalidades.${chave}: sem destaque que a use`);
      }
    }
    x.funcionalidades.forEach((f, i) => {
      // O ícone é do destaque sem imagem (Funcionalidades.astro): com imagem, ele não sairia.
      if (f.icone !== undefined && f.imagem !== undefined) {
        erros.push(`[${l}] funcionalidades[${i}]: \`icone\` e \`imagem\` juntos`);
      }
      if (f.imagem === undefined) {
        if (f.imagemTipo) erros.push(`[${l}] funcionalidades[${i}]: \`imagemTipo\` sem imagem`);
        return;
      }
      if (!f.alt) erros.push(`[${l}] funcionalidades[${i}]: imagem \`${f.imagem}\` sem alt`);
      if (!chavesImagem.includes(f.imagem)) erros.push(`[${l}] funcionalidades[${i}]: imagem \`${f.imagem}\` não passada ao Landing`);
    });
    if (l !== base && JSON.stringify(forma(x)) !== JSON.stringify(forma(c[base]))) {
      erros.push(`[${l}] não é espelho de [${base}]: blocos, contagens, imagens ou etiquetas pro diferem`);
    }
  }
  if (erros.length) throw new Error(`landing ${app}:\n  ${erros.join('\n  ')}`);
}

/** Itens do Nav da landing: as âncoras das seções que existem e a política do app. */
export function itensNav(c: ConteudoApp, lang: Idioma, app: ChaveApp): { href: string; chave: ChaveUi }[] {
  const itens: { href: string; chave: ChaveUi }[] = [{ href: '#funcionalidades', chave: 'nav_funcionalidades' }];
  if (c.planos) itens.push({ href: '#planos', chave: c.planos.tipo === 'gratis-pro' ? 'nav_gratis_pro' : 'nav_planos' });
  itens.push({ href: '#faq', chave: 'nav_faq' });
  itens.push({ href: rota(lang, `${app}-privacy.html`), chave: 'nav_privacidade' });
  return itens;
}
