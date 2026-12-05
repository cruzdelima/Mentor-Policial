# -- coding: utf-8 --
"""Informática · Protocolos e modelos TCP/IP e OSI — RESUMO (revisão)."""
from common import *
from info_tcpip_aprof import TOPIC

MATERIAL = material(
    "info-tcpip-01", "INFO", TOPIC, "resumo",
    "Protocolos e modelos TCP/IP e OSI", "Informática · Redes e internet",
    "informatica_tcpip_osi", "Informatica_TCPIP_OSI_RESUMO.pdf",
    "Informática  ·  Redes e internet",
    ["Modelos OSI", "e TCP/IP"], RES_SUB,
    RES_ITEMS("camadas, IP, TCP x UDP e portas"),
    "Tópico do edital: Protocolos TCP/IP e modelo OSI — Informática",
    "Base: ISO/IEC 7498-1; RFCs; IANA.", 25)

THEORY = [
    exam("O que a banca cobra", "**Camadas**, **TCP x UDP**, **portas** e **endereçamento**."),
    tb(["Tema", "Regra"], [0.24, 0.76], [
        ("**OSI (7)**", "Física (bit), enlace (quadro, MAC), rede (pacote, IP), transporte (segmento), sessão, apresentação (cripto, compressão), aplicação"),
        ("**TCP/IP (4)**", "Acesso à rede, internet, transporte, aplicação"),
        ("**IP**", "Sem conexão, melhor esforço; IPv4 32 bits; IPv6 128 bits"),
        ("**Privados**", "10/8, 172.16/12, 192.168/16; loopback 127.0.0.1"),
        ("**Máscara /24**", "255.255.255.0: 254 hosts"),
        ("**Apoio**", "NAT: privado para público; DHCP: IP automático; ICMP: ping; ARP: IP para MAC"),
        ("**TCP**", "Conexão (handshake), confiável, ordenado; web, e-mail, SSH"),
        ("**UDP**", "Sem conexão, rápido; DNS, DHCP, VoIP, streaming"),
        ("**Portas**", "FTP 20/21; SSH 22; Telnet 23; SMTP 25; DNS 53; HTTP 80; POP3 110; IMAP 143; HTTPS 443; RDP 3389"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("OSI: **7** camadas.",
       "Apresentação: **criptografia**.",
       "TCP: **confiável**.",
       "UDP: **rápido**, sem conexão.",
       "DNS: **53**.",
       "SSH **22** seguro; Telnet **23** não.",
       "IPv6: **128 bits**.",
       "ARP: IP → **MAC**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "OSI E TCP/IP",
    "rootSub": "Protocolos",
    "left": [
        {"label": "OSI baixo", "items": ["Física: bit", "Enlace: quadro", "Rede: pacote"]},
        {"label": "OSI alto", "items": ["Transporte", "Sessão", "Apresentação"]},
        {"label": "TCP/IP", "items": ["Acesso à rede", "Internet", "Transporte e aplicação"]},
        {"label": "Endereços", "items": ["IPv4: 32 bits", "IPv6: 128 bits", "Privados: 192.168"]},
    ],
    "right": [
        {"label": "TCP", "items": ["Handshake", "Confiável", "Web e e-mail"]},
        {"label": "UDP", "items": ["Sem conexão", "Rápido", "DNS e VoIP"]},
        {"label": "Portas", "items": ["22, 23, 25", "53, 80", "110, 143, 443"]},
        {"label": "Apoio", "items": ["DHCP", "ICMP: ping", "ARP: MAC"]},
    ],
}

QUIZ = quiz([
    ("C", "O quadro é a unidade de dados da camada de enlace.", "Bit, quadro, pacote, segmento."),
    ("E", "O roteamento é função da camada de transporte.", "É da camada de rede."),
    ("C", "O UDP é preferido em aplicações sensíveis a atraso, como VoIP.", "Sem retransmissão."),
    ("E", "O SSH utiliza a porta 23.", "SSH: 22; Telnet: 23."),
    ("C", "O endereço 10.0.0.5 é privado.", "Faixa 10/8."),
    ("E", "O TCP dispensa o estabelecimento prévio de conexão.", "Usa o three-way handshake."),
    ("C", "O DHCP atribui automaticamente endereços IP aos dispositivos da rede.", "Também máscara, gateway e DNS."),
    ("E", "O modelo TCP/IP clássico possui sete camadas.", "Quatro (o OSI tem sete)."),
    ("C", "O ICMP é utilizado pelo comando ping.", "Mensagens de controle."),
    ("E", "O POP3 utiliza a porta 143.", "POP3: 110; IMAP: 143."),
], 10)

SOURCES = ["ISO/IEC 7498-1; RFCs da IETF; IANA.", SRC_R]
