# -- coding: utf-8 --
"""Informática · Internet, intranet e extranet — RESUMO (revisão)."""
from common import *
from info_internet_aprof import TOPIC

MATERIAL = material(
    "info-internet-01", "INFO", TOPIC, "resumo",
    "Internet, intranet e extranet", "Informática · Redes e internet",
    "informatica_internet", "Informatica_Internet_Intranet_RESUMO.pdf",
    "Informática  ·  Redes e internet",
    ["Internet, intranet", "e extranet"], RES_SUB,
    RES_ITEMS("web, URL, DNS, intranet, extranet e VPN"),
    "Tópico do edital: Internet e intranet — Informática",
    "Base: CGI.br e Registro.br.", 20)

THEORY = [
    exam("O que a banca cobra", "**Intranet x extranet**, **VPN**, **web x internet**, **DNS** e **URL**."),
    tb(["Tema", "Regra"], [0.24, 0.76], [
        ("**Internet**", "Rede mundial de redes; TCP/IP; origem na ARPANET (1969)"),
        ("**Web**", "Serviço da internet (páginas e hiperlinks); HTTP, HTML; não é sinônimo de internet"),
        ("**HTTPS**", "HTTP + TLS (cadeado); porta 443; HTTP: 80"),
        ("**DNS**", "Traduz nomes em IP"),
        ("**IP**", "IPv4: 32 bits; IPv6: 128 bits"),
        ("**URL**", "protocolo://host.domínio:porta/caminho"),
        ("**Domínios .br**", "gov.br, jus.br, leg.br, mil.br, edu.br; registro no Registro.br"),
        ("**Intranet**", "Privada, mesmas tecnologias da internet; pode ser acessada de fora (VPN) e ligada à internet (firewall)"),
        ("**Extranet**", "Parte da intranet para parceiros externos autorizados"),
        ("**VPN**", "Túnel criptografado sobre rede pública"),
        ("**Deep x dark**", "Deep: não indexada; dark: parte dela, via Tor"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Intranet: **mesmos protocolos**.",
       "Intranet: acesso externo por **VPN**.",
       "Extranet: **parceiros autorizados**.",
       "Web ≠ **internet**.",
       "DNS: **nome → IP**.",
       "HTTPS: **443**, com TLS.",
       "IPv4: **32 bits**.",
       "Deep web: **não indexada**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "INTERNET",
    "rootSub": "Intranet e extranet",
    "left": [
        {"label": "Internet", "items": ["Rede de redes", "TCP/IP", "ARPANET"]},
        {"label": "Web", "items": ["HTTP e HTML", "Hiperlinks", "Navegador"]},
        {"label": "Endereços", "items": ["IP: 32 ou 128", "DNS: nome e IP", "URL"]},
        {"label": "Domínios", "items": ["gov.br", "jus.br", "Registro.br"]},
    ],
    "right": [
        {"label": "Intranet", "items": ["Privada", "Mesmas tecnologias", "Acesso por VPN"]},
        {"label": "Extranet", "items": ["Parceiros", "Autenticação", "Não é pública"]},
        {"label": "Segurança", "items": ["HTTPS: TLS", "Firewall", "VPN: túnel"]},
        {"label": "Camadas da web", "items": ["Superfície", "Deep: não indexada", "Dark: Tor"]},
    ],
}

QUIZ = quiz([
    ("C", "A intranet utiliza o conjunto de protocolos TCP/IP.", "Mesmas tecnologias da internet."),
    ("E", "A intranet é necessariamente desconectada da internet.", "Pode estar conectada, com firewall."),
    ("C", "O acesso remoto seguro à intranet pode ser feito por meio de VPN.", "Túnel criptografado."),
    ("E", "A extranet é a versão pública da intranet, acessível a qualquer pessoa.", "Só parceiros autorizados."),
    ("C", "O DNS é o serviço que converte nomes de domínio em endereços IP.", "Resolução de nomes."),
    ("E", "A web e o e-mail são o mesmo serviço da internet.", "Serviços distintos."),
    ("C", "O IPv6 utiliza endereços de 128 bits.", "IPv4: 32."),
    ("E", "O HTTPS utiliza, por padrão, a porta 80.", "Usa a 443."),
    ("C", "O domínio .gov.br identifica sítios do governo brasileiro.", "Registro.br."),
    ("E", "A dark web corresponde a todo o conteúdo não indexado pelos buscadores.", "Isso é a deep web; a dark web é só parte dela."),
], 10)

SOURCES = ["CGI.br; Registro.br.", SRC_R]
