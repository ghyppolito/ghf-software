// Ícone de cada app, para o `<Image>` do astro:assets (ADR-006). A fonte única: Nav, 404, Home,
// "Todos os apps" (ListaApps.astro) e o topo das legais (LegalLayout.astro) leem daqui (WP-10, fatia
// 10a; ICONES-APPS-DUPLICADOS-01). É o mesmo PNG do favicon da aba, menos no EclipseGo: o favicon
// tem 48 px, e o exibido é `eclipse-go-icone.png`, cópia byte a byte de public/assets/eclipse-go.png
// (442 px; ICONE-ECLIPSE-48PX-01). O nome difere de propósito: o Base acha o favicon por nome, e
// `src/assets/img/eclipse-go.png` é proibido (WP-36).
import type { ImageMetadata } from 'astro';
import type { ChaveApp } from '../i18n/apps';
import lottoexpert from './img/lottoexpert_favicon_v3.png';
import topowalk from './img/topo-walk.png';
import poleposition from './img/poleposition.png';
import eclipsego from './img/eclipse-go-icone.png';

export const iconesApps: Record<ChaveApp, ImageMetadata> = { lottoexpert, topowalk, poleposition, eclipsego };
