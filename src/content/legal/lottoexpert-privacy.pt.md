---
lastUpdated: "2027-01-01"
origemCommit: "3a499cb63d882fcd8593b733a049c7fd43ec0920"
---
# Política de Privacidade — LottoExpert

**Última atualização:** 1 de Janeiro de 2027

Esta Política de Privacidade descreve como o aplicativo **LottoExpert** coleta, usa e protege suas informações. Nosso compromisso fundamental é com a **privacidade** e a segurança dos dados dos usuários.

O LottoExpert é desenvolvido e mantido pela **GHF Software**, responsável pelo tratamento dos dados descrito nesta política. Contato: **support@ghfsoftware.com**.

---

## 1. Princípio Geral: Privacidade por Padrão

O LottoExpert é um aplicativo **Privacy-First**. Todo processamento de dados — geração de jogos, análise estatística, conferência de bilhetes, cálculo de desempenho financeiro e armazenamento do histórico — ocorre **exclusivamente no seu dispositivo**. Nenhuma informação pessoal, estratégia de aposta ou jogo criado por você é enviada aos servidores do desenvolvedor para o funcionamento do app.

As exceções, todas descritas em detalhe adiante, são: as **métricas de uso pseudônimas** do serviço de análise, que podem ser desativadas dentro do app (Seção 4.7); os **relatórios técnicos de falha** (Seção 4.6); o **backup opcional no seu próprio Google Drive**, que só funciona mediante autorização explícita e ao qual o desenvolvedor não tem acesso (Seção 4.9); os dados de um **bolão que você decide compartilhar por link de convite**, que chegam à página do convite hospedada pelo desenvolvedor quando o link é aberto no navegador (Seção 4.8); e as **notificações de assinatura e de compra** que a Google Play envia ao servidor do desenvolvedor quando você assina, compra, cancela, é reembolsado ou contesta uma cobrança. Nessas notificações, o seu aparelho não participa e o aplicativo não envia nada (Seção 4.10).

Para obter os resultados oficiais dos sorteios, o app comunica com servidores próprios do desenvolvedor hospedados no Google Cloud Platform (GCP) — descritos na Seção 4.1. Essas requisições não contêm dados pessoais nem dados dos seus jogos; como em qualquer conexão à internet, o endereço IP do aparelho e metadados técnicos da conexão chegam à infraestrutura que atende a requisição.

---

## 2. Dados que o App NÃO Coleta

O LottoExpert **não coleta, não transmite e não armazena** em servidores remotos:

- Suas dezenas selecionadas ou estratégias de jogo (exceto as dezenas de um bolão que você compartilha por link de convite — ver nota abaixo)
- Jogos criados ou salvos por você
- Seu histórico de apostas (quais jogos, em quais concursos, com quais dezenas)
- Dados de identificação pessoal (e-mail, telefone, CPF)
- Imagens capturadas pela câmera
- Dados de localização

**Nota sobre valores de prêmio:** o aplicativo conta com um serviço de análise de uso (Firebase Analytics, Seção 4.7) que registra, de forma **pseudônima e por evento**, valores monetários agregados de prêmio apurado — por exemplo, o total apurado numa conferência automática ou no relatório mensal. Esses valores não vêm acompanhados de dezenas, de identificação pessoal nem do valor apostado, e servem para medir se os recursos de conferência entregam resultado. Você pode desativar essa coleta a qualquer momento em **Sobre → Notificações → Privacidade** (Seção 4.7).

**Nota sobre nomes em Bolões:** Os nomes de participantes inseridos no módulo "Meus Bolões" são armazenados exclusivamente no banco de dados local do seu dispositivo e nunca são enviados para nossos servidores. O link de convite não contém nomes. Esses nomes só deixam o aparelho se e quando você optar explicitamente por compartilhar a imagem de prestação de contas do bolão, exportar um PDF ou ativar o backup no Google Drive (ver Seções 4.8 e 4.9).

**Nota sobre o link de convite de bolão:** quando você compartilha um bolão por link de convite, o endereço carrega o nome do bolão, a loteria, o concurso, o custo, as cotas e as dezenas dos jogos do bolão. Quem abre esse link no navegador é levado a uma página do convite hospedada pelo desenvolvedor, e esses dados chegam ao servidor dessa página como parte do endereço solicitado (Seção 4.8).

**Nota sobre o Backup no Google Drive (Premium):** Caso você ative explicitamente esse recurso opcional, uma cópia dos seus jogos salvos, bolões (incluindo nomes de participantes) e preferências é enviada para uma pasta oculta e privada do **seu próprio Google Drive**, controlada por você. Mesmo nesse caso, **o desenvolvedor não coleta, não recebe e não tem acesso** a esses dados — eles permanecem sob seu controle na sua conta Google. Detalhes na Seção 4.9.

---

## 3. Dados Tratados Localmente no Dispositivo

Os seguintes dados são armazenados no banco de dados privado do app (Room Database, SQLite), acessível apenas pelo próprio aplicativo:

- **Histórico de sorteios:** Resultados das loterias obtidos da nossa infraestrutura de dados (GCP), salvos para consulta offline.
- **Jogos salvos:** Tickets gerados pelo algoritmo ou criados manualmente pelo usuário.
- **Bolões:** Dados de grupos criados pelo usuário, incluindo nomes de participantes, vinculação de cotas e a apuração do bolão (prêmio total e faixa atingida).
- **Participações por concurso:** O vínculo entre um jogo salvo e o concurso em que ele foi apostado, com o custo registrado no momento da aposta e, após o sorteio, os acertos e o prêmio apurado. É a base do dashboard "Meu desempenho" e do relatório mensal — todo o cálculo financeiro é feito no dispositivo.
- **Dezenas monitoradas e estratégias salvas:** Dezenas escolhidas para os alertas inteligentes e as configurações de geração salvas pelo usuário.
- **Preferências de filtros:** Configurações locais de uso da interface.

O usuário tem total controle sobre esses dados e pode **excluí-los manualmente** a qualquer momento através das opções de "Limpar" ou "Remover" dentro do aplicativo. Ao **desinstalar o aplicativo**, todos esses dados locais são removidos permanentemente do dispositivo.

---

## 4. Comunicação com Serviços Externos

Para o funcionamento do app, comunicamos com os seguintes serviços externos:

### 4.1 Infraestrutura de Dados do Desenvolvedor (Google Cloud Platform)

- **Finalidade:** Fornecer os resultados oficiais dos sorteios das loterias brasileiras ao aplicativo.
- **Funcionamento:** Os resultados são coletados periodicamente da API pública da Caixa Econômica Federal por um processo automatizado do desenvolvedor e armazenados em um banco de dados privado hospedado no Google Cloud Platform (GCP). O aplicativo consulta esse banco de dados para sincronizar os resultados — sem chamar a API da Caixa diretamente.
- **Dados enviados pelo app:** Nenhum dado pessoal ou de jogo. A requisição inclui apenas o nome da loteria e, opcionalmente, o número do concurso ou o intervalo de concursos solicitado. Adicionalmente, um token de atestação do Firebase App Check é enviado para autenticar que a requisição parte de uma instalação legítima do aplicativo (ver Seção 4.2).
- **Dados armazenados no servidor:** Apenas os resultados públicos dos sorteios. Nenhum dado do usuário é gravado em banco de dados do desenvolvedor. Como em qualquer serviço na internet, os registros técnicos de acesso (logs) da infraestrutura podem conter o endereço IP e o horário da requisição, e seguem a política de retenção padrão do Google Cloud Logging.
- **Frequência:** A coleta dos resultados na fonte oficial é feita de hora em hora pelo processo automatizado do desenvolvedor (aproximadamente das 08:30 às 23:30 BRT), para cobrir os atrasos imprevisíveis na publicação oficial. Já o **aplicativo** consulta a infraestrutura em quatro janelas diárias (aproximadamente 08:30, 12:30, 22:30 e 23:35 BRT, com dispersão aleatória por dispositivo), quando o aplicativo é aberto e quando o usuário pede uma atualização manual.
- **Provedor de infraestrutura:** Google Cloud Platform. Sujeito à [Política de Privacidade do Google](https://policies.google.com/privacy).

### 4.2 Firebase App Check (Google)

- **Finalidade:** Garantir que apenas instalações legítimas do LottoExpert possam acessar a infraestrutura de dados do desenvolvedor (Seção 4.1), protegendo contra uso abusivo da API por aplicações não autorizadas.
- **Funcionamento:** O App Check utiliza o **Google Play Integrity** para gerar um token de atestação que confirma a integridade do dispositivo e da instalação do app. Esse token é enviado junto com cada requisição de sincronização. O token não contém dados pessoais, não identifica o usuário individualmente e não é armazenado pelo desenvolvedor.
- **Dados processados pelo Google:** A avaliação de integridade do dispositivo é realizada pelo Google Play Integrity. O LottoExpert não tem acesso ao conteúdo do token — apenas à confirmação de que ele é válido.
- **Política do Google:** Sujeita à [Política de Privacidade do Google](https://policies.google.com/privacy) e aos [Termos do Google Play Integrity](https://developer.android.com/google/play/integrity).

### 4.3 Google Play Billing

- **Finalidade:** Processar compras e assinaturas in-app para desbloqueio de recursos Premium. O app oferece três modalidades: assinatura mensal, assinatura anual e compra única vitalícia.
- **Dados tratados pelo Google:** Dados de pagamento e histórico de compras gerenciados exclusivamente pelo Google Play. O LottoExpert recebe a confirmação criptografada da transação para liberar os recursos Premium e os dados descritos nas Seções 4.7 e 4.10 — sem acesso a dados de cartão, métodos de pagamento ou informações financeiras do usuário.
- **Notificações de status da assinatura:** O Google Play envia à infraestrutura do desenvolvedor avisos automáticos sobre mudanças de estado da assinatura ou da compra. Esse fluxo é descrito na Seção 4.10.
- **Política do Google:** Sujeita aos [Termos de Serviço do Google Play](https://play.google.com/about/play-terms/).

### 4.4 Firebase Remote Config (Google)

- **Finalidade:** Ajustar parâmetros do aplicativo sem necessidade de atualizá-lo: os preços mínimos das apostas (lidos para exibir estimativas de custo), a desativação temporária da conferência por câmera numa loteria em caso de problema, e qual plano aparece em destaque na tela de assinatura.
- **Dados enviados:** Nenhum dado pessoal. A requisição inclui metadados técnicos do app (identificador do aplicativo e versão) e o identificador de instalação do Firebase, pseudônimo (ver Seção 4.7, "Identificador técnico").
- **Política do Google:** Sujeita à [Política de Privacidade do Google](https://policies.google.com/privacy).

### 4.5 Google Play In-App Review

- **Finalidade:** Exibir a caixa de diálogo nativa do Google Play solicitando avaliação do aplicativo após uma experiência positiva (ex.: conferência de bilhete premiado).
- **Dados tratados pelo Google:** O fluxo de avaliação é gerenciado inteiramente pelo Google Play. O LottoExpert não coleta nem visualiza o conteúdo ou a nota da avaliação enviada.
- **Política do Google:** Sujeita aos [Termos de Serviço do Google Play](https://play.google.com/about/play-terms/).

### 4.6 Firebase Crashlytics (Google)

- **Finalidade:** Detectar e registrar falhas técnicas do aplicativo para diagnóstico e correção pelo desenvolvedor.
- **Dados enviados:** Quando o app trava (crash) ou encontra um erro que ele mesmo trata (falha não fatal): o stack trace da falha, a versão do app, o modelo do dispositivo e a versão do Android, o identificador de instalação do Firebase (pseudônimo), mensagens técnicas de diagnóstico do próprio app sobre as etapas que antecederam a falha (por exemplo, a sincronização) e chaves técnicas como a loteria sincronizada, o tipo de erro e o código de resposta do servidor. **Não são enviados** nome, e-mail, dezenas, jogos, estratégias, nomes de participantes ou qualquer conteúdo digitado pelo usuário.
- **Relação com a opção de privacidade:** a opção em **Sobre → Notificações → Privacidade** desliga o Firebase Analytics (Seção 4.7). O Crashlytics continua ativo, porque os relatórios de falha são necessários para manter o aplicativo funcionando.
- **Política do Google:** Sujeita à [Política de Privacidade do Google](https://policies.google.com/privacy).

### 4.7 Firebase Analytics (Google)

- **Finalidade:** Medir o uso agregado e anônimo das funcionalidades do app para melhorar a experiência do usuário, orientar o desenvolvimento e — em forma estritamente agregada, sem identificação individual — otimizar campanhas publicitárias do próprio desenvolvedor no Google Ads. Nenhum dado individual é compartilhado com a plataforma de anúncios; o uso é restrito a métricas agregadas de conversão (ex.: quantidade total de usuários que realizaram uma compra) para calibrar públicos de anúncios de forma estatística.
- **Dados enviados:** Eventos de uso pseudônimos e agregados. Exemplos de eventos coletados:
    - *Uso das funcionalidades:* `screen_view`, `generate_matrix`, `scan_ocr`, `export_pdf`, `backtest_run`, `ticket_checked`, `trial_scan_used`, `preset_saved`, `preset_regenerated`, `contests_view_opened`, `performance_viewed`, `monthly_report_opened`, `content_shared` (apenas o tipo do conteúdo compartilhado, nunca o conteúdo), `widget_added`, `review_prompt_shown`.
    - *Bolões e loop de indicação:* `sweepstake_created`, `sweepstake_copied`, `sweepstake_shared`, `sweepstake_imported`, `sweepstake_auto_copied`, `sweepstake_checked`.
    - *Conferência e acompanhamento:* `ticket_entry_registered`, `auto_check_completed`, `manual_check_used`, `smart_alert_sent`, `monthly_report_sent`.
    - *Monetização:* `view_paywall`, `paywall_dismissed`, `select_premium_plan`, `purchase`, `premium_welcome_shown`.
    - *Ativação e onboarding:* `onboarding_started`, `onboarding_step`, `onboarding_completed`, `notification_permission_granted`, `journey_step_completed`, `journey_dismissed`, `journey_finished`, e os equivalentes `premium_journey_*`.
    - *Infraestrutura e backup:* `sync_complete`, `sync_error`, `backup_started`, `backup_completed`, `backup_failed`, `restore_completed`.
- **Valores monetários:** Alguns eventos de conferência (`auto_check_completed`, `sweepstake_checked`, `monthly_report_sent`) incluem o **valor total de prêmio apurado** naquela operação, e os eventos de compra incluem o valor pago, a moeda, o plano escolhido e o identificador da transação fornecido pelo Google Play. São valores agregados por evento e vinculados apenas ao identificador pseudônimo da instalação — **sem dezenas, sem valor apostado e sem identificação pessoal**. Servem para medir se os recursos de conferência entregam resultado real ao usuário.
- **Limites da coleta:** Os eventos de backup registram apenas metadados anônimos (ex.: quantidade total de itens e se a operação foi manual ou automática) — **nunca o conteúdo dos jogos, bolões ou preferências**. **Nenhuma dezena selecionada, nenhum jogo, nenhum nome de participante e nenhum dado pessoal identificável é transmitido.**
- **Identificador técnico:** O Firebase Analytics utiliza um `app_instance_id` pseudônimo por instalação, que não permite identificar o usuário individualmente. Esse identificador pode ser redefinido a qualquer momento desinstalando e reinstalando o aplicativo. Os serviços do Firebase (Analytics, Crashlytics, Remote Config e App Check) também usam um identificador de instalação do Firebase, igualmente pseudônimo, que permite entregar configurações e relatórios a cada instalação; ele também é redefinido ao reinstalar o aplicativo. O app também registra duas propriedades de segmentação igualmente pseudônimas: se a instalação é gratuita ou Premium e qual o tipo de plano (mensal, anual ou vitalício).
- **Como desativar:** A coleta pode ser desligada a qualquer momento em **Sobre → Notificações → Privacidade**. A escolha é persistida no dispositivo e aplicada na inicialização do aplicativo, interrompendo o envio de todos os eventos descritos acima. Essa opção não desliga os relatórios de falha do Crashlytics (Seção 4.6).
- **Advertising ID:** A coleta do Advertising ID (GAID) está **desativada** de forma explícita no código do aplicativo. O LottoExpert não exibe anúncios e não integra nenhum SDK de publicidade de terceiros.
- **Base legal (LGPD):** Legítimo interesse do desenvolvedor (Art. 7º, IX, LGPD) para melhoria do produto e otimização de campanhas próprias, com dados tratados de forma agregada e pseudônima, sem impacto desproporcional ao usuário.
- **Política do Google:** Sujeita à [Política de Privacidade do Google](https://policies.google.com/privacy).

### 4.8 Links de Convite e Prestação de Contas (Bolões)

- **Finalidade:** Compartilhamento de dados de bolões entre usuários via link de convite ou imagem de prestação de contas.
- **Funcionamento:** O app gera um link de convite que contém, no próprio endereço, os dados do bolão codificados via GZIP e Base64: nome do bolão, loteria, concurso, custo, cotas e as dezenas dos jogos. O link **não** contém nomes de participantes. Num aparelho com o LottoExpert instalado, o link costuma abrir o convite direto no app. Quando é aberto no navegador, o link leva a uma página do convite hospedada pelo desenvolvedor em `ghfsoftware.com`; nesse caso, os dados do bolão contidos no endereço chegam ao servidor dessa página e podem constar nos seus registros técnicos de acesso.
- **Privacidade:** O desenvolvedor não usa os dados que chegam pela página do convite, não os grava em banco de dados e não os associa a nenhuma pessoa. Como os dados estão contidos no próprio link, a segurança do compartilhamento depende da cautela do usuário ao enviar o link ou a imagem para terceiros.
- **Prestação de contas:** Após o sorteio, o organizador pode gerar uma imagem com o resultado do bolão e a divisão do prêmio entre os participantes. A imagem é gerada no próprio dispositivo e enviada pelo menu de compartilhamento do Android ao destino que o usuário escolher, sem passar por servidores do desenvolvedor. Os nomes dos participantes aparecem na imagem por padrão; o organizador pode desligá-los antes do envio, e nesse caso a imagem traz apenas "Participante 1", "Participante 2" e assim por diante.

### 4.9 Backup no Google Drive (Google) — Recurso Premium Opcional

- **Finalidade:** Permitir que o usuário Premium salve e restaure seus próprios dados do aplicativo (jogos salvos, bolões e preferências) na **sua conta pessoal do Google Drive**, para recuperação em caso de troca ou perda do dispositivo.
- **Natureza opcional:** O recurso é **desativado por padrão** e só entra em funcionamento quando o usuário **autoriza explicitamente** o acesso ao Drive por meio da tela de consentimento OAuth do Google. Nenhum dado é enviado ao Drive antes dessa autorização.
- **Dados enviados:** Uma cópia dos seus **jogos salvos**, **bolões** (incluindo nomes de participantes e cotas), **participações por concurso** (o vínculo jogo–concurso, com o custo registrado e o prêmio apurado), **dezenas monitoradas**, **estratégias de geração salvas** e **preferências de uso** do app, serializada em formato JSON e comprimida (GZIP).
- **Onde são armazenados:** Exclusivamente na pasta oculta e privada de aplicativo (`appDataFolder`) do **Google Drive do próprio usuário**. Essa pasta é isolada: só é acessível por este aplicativo, não aparece na lista normal de arquivos do Drive do usuário, e **não é visível nem acessível a outros aplicativos ou a outros usuários**.
- **Acesso do desenvolvedor:** **Nenhum.** Os dados trafegam diretamente entre o seu dispositivo e a sua conta Google. O desenvolvedor **não recebe, não armazena e não tem qualquer acesso** ao conteúdo do backup. O aplicativo utiliza apenas o escopo `https://www.googleapis.com/auth/drive.appdata`, que **restringe o acesso unicamente à pasta de dados do próprio app** — o app não pode ler nem modificar nenhum outro arquivo do seu Drive.
- **Backup automático:** Se ativado pelo usuário, o app pode realizar backups periódicos em segundo plano, reutilizando a autorização já concedida. O usuário pode desativar o backup automático a qualquer momento nas configurações do recurso.
- **Restauração:** Ao restaurar um backup num aparelho que já tem dados, os jogos e bolões existentes são preservados e os do backup que ainda não estão no aparelho são acrescentados — a restauração não sobrescreve jogos nem bolões já existentes. Se a coleta de métricas de uso (Seção 4.7) estiver desativada no backup, ela é desativada também no aparelho; a restauração nunca reativa essa coleta.
- **Como revogar e excluir:** O usuário pode revogar o acesso do app ao Drive a qualquer momento em [myaccount.google.com/connections](https://myaccount.google.com/connections) (Segurança → Acesso de terceiros). Os dados do backup podem ser excluídos gerenciando os dados de aplicativos ocultos nas configurações do Google Drive. Desinstalar o aplicativo **não** apaga o backup: ele permanece na sua conta Google, justamente para permitir a restauração num novo aparelho ou após reinstalar o app.
- **Política do Google:** Sujeita à [Política de Privacidade do Google](https://policies.google.com/privacy) e aos [Termos de Serviço do Google Drive](https://www.google.com/drive/terms-of-service/).

### 4.10 Notificações de Assinatura e de Compra da Google Play (RTDN)

- **Finalidade:** Medir, de forma agregada, a duração média e a taxa de cancelamento das assinaturas Premium, a quantidade de compras únicas (plano Vitalício) e a de compras anuladas, reembolsadas ou contestadas, para orientar decisões de produto e de preço.
- **Funcionamento:** A Google Play envia uma notificação automática a um serviço do desenvolvedor hospedado no Google Cloud Platform quando o estado de uma assinatura muda (compra, renovação, cancelamento, período de carência, suspensão, expiração), quando uma compra única é feita ou cancelada, quando uma compra é anulada ou reembolsada e quando uma cobrança é contestada (chargeback). **Esse fluxo ocorre entre a Google Play e o servidor: o aplicativo instalado no seu aparelho não participa e não envia nada.**
- **Dados recebidos:** O identificador do aplicativo, a categoria da notificação (assinatura, compra única, compra anulada, contestação de cobrança ou teste), o tipo de evento e o seu código, o momento em que ocorreu, a versão do formato, o identificador da compra gerado pela Google e, quando informado, o produto comprado (o plano). Nas compras anuladas, também o tipo de reembolso, o tipo de produto e o número do pedido na Google Play. Nas contestações de cobrança, em vez do identificador da compra e do produto, o número do pedido, o motivo e um código do pedido de reembolso. **Não são recebidos nome, e-mail nem dados de pagamento.**
- **Armazenamento:** A notificação original, com o identificador da compra e, nas compras anuladas e nas contestações, o número do pedido, fica na fila de mensagens do Google Cloud (Pub/Sub) por até cerca de 24 horas. No registro técnico (log), o identificador da compra é substituído por um **código (hash)** que não permite recuperar o original, e o número do pedido não é gravado. De uma contestação de cobrança ou de uma notificação de tipo desconhecido, o registro guarda o identificador do aplicativo, o momento e os nomes dos campos recebidos, sem o conteúdo dos demais campos. Os registros ficam no Google Cloud Logging pelo prazo padrão, hoje de 30 dias, e depois são descartados. Não há banco de dados, cruzamento com dados do aplicativo nem ação automatizada sobre a conta do usuário.
- **Base legal (LGPD):** Legítimo interesse do desenvolvedor (Art. 7º, IX) para gestão e sustentabilidade do serviço, com o identificador da compra pseudonimizado nos registros.
- **Política do Google:** Sujeita à [Política de Privacidade do Google](https://policies.google.com/privacy) e aos [Termos de Serviço do Google Play](https://play.google.com/about/play-terms/).

---

## 5. Permissões Solicitadas

| Permissão | Motivo |
|---|---|
| `INTERNET` | Sincronizar resultados dos sorteios com a infraestrutura de dados do desenvolvedor (GCP), processar compras e assinaturas via Google Play, e comunicar com serviços Firebase. |
| `BILLING` | Validar e processar compras únicas e assinaturas de recursos Premium via Google Play Store. |
| `CAMERA` | Escanear bilhetes físicos para conferência automática de dezenas (funcionalidade OCR). A câmera só é ativada quando o usuário abre explicitamente a tela de escaneamento. Nenhuma imagem é armazenada ou transmitida. |
| `POST_NOTIFICATIONS` | Exibir alertas de resultados, prêmios acumulados, lembretes de sorteio e, para assinantes Premium, o resumo da conferência automática dos seus jogos, os alertas de dezenas monitoradas e o relatório mensal de desempenho (requer permissão explícita no Android 13+). A permissão é solicitada durante o onboarding, com explicação prévia sobre o que será notificado. O usuário pode gerenciar ou revogar cada tipo de notificação individualmente nas configurações do Android ou dentro do próprio app (Sobre → Notificações). |
| `RECEIVE_BOOT_COMPLETED` | Reagendar automaticamente os alarmes de sincronização e lembretes após reinicialização do dispositivo, garantindo que as notificações continuem funcionando sem necessidade de abrir o app. |

---

## 6. Processamento de Imagens (OCR)

A funcionalidade "Conferir Bilhete" utiliza a câmera do dispositivo e o **ML Kit Text Recognition** (Google) para identificar dezenas em um bilhete físico fotografado. No caso da Lotomania, cuja cartela usa uma fonte não reconhecida pelo ML Kit, o app emprega um leitor próprio desenvolvido pelo desenvolvedor — que também opera **inteiramente no dispositivo**.

- O processamento OCR ocorre **inteiramente no dispositivo** — tanto o ML Kit quanto o leitor próprio operam offline, sem enviar imagens para servidores do Google ou do desenvolvedor.
- As imagens capturadas **não são salvas** em nenhum local (galeria, cache ou banco de dados).
- Apenas as dezenas identificadas no texto são utilizadas, descartando a imagem imediatamente após o processamento.

---

## 7. Público-Alvo e Restrição de Idade

O LottoExpert é destinado a usuários **maiores de 18 anos**, dada a natureza do conteúdo (loterias e jogos de azar regulamentados pela legislação brasileira). Não coletamos intencionalmente informações de menores de idade. Caso identifique uso indevido por menor, entre em contato pelo e-mail **support@ghfsoftware.com** ou pelo canal de suporte na Google Play Store.

---

## 8. Segurança dos Dados

- Todo dado armazenado localmente fica no diretório privado do app, protegido pelo sandbox do Android.
- As requisições à infraestrutura do desenvolvedor (GCP) são autenticadas via Firebase App Check e transmitidas exclusivamente via HTTPS.
- O bucket de dados no GCP possui acesso público bloqueado — somente o serviço de sincronização do desenvolvedor pode gravar, e somente o serviço de leitura autenticado por App Check pode servir dados ao app.
- Utilizamos Firebase Analytics exclusivamente com eventos pseudônimos e agregados para fins de melhoria do produto, sem coleta de Advertising ID e sem identificadores pessoais (ver seção 4.7), com opção de desativação dentro do app.
- As notificações de assinatura e de compra recebidas da Google Play (Seção 4.10) têm o identificador da compra convertido em hash antes do registro em log, com retenção padrão de 30 dias; a mensagem original fica na fila por até cerca de 24 horas.
- O backup opcional no Google Drive (Seção 4.9) trafega via HTTPS diretamente entre o dispositivo do usuário e a sua própria conta Google, utilizando o escopo restrito `drive.appdata`, sem intermediação nem acesso do desenvolvedor.
- Não utilizamos SDKs de publicidade ou rastreadores de comportamento para fins comerciais.

---

## 9. Lei Geral de Proteção de Dados (LGPD)

O LottoExpert respeita integralmente a **Lei nº 13.709/2018 (LGPD)**. Esta seção descreve as bases legais utilizadas para cada tratamento de dados e os direitos garantidos ao titular.

### 9.1 Bases Legais

| Tratamento | Base Legal (LGPD) |
| :--- | :--- |
| Sincronização de resultados dos sorteios (GCP) | Execução de contrato / legítimo interesse — Art. 7º, V e IX |
| Firebase App Check (atestação de integridade) | Legítimo interesse — proteção contra uso abusivo da infraestrutura — Art. 7º, IX |
| Google Play Billing (compras e assinaturas) | Execução de contrato — Art. 7º, V |
| Firebase Crashlytics (diagnóstico de falhas) | Legítimo interesse — manutenção e melhoria do serviço — Art. 7º, IX |
| Página do convite de bolão (dados do link aberto no navegador) | Legítimo interesse — exibir o convite a quem recebeu o link — Art. 7º, IX |
| Firebase Analytics (uso agregado do app) | Legítimo interesse — melhoria do produto e otimização de campanhas próprias — Art. 7º, IX |
| Firebase Remote Config (preços de apostas e parâmetros do app) | Legítimo interesse — Art. 7º, IX |
| Notificações de assinatura e de compra da Google Play — RTDN (Seção 4.10) | Legítimo interesse — gestão e sustentabilidade do serviço, com dados pseudonimizados — Art. 7º, IX |
| Backup no Google Drive do usuário (Premium, opcional) | Consentimento — Art. 7º, I (autorização OAuth explícita, revogável a qualquer momento) |
| Dados locais (jogos, bolões, preferências) | Execução de contrato / consentimento implícito pelo uso — Art. 7º, V |

### 9.2 Direitos do Titular

Como titular de dados, você tem os seguintes direitos garantidos pela LGPD (Art. 18):

- **Confirmação e acesso:** confirmar se seus dados são tratados e acessá-los.
- **Correção:** solicitar a correção de dados incompletos, inexatos ou desatualizados.
- **Eliminação:** solicitar a exclusão dos dados tratados com base em consentimento.
- **Portabilidade:** solicitar a portabilidade dos dados a outro fornecedor de serviço.
- **Informação:** ser informado sobre as entidades com as quais seus dados são compartilhados.
- **Revogação do consentimento:** revogar o consentimento a qualquer momento.
- **Oposição:** opor-se ao tratamento realizado com base em legítimo interesse, quando este causar impacto desproporcional.

**Como exercer seus direitos:** entre em contato pelo e-mail **support@ghfsoftware.com** ou pelo canal oficial de suporte na página do aplicativo na Google Play Store. Responderemos em até 15 dias úteis.

**Dado local:** para eliminar dados armazenados no dispositivo (jogos salvos, bolões, preferências), utilize as opções de exclusão dentro do próprio app ou desinstale o aplicativo.

### 9.3 Transferência Internacional de Dados

Os serviços Firebase (Analytics, Crashlytics, App Check, Remote Config), Google Cloud Platform e Google Drive (backup opcional na conta do usuário) são operados pelo Google, com servidores localizados fora do Brasil. Essas transferências são realizadas com base nas cláusulas contratuais padrão do Google, que fornecem garantias equivalentes às exigidas pela LGPD (Art. 33, II). Consulte a [Política de Privacidade do Google](https://policies.google.com/privacy) para detalhes.

---

## 10. Alterações nesta Política

Podemos atualizar esta Política de Privacidade ocasionalmente para refletir novas funcionalidades ou exigências legais. A data de "Última atualização" no topo deste documento indica quando a versão atual entrou em vigor. Recomendamos revisar este documento periodicamente.

---

## 11. Contato

Para dúvidas, solicitações ou relatos sobre privacidade e tratamento de dados, entre em contato com a **GHF Software** pelo e-mail **support@ghfsoftware.com** ou através do canal oficial de suporte na **Google Play Store**, na página do aplicativo LottoExpert.

---

*LottoExpert — Sua sorte, processada com engenharia e privacidade.*
