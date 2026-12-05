# -- coding: utf-8 --
"""Informática · Navegadores, ferramentas de busca e correio eletrônico — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "INFO-07"

MATERIAL = material(
    "info-navegadores-02", "INFO", TOPIC, "aprofundado",
    "Navegadores, busca e correio eletrônico", "Informática · Redes e internet",
    "informatica_navegadores_aprofundado", "Informatica_Navegadores_Email_APROFUNDADO.pdf",
    "Informática  ·  Redes e internet",
    ["Navegadores, busca", "e correio eletrônico"],
    ["Recursos dos navegadores, navegação privativa, cookies e atalhos; operadores de busca;",
     "e-mail, protocolos e campos, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Navegadores", "abas, histórico, favoritos, cache, cookies e extensões"),
     ("02", "Navegação privativa", "o que ela protege e o que não protege"),
     ("03", "Atalhos", "os comandos comuns a Chrome, Edge e Firefox"),
     ("04", "Ferramentas de busca", "operadores do Google e como funcionam os buscadores"),
     ("05", "Correio eletrônico", "SMTP, POP3, IMAP, webmail, Cc, Cco, responder e encaminhar"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Ferramentas e aplicativos de navegação, de correio eletrônico e de busca — Informática",
    "Base: Ajuda do Google Chrome, Microsoft Edge e Mozilla Firefox; Ajuda da Pesquisa Google; RFCs 5321, 1939 e 9051.", 120)

THEORY = [
    exam("Como estudar este material",
         "Três blocos que o Cebraspe adora: (1) **navegação anônima**, que protege menos do que o candidato imagina; (2) **Cc x Cco** e "
         "**responder x encaminhar**; (3) **POP3 x IMAP**. Os operadores de busca do Google aparecem em itens práticos (“a pesquisa "
         "site:gov.br retorna apenas...”)."),

    h2("1. Navegadores"),
    p("O **navegador** (browser) é o cliente da web: **Google Chrome**, **Microsoft Edge** (sucessor do Internet Explorer, hoje baseado no motor "
      "Chromium), **Mozilla Firefox** (livre) e **Safari** (Apple). Recursos comuns:"),
    tb(["Recurso", "O que é"], [0.24, 0.76], [
        ("**Abas** (guias)", "Várias páginas na mesma janela"),
        ("**Histórico**", "Lista das páginas visitadas"),
        ("**Favoritos** (marcadores)", "Endereços salvos pelo usuário"),
        ("**Cache**", "Cópias locais de páginas e imagens, para carregar mais rápido"),
        ("**Cookies**", "Pequenos arquivos de **texto** gravados pelo site no navegador: guardam preferências, login, carrinho de compras e "
         "também servem para **rastreamento**. Não são programas e não executam código"),
        ("**Extensões** (complementos)", "Pequenos programas que acrescentam funções (bloqueador de anúncios, gerenciador de senhas)"),
        ("**Gerenciador de senhas**", "Guarda e preenche senhas; pode sincronizar entre dispositivos com a conta do usuário"),
        ("**Sincronização**", "Favoritos, histórico e senhas na conta (Google, Microsoft, Firefox)"),
        ("**Bloqueador de pop-ups**", "Impede janelas automáticas"),
        ("**Filtro de phishing**", "Alerta para sites fraudulentos (Navegação Segura do Google, SmartScreen do Edge)"),
    ]),
    bl("**Cadeado** na barra de endereço: conexão **HTTPS** criptografada. Indica que os dados trafegam protegidos, **não** que o site é honesto: "
       "sites de phishing também usam HTTPS.",
       "**Limpar dados de navegação** (Ctrl + Shift + Delete): apaga histórico, cookies, cache e senhas, à escolha."),

    h2("2. Navegação privativa"),
    p("Chrome: **janela anônima**; Edge: **InPrivate**; Firefox: **janela privativa**. Ao **fechar** a janela, o navegador **apaga** o histórico, os "
      "cookies, os dados de formulários e o cache daquela sessão."),
    tb(["Protege", "Não protege"], [0.5, 0.5], [
        ("Outras pessoas que usam o **mesmo computador** não veem o histórico", "O **provedor**, o **empregador** ou a escola veem o tráfego"),
        ("Cookies não persistem após fechar a janela", "Os **sites** visitados registram o acesso (e o IP)"),
        ("Não salva dados digitados em formulários", "**Downloads** e **favoritos** criados **permanecem**"),
        ("", "Não protege contra **malware** nem oculta o **endereço IP**"),
    ]),

    h2("3. Atalhos comuns (Chrome, Edge e Firefox)"),
    tb(["Atalho", "Função"], [0.3, 0.7], [
        ("**Ctrl + T**", "Nova aba"),
        ("**Ctrl + N**", "Nova janela"),
        ("**Ctrl + Shift + N**", "Janela **anônima** (Chrome e Edge)"),
        ("**Ctrl + Shift + P**", "Janela **privativa** (Firefox)"),
        ("**Ctrl + Shift + T**", "**Reabre** a última aba fechada"),
        ("**Ctrl + W**", "Fecha a aba"),
        ("**Ctrl + Tab**", "Próxima aba"),
        ("**Ctrl + H**", "**Histórico**"),
        ("**Ctrl + J**", "**Downloads** (Chrome e Edge)"),
        ("**Ctrl + D**", "Adiciona aos **favoritos**"),
        ("**Ctrl + L** ou **F6**", "Seleciona a barra de endereço"),
        ("**F5** / **Ctrl + F5**", "Recarrega / recarrega ignorando o cache"),
        ("**Ctrl + F**", "Localiza texto na página"),
        ("**F11**", "Tela cheia"),
        ("**Ctrl + +** / **Ctrl + -** / **Ctrl + 0**", "Zoom: aumenta, diminui, restaura"),
        ("**Alt + seta esquerda**", "Voltar"),
    ]),

    h2("4. Ferramentas de busca"),
    p("Buscadores (Google, Bing, DuckDuckGo) usam **robôs** (crawlers) que percorrem a web, **indexam** as páginas e as **ordenam** por relevância. "
      "Só aparecem nos resultados as páginas indexadas (por isso a deep web não aparece). Operadores do Google:"),
    tb(["Operador", "Efeito", "Exemplo"], [0.2, 0.42, 0.38], [
        ("**\" \"**", "Frase **exata**", "\"polícia rodoviária federal\""),
        ("**-**", "**Exclui** o termo", "concurso -municipal"),
        ("**site:**", "Resultados **só** do site ou domínio", "edital site:gov.br"),
        ("**filetype:**", "Só arquivos do **tipo**", "edital filetype:pdf"),
        ("**OR**", "Um termo **ou** outro (em maiúsculas)", "PRF OR PF"),
        ("asterisco (*)", "Coringa para palavra desconhecida", "\"maior * do Brasil\""),
        ("**intitle:**", "Termo no **título** da página", "intitle:concurso"),
        ("**define:**", "Definição", "define:jurisprudência"),
        ("**..**", "Intervalo numérico", "edital 2020..2025"),
    ]),
    nt("A pesquisa do Google não diferencia maiúsculas de minúsculas e, em regra, ignora a pontuação. O operador cache: foi descontinuado em 2024."),

    h2("5. Correio eletrônico"),
    bl("Endereço: **usuario@dominio** (ex.: ana@prf.gov.br). O que vem depois da @ identifica o **domínio** do servidor de e-mail.",
       "Acesso por **webmail** (pelo navegador, via HTTPS: Gmail, Outlook.com) ou por **cliente de e-mail** instalado (Outlook, Thunderbird).",
       "Mensagens são entregues mesmo que o destinatário esteja **desconectado**: ficam na caixa postal do servidor."),
    tb(["Protocolo", "Função", "Portas"], [0.16, 0.6, 0.24], [
        ("**SMTP**", "**Envio** de mensagens (do cliente ao servidor e entre servidores)", "25; 587 (envio autenticado); 465 (SSL)"),
        ("**POP3**", "**Recebimento**: **baixa** as mensagens para o dispositivo; em regra, **remove** do servidor (configurável)", "110; 995 (SSL)"),
        ("**IMAP**", "**Recebimento** com **sincronização**: as mensagens **ficam no servidor** e o estado (lida, pastas) é igual em todos os dispositivos",
         "143; 993 (SSL)"),
    ]),
    tb(["Campo ou ação", "Efeito"], [0.26, 0.74], [
        ("**Para**", "Destinatários principais"),
        ("**Cc** (com cópia)", "Recebem cópia; **todos veem** quem está em Para e Cc"),
        ("**Cco** (cópia oculta, Bcc)", "Recebem cópia **sem que os demais saibam**; um destinatário em Cco não vê os outros de Cco"),
        ("**Responder**", "Só ao **remetente**; os **anexos não** vão"),
        ("**Responder a todos**", "Ao remetente e aos de **Para e Cc** (não aos de Cco)"),
        ("**Encaminhar**", "Envia a mensagem a **outra pessoa**, **com os anexos**"),
    ]),
    bl("**Spam**: mensagem não solicitada, enviada em massa. Filtros antispam movem para a pasta de lixo eletrônico.",
       "**Anexos** executáveis (.exe, .scr, .bat) são vetores de malware; muitos servidores os bloqueiam.",
       "A **assinatura digital** do e-mail garante autoria e integridade; a **criptografia**, o sigilo (ver o material de criptografia)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Navegação anônima não esconde o acesso do provedor e preserva downloads e favoritos.",
       "Cookies são arquivos de texto, não vírus.",
       "Cco oculta os destinatários; responder não leva os anexos; encaminhar leva.",
       "POP3 baixa; IMAP sincroniza; SMTP envia.",
       "site:, filetype:, aspas e sinal de menos nos buscadores."),
]

QUIZ = quiz([
    ("C", "Na navegação anônima do Chrome, o histórico das páginas visitadas não é mantido no computador após o fechamento da janela.", "Apagado ao fechar."),
    ("E", "A navegação anônima impede que o provedor de acesso identifique os sites visitados pelo usuário.", "O provedor continua vendo o tráfego."),
    ("C", "Os arquivos baixados durante uma sessão de navegação privativa permanecem no computador após o encerramento da sessão.", "Downloads ficam."),
    ("E", "Cookies são programas executáveis que se instalam no computador para coletar senhas.", "São arquivos de texto."),
    ("C", "A combinação Ctrl + Shift + T reabre a última aba fechada no Chrome, no Edge e no Firefox.", "Atalho comum."),
    ("E", "A combinação Ctrl + H abre a lista de downloads do navegador.", "Ctrl + H é histórico; downloads, Ctrl + J."),
    ("C", "A pesquisa edital filetype:pdf no Google retorna resultados de arquivos em formato PDF que contenham o termo edital.", "Operador filetype:."),
    ("E", "No Google, a pesquisa concurso -municipal retorna apenas páginas que contenham obrigatoriamente o termo municipal.", "O sinal de menos exclui."),
    ("C", "O operador site: restringe os resultados a determinado sítio ou domínio.", "Ex.: site:gov.br."),
    ("E", "O cadeado exibido na barra de endereço garante que o site é legítimo e não se trata de golpe.", "Garante só a conexão criptografada."),
    ("C", "O protocolo SMTP é utilizado para o envio de mensagens de correio eletrônico.", "POP3 e IMAP recebem."),
    ("E", "O protocolo POP3 mantém as mensagens sincronizadas no servidor, de modo que o estado de leitura seja o mesmo em todos os dispositivos.",
     "Isso é o IMAP."),
    ("C", "Os destinatários incluídos no campo Cco recebem a mensagem sem que os demais destinatários saibam disso.", "Cópia oculta."),
    ("E", "Ao responder a uma mensagem, os anexos originais são automaticamente reenviados ao remetente.", "Só o encaminhamento leva anexos."),
    ("C", "Ao encaminhar uma mensagem, os anexos originais são enviados ao novo destinatário.", "Encaminhar leva os anexos."),
    ("E", "A opção Responder a todos envia a resposta também aos destinatários que estavam em cópia oculta.", "Os de Cco não são vistos e não recebem."),
    ("C", "Uma mensagem de correio eletrônico pode ser enviada a destinatário que esteja desconectado da internet.", "Fica na caixa postal do servidor."),
    ("E", "O acesso ao correio eletrônico depende obrigatoriamente da instalação de um programa cliente, como o Outlook.", "Há o webmail."),
    ("C", "Na pesquisa do Google, o uso de aspas faz o buscador procurar a expressão exata.", "Frase exata."),
    ("E", "O IMAP utiliza, por padrão, a porta 25.", "IMAP: 143 ou 993; a 25 é do SMTP."),
], 20)

SOURCES = ["Ajuda do Google Chrome, do Microsoft Edge e do Mozilla Firefox (navegação privativa e atalhos); Ajuda da Pesquisa Google; "
           "IETF: RFC 5321 (SMTP), RFC 1939 (POP3) e RFC 9051 (IMAP).", SRC_A]
