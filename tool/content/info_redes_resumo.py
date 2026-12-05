# -- coding: utf-8 --
"""Informática · Redes de computadores — RESUMO (revisão)."""
from common import *
from info_redes_aprof import TOPIC

MATERIAL = material(
    "info-redes-01", "INFO", TOPIC, "resumo",
    "Redes de computadores: conceitos, topologias e equipamentos", "Informática · Redes e internet",
    "informatica_redes", "Informatica_Redes_RESUMO.pdf",
    "Informática  ·  Redes e internet",
    ["Redes de", "computadores"], RES_SUB,
    RES_ITEMS("abrangência, topologias, meios e equipamentos"),
    "Tópico do edital: Redes de computadores — Informática",
    "Base: Tanenbaum; Kurose e Ross; padrões IEEE 802.", 25)

THEORY = [
    exam("O que a banca cobra", "**Hub x switch x roteador**, **topologias**, **meios** e **abrangência**."),
    tb(["Tema", "Regra"], [0.24, 0.76], [
        ("**Abrangência**", "PAN (Bluetooth), LAN (prédio), MAN (cidade), WAN (países; internet)"),
        ("**Topologias**", "Barramento: cabo único; anel: circular; estrela: nó central (mais usada); malha: redundância"),
        ("**Falhas**", "Estrela: cabo afeta 1, centro afeta todos; barramento: cabo principal derruba"),
        ("**Par trançado**", "RJ-45; 100 m; UTP sem blindagem"),
        ("**Fibra**", "Luz; imune a interferência; monomodo: maior distância"),
        ("**Wi-Fi**", "IEEE 802.11; WPA3 mais seguro; WEP inseguro"),
        ("**Equipamentos**", "Hub: todas as portas (camada 1); switch: MAC (2); roteador: IP, redes diferentes (3)"),
        ("**Comunicação**", "Simplex: um sentido; half: alternado; full: simultâneo"),
        ("**Comutação**", "Pacotes: rotas variadas (internet); circuitos: caminho dedicado"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Hub: **todas as portas**.",
       "Switch: **MAC**.",
       "Roteador: **IP**, redes diferentes.",
       "Estrela: centro cai, **tudo cai**.",
       "Fibra: **imune** a interferência.",
       "Monomodo: **mais longe**.",
       "Half: **um de cada vez**.",
       "Internet: **WAN**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "REDES",
    "rootSub": "Conceitos e equipamentos",
    "left": [
        {"label": "Abrangência", "items": ["PAN, LAN", "MAN", "WAN: internet"]},
        {"label": "Topologias", "items": ["Barramento", "Anel e estrela", "Malha"]},
        {"label": "Meios", "items": ["Par trançado", "Coaxial", "Fibra óptica"]},
        {"label": "Sem fio", "items": ["Wi-Fi: 802.11", "WPA3", "Bluetooth"]},
    ],
    "right": [
        {"label": "Camada 1", "items": ["Hub", "Repetidor", "Modem"]},
        {"label": "Camada 2", "items": ["Switch", "Ponte", "Ponto de acesso"]},
        {"label": "Camada 3", "items": ["Roteador", "Endereço IP", "Redes diferentes"]},
        {"label": "Comunicação", "items": ["Simplex", "Half-duplex", "Full-duplex"]},
    ],
}

QUIZ = quiz([
    ("C", "O roteador é o equipamento adequado para interligar uma rede local à internet.", "Liga redes diferentes."),
    ("E", "O switch replica os dados recebidos em todas as suas portas.", "Isso é o hub."),
    ("C", "Na topologia em estrela, a falha de um cabo afeta apenas o nó ligado a ele.", "Os demais seguem."),
    ("E", "A fibra óptica sofre forte interferência eletromagnética de motores e cabos elétricos.", "É imune."),
    ("C", "A rede Bluetooth entre um celular e um fone de ouvido é exemplo de PAN.", "Rede pessoal."),
    ("E", "O padrão WPA3 é menos seguro que o WEP.", "WPA3 é o mais seguro; WEP é obsoleto."),
    ("C", "A comunicação full-duplex permite transmitir e receber ao mesmo tempo.", "Simultânea."),
    ("E", "O hub opera na camada de rede do modelo OSI.", "Opera na camada física."),
    ("C", "A fibra monomodo é indicada para distâncias maiores que a multimodo.", "Feixe único, laser."),
    ("E", "A topologia em anel caracteriza-se por um nó central ao qual todos os demais se conectam.", "Isso é a estrela."),
], 10)

SOURCES = ["Tanenbaum e Wetherall; Kurose e Ross; IEEE 802.", SRC_R]
