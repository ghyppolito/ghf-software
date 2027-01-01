// Conteúdo da landing do LottoExpert (lottoexpert.html), pt e en, no formato único de landing.ts
// (WP-10, fatia 9; D29). Origem de cada frase (D25), com as respostas do usuário de 2026-11-24
// registradas no WP-10 (fatia 9). Siglas: ASO = ../lotto-expert/docs/ASO_METADATA.md na tag
// v2.06.00; LC = ../lotto-expert/docs/LottoExpertContent.md; FC = FreemiumConfig.kt do app na tag
// v2.06.00; LT = este arquivo antes da fatia 9 (dicionário transportado da página antiga, WP-08);
// TERMOS = src/content/legal/lottoexpert-terms.{pt,en}.md. O en é tradução fiel do pt (ADR-007).
// - `meta`: `title` e `description` já publicados (ficha da Play: ASO:11 e ASO:20; WP-21, D19).
// - `resumo`: o texto do card da Home, movido de home.ts sem edição (o card lê `tag` e `curta`).
// - `hero`: título da ficha (ASO:11; en D19 c), lead = descrição curta (ASO:20) + a frase de ASO:31
//   sem a abertura ("A ferramenta definitiva…", "Chega de…"); sem kicker nem o selo "Vantagem
//   Competitiva" (LOTTO-COPY-VANTAGEM-01). A `meta` é texto do usuário. O `alt` descreve a Home sem
//   valores e sem falar em ganho.
// - `funcionalidades` (ordem: fechamento, bolão, scanner, prestação de contas — decisão do usuário em
//   2026-11-24, WP-30 fatia 2; as quatro com captura, em zigzag):
//   ASO:35@v2.08.00 (o scanner livre na Mega-Sena e na Lotofácil; WP-37) mais a frase do limite de 10
//   salvos, de HelpScreen.kt:178@v2.08.00 (aprovadas pelo usuário em 2026-12-01), ASO:37 (8 modalidades; a frase X/Y é LC:15 e "a garantia é sobre pontos, não sobre lucro" é
//   ../lotto-expert/docs/SPEC_desdobramento_fechamento_volante.md:91 — a ASO:37 diz "garanta uma
//   premiação mínima", que a landing não usa), ASO:41 (mais os
//   limites de FC/LT) e LT `feat17_*`. O plano pago se chama Premium na landing (D38, WP-38), como no
//   app, na ficha e no texto legal; tools/check_site.py §5 (NOME_PLANO_PROIBIDO) barra o nome antigo.
// - `todas`: LT `feat16_*` e FC:43-44 (Teimosinha), LC:82-87 e APP:102@c6ed3e9b (conferência:
//   "Vincule cada jogo a um concurso." de LC:82-87 + P2, com o "Premium" de origem, D38; WP-33, D36 a1),
//   ASO:45 (resultados), APP:117@c6ed3e9b (Meu Desempenho, com "inclusive dos seus bolões" e a amostra
//   desfocada que já estavam aqui; WP-33), LT `feat12_*` (backup). APP = ../lotto-expert,
//   app/src/main/java/br/com/ghfsoftware/lottoexpert/ui/components/PaywallBottomSheet.kt.
// - O ASO deixou de ser origem das frases da conferência, do Meu Desempenho e da tabela (WP-33): está
//   parado em c7f11f0a (2026-08-08), antes da régua de publicidade do app 2.07.00–2.07.02
//   (LOTTO-ASO-DESATUALIZADO-2-07-01, no repositório do app). A origem é o código do app.
// - `prova`: ASO:62 e LC:36; LC:47; ASO:63 e ASO:72.
// - `planos`: LT `pricing_subtitle` + `plan_purchase_in_app`; o preço saiu: a frase do `lead` sobre ele e
//   "Assinatura mensal/anual" derivam dos Termos §4 @v2.09.00; "Acesso completo…" é de ASO:68-69 e o
//   Vitalício, de ASO:70-72. Textos aprovados pelo usuário em 2027-01-01 (WP-45, D51); a nota de idade de TERMOS (pt:34,
//   en:33); a tabela é a `price_*` de LT, com a coluna paga "Premium" (D38),
//   com a linha do fechamento (8 modalidades) e a da Teimosinha (FC:43-44; TEIMOSINHA-FORA-DA-TABELA-01).
//   Conferência e resumo (WP-33): a conferência é de todos (LottoExpertContent.md:17 @7826e93e); a
//   linha usa o nome do item de `todas` ("Conferência dos Jogos" / "Ticket Checking"). "Resumo do
//   Sorteio por Notificação" é APP:101@c6ed3e9b, o nome do perk em
//   domain/journey/PremiumJourney.kt:61@c6ed3e9b; "Meu Desempenho (Gastos, Prêmios e Evolução)" é
//   APP:158@c6ed3e9b. As três em Title Case, como as outras linhas (decisão do usuário, 2026-11-29).
//   `principais` acompanha a linha nova (índice 5). "Compartilhar Link de Convite": política §4.8
//   @v2.08.00, que tirou o QR code do convite (aprovado em 2026-12-01, WP-42).
//   "Filtros Avançados" (D38) é o nome em PaywallBottomSheet.kt:156@v2.08.00; "Advanced Filters" é texto
//   aprovado pelo usuário em 2026-12-01, sem origem no app.
//   Scanner (WP-37, textos aprovados pelo usuário em 2026-12-01): ASO:67@v2.08.00 no grátis e
//   README.md:180@v2.08.00 no pago; "por loteria" nos jogos salvos é HelpScreen.kt:178@v2.08.00.
// - `privacidade`: LC:35 (com o "Premium" de origem, D38), com a exceção do link de convite da política
//   do app §1/§2/§4.8 @v2.08.00, texto aprovado pelo usuário em 2026-12-01 (WP-42).
// - `faq`: LC §12 (LC:558, :561, :567, :570, :579), respostas literais (com o "Premium" de origem, D38),
//   menos a dos dados no celular, com a exceção da política §2/§4.8 @v2.08.00 (aprovada em 2026-12-01, WP-42).
// - `aviso`: ASO:74.
//
// Jogo responsável: tools/check_site.py §5 (COPY_PROIBIDA) lê este arquivo (FONTES_LOTTO). A regra
// é por linha: frase com "garant"/"guarantee" fica numa linha só.
// Publicidade: o §5 também aplica a este arquivo, por linha, a régua do app 2.07.02
// (COPY_PUBLICIDADE_LOTTO, WP-33; termos e motivos na lista, em tools/check_site.py).
import type { Idioma } from './idiomas';
import type { ConteudoApp } from './landing';

export const lottoexpert = {
  pt: {
    meta: {
      title: 'LottoExpert: Loterias e Bolão — GHF Software',
      description: 'Scanner de bilhetes, fechamentos, bolão e resultados oficiais da Caixa.',
    },
    resumo: {
      tag: 'Estatística & OCR',
      descricao:
        'Engenharia estatística para loterias com motor combinatório offline, scanner de bilhetes via OCR e gestão de bolões.',
      curta: 'Análise matemática e fechamentos offline.',
    },
    hero: {
      titulo: 'LottoExpert: Loterias e Bolão',
      lead: 'Scanner de bilhetes, fechamentos, bolão e resultados oficiais da Caixa. Com análise estatística avançada, conferência automática e processamento local no seu celular, você tem o controle total das suas apostas — do jogo ao resultado.',
      meta: 'Grátis, com plano Premium opcional · Android 8.0 ou superior',
      alt: 'Tela inicial do LottoExpert: as loterias da Caixa, cada uma com a data do próximo sorteio e a estimativa de prêmio.',
    },
    funcionalidades: [
      {
        titulo: 'Fechamento com garantia matemática',
        descricao:
          'Matrizes provadas matematicamente para as 8 modalidades de dezenas: Lotofácil, Mega-Sena, Quina, Lotomania, Timemania, Dupla Sena, Dia de Sorte e +Milionária. Se X das suas dezenas saírem, algum jogo faz ao menos Y pontos. A garantia é sobre pontos, não sobre lucro.',
        etiqueta: { texto: 'Premium', pro: true },
        imagem: 'fechamento',
        alt: 'Tela de fechamento da Lotofácil no LottoExpert: a explicação da garantia de pontos e as matrizes para escolher, cada uma com o número de dezenas, os pontos garantidos, a quantidade de jogos e o custo.',
      },
      {
        titulo: 'Gerador de bolões',
        descricao:
          'Organize grupos de apostas, importe jogos via link direto, compartilhe o PDF profissional com os participantes e configure renovação automática para o próximo concurso (Premium). O plano gratuito tem 1 bolão ativo, com até 10 participantes.',
        imagem: 'bolao',
        alt: 'Tela de um bolão lacrado no LottoExpert: valor da cota, cotas arrecadadas, botão de compartilhar, opção de bolão recorrente e a lista de participantes com a situação do pagamento.',
      },
      {
        titulo: 'Scanner de bilhetes',
        descricao:
          'Aponte a câmera e confira seus jogos na hora. O app identifica números, concursos e calcula seus prêmios automaticamente, tudo no seu celular, sem enviar foto para nenhum servidor. Grátis na Mega-Sena e na Lotofácil; nas outras 7 loterias, exclusivo Premium. Conferir não exige salvar; para salvar os jogos lidos, vale o limite de 10 jogos salvos por loteria da versão gratuita.',
        imagem: 'scanner',
        alt: 'Scanner do LottoExpert na Lotofácil: a câmera enquadra um jogo de 15 dezenas, com o aviso de 1 jogo capturado e o botão Ver Resultados.',
      },
      {
        titulo: 'Prestação de contas do bolão',
        descricao:
          'Após o sorteio, o organizador gera uma imagem com o resultado do bolão e a divisão informativa do prêmio por participante. Nomes podem ser ocultados.',
        imagem: 'prestacao',
        alt: 'Prestação de contas de um bolão da Mega-Sena no LottoExpert: o resultado sem prêmio, o valor por cota, a lista de participantes com as cotas e o valor de cada um, a opção de mostrar nomes e o botão Prestar contas.',
      },
    ],
    todas: [
      {
        titulo: 'Acompanhar seus jogos',
        itens: [
          {
            nome: 'Teimosinha',
            descricao:
              'Registre o mesmo jogo em vários concursos seguidos e acompanhe a conferência de cada um. No plano gratuito, um concurso por vez; no Premium, até 12 de uma vez.',
          },
          {
            nome: 'Conferência dos jogos',
            descricao:
              'Vincule cada jogo a um concurso. O app já confere seus jogos sozinho, também na versão gratuita. No Premium, após cada sorteio chega uma notificação por loteria com os acertos e o valor do prêmio das suas participações, sem precisar abrir o app.',
          },
          {
            nome: 'Resultados oficiais',
            descricao:
              'Mega-Sena, Lotofácil, Quina, Lotomania, Timemania, Dupla Sena, Dia de Sorte, +Milionária e Super Sete, sincronizados automaticamente a cada sorteio, com widget na tela inicial.',
          },
        ],
      },
      {
        titulo: 'Desempenho e dados',
        itens: [
          {
            nome: 'Meu Desempenho',
            descricao:
              'Quanto você gastou e recebeu: evolução mensal e desempenho por loteria, inclusive dos seus bolões — cresce a cada concurso registrado. O plano gratuito mostra uma amostra desfocada.',
            etiqueta: { texto: 'Premium', pro: true },
          },
          {
            nome: 'Backup no Google Drive',
            descricao:
              'Backup manual e automático (diário) na pasta oculta do app em sua conta Google Drive. A restauração não sobrescreve jogos nem bolões existentes.',
            etiqueta: { texto: 'Premium', pro: true },
          },
        ],
      },
    ],
    prova: [
      {
        titulo: 'Funciona sem internet',
        texto:
          'Consulte jogos salvos e gere matrizes mesmo sem internet. Os resultados ficam armazenados localmente após a sincronização.',
      },
      {
        titulo: 'Leitura no aparelho',
        texto: 'No scanner, toda a análise acontece no dispositivo e nenhuma imagem é enviada para servidores.',
      },
      {
        titulo: 'Sem anúncios',
        texto: 'Experiência limpa e focada no que importa: sua análise. Sem anúncios em nenhum plano.',
      },
    ],
    planos: {
      tipo: 'niveis',
      lead: 'Planos flexíveis para se adequar ao seu estilo de aposta. Cancele quando quiser. Disponível para compra no app: o preço de cada plano é o exibido na Google Play no momento da compra.',
      niveis: [
        { nome: 'Mensal', descricao: 'Assinatura mensal. Acesso completo. Cancele quando quiser.' },
        {
          nome: 'Anual',
          descricao: 'Assinatura anual. Acesso completo por um ano inteiro.',
          destaque: true,
        },
        {
          nome: 'Vitalício',
          descricao: 'Pague uma vez. Use para sempre. Sem renovação automática.',
        },
      ],
      nota: {
        texto:
          'O LottoExpert é destinado a usuários maiores de 18 anos, dada a natureza do conteúdo (loterias e jogos de azar regulamentados pela legislação brasileira).',
        selo: '18',
        termos: 'lottoexpert-terms.html',
      },
      comparacao: {
        colRecurso: 'Funcionalidade',
        colGratis: 'Grátis',
        colPago: 'Premium',
        colPagoSub: 'Mensal · Anual · Vitalício',
        principais: [0, 1, 2, 3, 4, 5, 6, 15, 19],
        linhas: [
          ['Loterias Básicas (Mega-Sena/Lotofácil)', 'Incluído', 'Incluído'],
          ['Gerador para todas as loterias (9 modalidades)', 'Não incluído', 'Incluído'],
          ['Fechamento com garantia (8 modalidades)', 'Não incluído', 'Incluído'],
          ['Scanner de Bilhetes (OCR)', 'Livre na Mega-Sena e na Lotofácil', 'Todas as 9 loterias'],
          ['Conferência dos Jogos', 'Automática', 'Automática'],
          ['Resumo do Sorteio por Notificação', 'Não incluído', 'Incluído'],
          ['Meu Desempenho (Gastos, Prêmios e Evolução)', 'Amostra desfocada', 'Análise Completa'],
          ['Estratégias Salvas (Presets)', '1 Preset', 'Ilimitados'],
          ['Alertas Inteligentes (Limiar & Dezenas)', 'Não incluído', 'Incluído'],
          ['Backtesting Histórico', 'Não incluído', 'Incluído'],
          ['Filtros Avançados no Gerador', 'Não incluído', 'Incluído'],
          ['Jogos Salvos (Carteira)', 'Até 10 por loteria', 'Ilimitado'],
          ['Jogos por Concurso', 'Até 5 por concurso', 'Ilimitado'],
          ['Teimosinha (mesmo jogo em vários concursos)', '1 concurso por vez', 'Até 12 concursos'],
          ["PDF Limpo (Sem marca d'água)", 'Não incluído', 'Incluído'],
          ['Bolões Simultâneos', '1 Ativo', 'Ilimitado'],
          ['Participantes por Bolão', 'Até 10', 'Ilimitado'],
          ['Compartilhar Link de Convite', 'Incluído', 'Incluído'],
          ['Copiar Bolão & Bolão Recorrente', 'Não incluído', 'Incluído'],
          ['Backup no Google Drive', 'Não incluído', 'Incluído'],
          ['Widget de Tela Inicial', 'Incluído', 'Incluído'],
        ],
      },
    },
    privacidade:
      'Seus jogos, estratégias e histórico de apostas ficam no seu celular (ou no Google Drive da sua própria conta, se você ativar o backup Premium) e não são enviados para servidores do desenvolvedor. A exceção são os dados de um bolão que você decide compartilhar por link de convite, que chegam à página do convite hospedada pelo desenvolvedor quando o link é aberto no navegador.',
    faq: [
      {
        pergunta: 'O app garante ganhos na loteria?',
        resposta:
          'Não. O LottoExpert é uma ferramenta de organização matemática e análise estatística para entretenimento. As loterias são jogos de azar — nenhuma ferramenta pode garantir resultados, nem mesmo o Fechamento com garantia (que garante pontuação condicionada, não o prêmio máximo).',
      },
      {
        pergunta: 'Meus jogos ficam seguros no app?',
        resposta:
          'Sim. Tickets, bolões e histórico de apostas ficam no seu celular (ou na sua própria conta do Google Drive, se você ativar o backup Premium). O app não envia esses dados para servidores do desenvolvedor, com uma exceção: quando você compartilha um bolão por link de convite e o link é aberto no navegador, o nome do bolão, a loteria, o concurso, o custo, as cotas e as dezenas dos jogos chegam ao servidor da página do convite. O link não contém nomes de participantes.',
      },
      {
        pergunta: 'Posso usar o app sem internet?',
        resposta:
          'Sim, para a maioria das funcionalidades. Consulta de jogos salvos, geração de fechamentos e backtesting funcionam offline. A sincronização de novos sorteios e o backup no Drive requerem conexão.',
      },
      {
        pergunta: 'O app funciona no iPhone?',
        resposta: 'Não. O LottoExpert é exclusivo para Android (Android 8.0 ou superior).',
      },
      {
        pergunta: 'O plano vitalício é realmente para sempre?',
        resposta:
          'Sim. É uma compra única sem renovação automática. Após a compra, o acesso Premium é permanente naquele dispositivo (e em qualquer dispositivo associado à mesma conta Google Play, conforme política do Google).',
      },
    ],
    aviso:
      'O LottoExpert é uma ferramenta de análise estatística e entretenimento. Não realiza apostas, não garante ganhos e não tem vínculo com a Caixa Econômica Federal. As análises são baseadas em dados históricos. Jogue com responsabilidade.',
  },
  en: {
    meta: {
      title: 'LottoExpert: Lotteries & Sweepstakes — GHF Software',
      description: 'Ticket scanner, wheels, sweepstakes and official Caixa lottery results.',
    },
    resumo: {
      tag: 'Statistics & OCR',
      descricao:
        'Statistical engineering for lotteries featuring an offline combinatorial engine, OCR ticket scanner and sweepstakes management.',
      curta: 'Mathematical analysis and offline lotto wheels.',
    },
    hero: {
      titulo: 'LottoExpert: Lotteries & Sweepstakes',
      lead: 'Ticket scanner, wheels, sweepstakes and official Caixa lottery results. With advanced statistical analysis, automatic result checking and processing on your own phone, you stay in full control of your bets — from the game to the result.',
      meta: 'Free, with an optional Premium plan · Android 8.0 or later',
      alt: 'LottoExpert home screen: the Caixa lotteries, each with the next draw date and its prize estimate (app interface in Portuguese).',
    },
    funcionalidades: [
      {
        titulo: 'Wheeling with a mathematical guarantee',
        descricao:
          'Mathematically proven matrices for the 8 number-based modalities: Lotofácil, Mega-Sena, Quina, Lotomania, Timemania, Dupla Sena, Dia de Sorte and +Milionária. If X of your numbers are drawn, at least one ticket scores at least Y points. The guarantee is about points, not profit.',
        etiqueta: { texto: 'Premium', pro: true },
        imagem: 'fechamento',
        alt: 'LottoExpert Lotofácil wheeling screen: the explanation of the points guarantee and the matrices to choose from, each showing the number of numbers, the guaranteed points, the number of tickets and the cost (app interface in Portuguese).',
      },
      {
        titulo: 'Sweepstake generator',
        descricao:
          'Organize betting groups, import tickets from a direct link, share the professional PDF with participants and set up automatic renewal for the next draw (Premium). The free plan includes 1 active sweepstake with up to 10 participants.',
        imagem: 'bolao',
        alt: 'LottoExpert screen of a sealed sweepstake: share value, shares collected, share button, recurring sweepstake option and the participant list with payment status (app interface in Portuguese).',
      },
      {
        titulo: 'Ticket scanner',
        descricao:
          'Point the camera and check your tickets on the spot. The app reads the numbers and draws and calculates your prizes automatically, all on your phone, without sending any photo to a server. Free for Mega-Sena and Lotofácil; for the other 7 lotteries, exclusive to Premium. Checking does not require saving; to save the scanned games, the free version\'s limit of 10 saved games per lottery applies.',
        imagem: 'scanner',
        alt: 'LottoExpert scanner on Lotofácil: the camera frames a 15-number game, with the notice of 1 game captured and the Ver Resultados button (app interface in Portuguese).',
      },
      {
        titulo: 'Sweepstake settlement',
        descricao:
          'After the draw, organizers generate an image with the sweepstake result and an informational prize split per participant. Names can be hidden.',
        imagem: 'prestacao',
        alt: 'Settlement of a Mega-Sena sweepstake in LottoExpert: the result with no prize, the amount per share, the list of participants with their shares and amounts, the option to show names and the Prestar contas button (app interface in Portuguese).',
      },
    ],
    todas: [
      {
        titulo: 'Following your games',
        itens: [
          {
            nome: 'Repeat entries (Teimosinha)',
            descricao:
              'Register the same ticket across several consecutive draws and follow the result check for each one. On the free plan, one draw at a time; on Premium, up to 12 at once.',
          },
          {
            nome: 'Ticket checking',
            descricao:
              'Link each ticket to a draw. The app already checks your tickets on its own, on the free version too. On Premium, after each draw a notification arrives for each lottery with the matched numbers and the prize amount of your entries, without having to open the app.',
          },
          {
            nome: 'Official results',
            descricao:
              'Mega-Sena, Lotofácil, Quina, Lotomania, Timemania, Dupla Sena, Dia de Sorte, +Milionária and Super Sete, synced automatically after each draw, with a home screen widget.',
          },
        ],
      },
      {
        titulo: 'Performance and data',
        itens: [
          {
            nome: 'My Performance',
            descricao:
              'How much you spent and received: monthly evolution and performance by lottery, including your sweepstakes — it grows with each draw you record. The free plan shows a blurred sample.',
            etiqueta: { texto: 'Premium', pro: true },
          },
          {
            nome: 'Google Drive backup',
            descricao:
              "Manual and automatic daily backups to the app's hidden folder in your Google Drive. Restoring never overwrites existing tickets or sweepstakes.",
            etiqueta: { texto: 'Premium', pro: true },
          },
        ],
      },
    ],
    prova: [
      {
        titulo: 'Works offline',
        texto:
          'Browse saved tickets and generate matrices even without internet. Results stay stored on the device after syncing.',
      },
      {
        titulo: 'Reading on the device',
        texto: 'In the scanner, all analysis happens on the device and no image is sent to any server.',
      },
      {
        titulo: 'No ads',
        texto: 'A clean experience focused on what matters: your analysis. No ads on any plan.',
      },
    ],
    planos: {
      tipo: 'niveis',
      lead: 'Flexible plans to fit your betting style. Cancel anytime. Available for purchase in-app: the price of each plan is the one displayed on Google Play at the time of purchase.',
      niveis: [
        { nome: 'Monthly', descricao: 'Monthly subscription. Full access. Cancel anytime.' },
        {
          nome: 'Annual',
          descricao: 'Annual subscription. Full access for a whole year.',
          destaque: true,
        },
        {
          nome: 'Lifetime',
          descricao: 'Pay once. Use forever. No automatic renewal.',
        },
      ],
      nota: {
        texto:
          'LottoExpert is intended for users over 18 years of age, given the nature of the content (lotteries and gambling regulated by Brazilian legislation).',
        selo: '18',
        termos: 'lottoexpert-terms.html',
      },
      comparacao: {
        colRecurso: 'Feature',
        colGratis: 'Free',
        colPago: 'Premium',
        colPagoSub: 'Monthly · Annual · Lifetime',
        principais: [0, 1, 2, 3, 4, 5, 6, 15, 19],
        linhas: [
          ['Basic Lotteries (Mega-Sena/Lotofácil)', 'Included', 'Included'],
          ['Generator for all lotteries (9 modalities)', 'Not included', 'Included'],
          ['Wheeling with guarantee (8 modalities)', 'Not included', 'Included'],
          ['Ticket Scanner (OCR)', 'Free for Mega-Sena and Lotofácil', 'All 9 lotteries'],
          ['Ticket Checking', 'Automatic', 'Automatic'],
          ['Draw Summary by Notification', 'Not included', 'Included'],
          ['My Performance (Spending, Prizes and Evolution)', 'Blurred sample', 'Full Analysis'],
          ['Saved Strategies (Presets)', '1 Preset', 'Unlimited'],
          ['Smart Alerts (Threshold & Numbers)', 'Not included', 'Included'],
          ['Historical Backtesting', 'Not included', 'Included'],
          ['Advanced Filters in Generator', 'Not included', 'Included'],
          ['Saved Games (Wallet)', 'Up to 10 per lottery', 'Unlimited'],
          ['Draw-Based Tickets', 'Up to 5 per draw', 'Unlimited'],
          ['Repeat entries (Teimosinha)', '1 draw at a time', 'Up to 12 draws'],
          ['Clean PDF (No watermark)', 'Not included', 'Included'],
          ['Simultaneous Sweepstakes', '1 Active', 'Unlimited'],
          ['Participants per Sweepstake', 'Up to 10', 'Unlimited'],
          ['Share Invite Link', 'Included', 'Included'],
          ['Copy Sweepstake & Recurrent Sweepstakes', 'Not included', 'Included'],
          ['Google Drive Backup', 'Not included', 'Included'],
          ['Home Screen Widget', 'Included', 'Included'],
        ],
      },
    },
    privacidade:
      'Your tickets, strategies and bet history stay on your phone (or in your own Google Drive account, if you turn on Premium backup) and are not sent to the developer\'s servers. The exception is the data of a sweepstake you choose to share by invite link, which reaches the invite page hosted by the developer when the link is opened in a browser.',
    faq: [
      {
        pergunta: 'Does the app guarantee gains?',
        resposta:
          'No. LottoExpert is a mathematical organization and statistical analysis tool for entertainment. Lotteries are games of chance: no tool can guarantee results, not even the guaranteed wheeling (which guarantees a conditional score, not the top prize).',
      },
      {
        pergunta: 'Are my tickets safe in the app?',
        resposta:
          'Yes. Tickets, sweepstakes and bet history stay on your phone (or in your own Google Drive account, if you turn on Premium backup). The app does not send this data to the developer\'s servers, with one exception: when you share a sweepstake by invite link and the link is opened in a browser, the sweepstake name, the lottery, the draw, the cost, the shares and the numbers of the games reach the server of the invite page. The link does not contain participants\' names.',
      },
      {
        pergunta: 'Can I use the app without internet?',
        resposta:
          'Yes, for most features. Browsing saved tickets, generating wheels and backtesting work offline. Syncing new draws and the Drive backup require a connection.',
      },
      {
        pergunta: 'Does the app work on iPhone?',
        resposta: 'No. LottoExpert is Android-only (Android 8.0 or later).',
      },
      {
        pergunta: 'Is the lifetime plan really forever?',
        resposta:
          "Yes. It is a one-time purchase with no automatic renewal. After purchase, Premium access is permanent on that device (and on any device linked to the same Google Play account, according to Google's policy).",
      },
    ],
    aviso:
      'LottoExpert is a statistical analysis and entertainment tool. It does not place bets, does not guarantee gains, and is not affiliated with Caixa Econômica Federal. The analyses are based on historical data. Play responsibly.',
  },
} satisfies Record<Idioma, ConteudoApp>;
