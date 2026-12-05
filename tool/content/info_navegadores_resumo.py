# -- coding: utf-8 --
"""Informática · Navegadores, ferramentas de busca e correio eletrônico — RESUMO (revisão)."""
from common import *
from info_navegadores_aprof import TOPIC

MATERIAL = material(
    "info-navegadores-01", "INFO", TOPIC, "resumo",
    "Navegadores, busca e correio eletrônico", "Informática · Redes e internet",
    "informatica_navegadores", "Informatica_Navegadores_Email_RESUMO.pdf",
    "Informática  ·  Redes e internet",
    ["Navegadores, busca", "e correio eletrônico"], RES_SUB,
    RES_ITEMS("navegação privativa, atalhos, operadores e e-mail"),
    "Tópico do edital: Navegação, busca e correio eletrônico — Informática",
    "Base: Ajuda do Chrome, Edge, Firefox e Google; RFCs de e-mail.", 25)

THEORY = [
    exam("O que a banca cobra", "**Navegação anônima**, **cookies**, **atalhos**, **operadores** e **Cc x Cco**, **POP3 x IMAP**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Privativa**", "Apaga histórico, cookies e formulários ao fechar; não esconde do provedor e dos sites; downloads e favoritos ficam"),
        ("**Cookies**", "Arquivos de texto gravados pelo site: preferências, sessão, rastreamento"),
        ("**Cadeado**", "Conexão HTTPS; não prova que o site é legítimo"),
        ("**Atalhos**", "Ctrl + T aba; Ctrl + Shift + T reabre; Ctrl + Shift + N anônima; Ctrl + H histórico; Ctrl + J downloads; Ctrl + D favorito"),
        ("**Busca**", "\" \" exata; - exclui; site: domínio; filetype: tipo; OR; * coringa; intitle:"),
        ("**Protocolos**", "SMTP envia (25, 587); POP3 baixa (110, 995); IMAP sincroniza (143, 993)"),
        ("**Campos**", "Cc: todos veem; Cco: oculto"),
        ("**Ações**", "Responder: sem anexos; Responder a todos: Para e Cc; Encaminhar: com anexos"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Anônima: **provedor vê**.",
       "Downloads **ficam**.",
       "Cookie: **texto**, não vírus.",
       "Cco: **oculto**.",
       "Encaminhar: **com anexos**.",
       "POP3 **baixa**; IMAP **sincroniza**.",
       "SMTP: **envio**.",
       "site: e filetype: **filtram**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "NAVEGAÇÃO E E-MAIL",
    "rootSub": "Browser, busca, correio",
    "left": [
        {"label": "Navegador", "items": ["Histórico", "Cache", "Cookies"]},
        {"label": "Privativa", "items": ["Apaga ao fechar", "Provedor vê", "Downloads ficam"]},
        {"label": "Atalhos", "items": ["Ctrl + T", "Ctrl + Shift + T", "Ctrl + H, J, D"]},
        {"label": "Busca", "items": ["Aspas: exata", "Menos: exclui", "site: e filetype:"]},
    ],
    "right": [
        {"label": "Protocolos", "items": ["SMTP: envia", "POP3: baixa", "IMAP: sincroniza"]},
        {"label": "Campos", "items": ["Para", "Cc: visível", "Cco: oculto"]},
        {"label": "Ações", "items": ["Responder", "Responder a todos", "Encaminhar"]},
        {"label": "Acesso", "items": ["Webmail", "Cliente", "usuario@dominio"]},
    ],
}

QUIZ = quiz([
    ("C", "Na janela anônima, os favoritos criados durante a sessão permanecem salvos.", "Favoritos e downloads ficam."),
    ("E", "A navegação InPrivate oculta do empregador os sites acessados na rede corporativa.", "A rede ainda vê o tráfego."),
    ("C", "A combinação Ctrl + D adiciona a página atual aos favoritos.", "Comum aos navegadores."),
    ("E", "O operador filetype: restringe os resultados a determinado domínio.", "Isso é site:; filetype: filtra o tipo de arquivo."),
    ("C", "O IMAP permite acessar as mesmas mensagens, com o mesmo estado, em vários dispositivos.", "Sincronização."),
    ("E", "O SMTP é o protocolo usado para baixar mensagens do servidor para o computador.", "SMTP envia; POP3 baixa."),
    ("C", "Os destinatários em Cc são visíveis a todos os que recebem a mensagem.", "Cópia aberta."),
    ("E", "A opção Encaminhar remove os anexos da mensagem original.", "Encaminhar mantém os anexos."),
    ("C", "A combinação Ctrl + J abre a lista de downloads no Chrome e no Edge.", "Ctrl + H é histórico."),
    ("E", "Cookies são vírus que se propagam entre navegadores.", "São arquivos de texto."),
], 10)

SOURCES = ["Ajuda do Chrome, Edge e Firefox; Ajuda da Pesquisa Google; RFCs 5321, 1939 e 9051.", SRC_R]
