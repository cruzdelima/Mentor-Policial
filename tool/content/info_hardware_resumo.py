# -- coding: utf-8 --
"""Informática · Hardware e software: conceitos básicos — RESUMO (revisão)."""
from common import *
from info_hardware_aprof import TOPIC

MATERIAL = material(
    "info-hardware-01", "INFO", TOPIC, "resumo",
    "Hardware e software: conceitos básicos", "Informática · Fundamentos",
    "informatica_hardware", "Informatica_Hardware_Software_RESUMO.pdf",
    "Informática  ·  Fundamentos",
    ["Hardware", "e software"], RES_SUB,
    RES_ITEMS("CPU, memórias, periféricos, medidas e licenças"),
    "Tópico do edital: Conceitos básicos de hardware e software — Informática",
    "Base: Tanenbaum; Free Software Foundation.", 25)

THEORY = [
    exam("O que a banca cobra", "**Hierarquia de memória**, partes da **CPU**, **periféricos**, **medidas** e **licenças**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**CPU**", "UC: busca e decodifica; ULA: contas e lógica; registradores: os mais rápidos"),
        ("**Memórias**", "Registradores > cache > RAM > armazenamento (velocidade e custo); capacidade ao contrário"),
        ("**Voláteis**", "Registradores, cache e RAM"),
        ("**Não voláteis**", "ROM, HD, SSD, pen drive, mídias ópticas"),
        ("**Memória virtual**", "Disco usado como extensão da RAM: mais lenta"),
        ("**Firmware**", "BIOS ou UEFI: POST e carga do sistema"),
        ("**Periféricos**", "Entrada: teclado, scanner; saída: monitor, impressora; mistos: touch, multifuncional, pen drive"),
        ("**Medidas**", "1 byte = 8 bits; múltiplos de 1.024; velocidade em bits (Mbps)"),
        ("**Software**", "Básico (SO, driver), aplicativo, utilitário (antivírus, compactador)"),
        ("**Licenças**", "Livre: 4 liberdades e pode ser vendido; freeware: grátis e fechado; shareware: avaliação; GPL: copyleft"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Registradores: **os mais rápidos**.",
       "RAM: **volátil**.",
       "Virtual: **disco**, mais lenta.",
       "UC **controla**; ULA **calcula**.",
       "Byte = **8 bits**.",
       "Mbps ÷ 8 = **MB/s**.",
       "Livre **pode ser pago**.",
       "Freeware: **código fechado**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "HARDWARE E SOFTWARE",
    "rootSub": "Fundamentos",
    "left": [
        {"label": "CPU", "items": ["UC: controla", "ULA: calcula", "Registradores"]},
        {"label": "Memórias", "items": ["Cache: SRAM", "RAM: volátil", "ROM: firmware"]},
        {"label": "Armazenamento", "items": ["HD: magnético", "SSD: flash", "Virtual: disco"]},
        {"label": "Periféricos", "items": ["Entrada", "Saída", "Mistos: touch"]},
    ],
    "right": [
        {"label": "Medidas", "items": ["Byte: 8 bits", "Múltiplos: 1.024", "Mbps: bits"]},
        {"label": "Software", "items": ["Básico: SO", "Aplicativo", "Utilitário"]},
        {"label": "Tradução", "items": ["Compilador", "Interpretador", "Driver"]},
        {"label": "Licenças", "items": ["Livre: 4 liberdades", "Freeware: grátis", "GPL: copyleft"]},
    ],
}

QUIZ = quiz([
    ("C", "A memória cache situa-se entre o processador e a memória principal e acelera o acesso a dados usados com frequência.", "SRAM rápida."),
    ("E", "O conteúdo da memória RAM permanece gravado após o desligamento do computador.", "A RAM é volátil."),
    ("C", "A unidade de controle coordena a busca, a decodificação e a execução das instruções.", "A ULA faz as operações."),
    ("E", "A memória virtual, por utilizar o disco, é mais rápida que a RAM.", "É mais lenta."),
    ("C", "A impressora multifuncional é exemplo de periférico de entrada e saída.", "Imprime (saída) e digitaliza (entrada)."),
    ("E", "Um quilobyte corresponde, na convenção binária, a 1.000 bits.", "1 KB = 1.024 bytes."),
    ("C", "O software livre pode ser comercializado sem perder essa condição.", "Livre não é sinônimo de grátis."),
    ("E", "Freeware e software livre são expressões sinônimas.", "Freeware é gratuito, mas em regra tem código fechado."),
    ("C", "O compactador de arquivos é exemplo de software utilitário.", "Apoio e manutenção."),
    ("E", "O SSD armazena dados em pratos magnéticos que giram em alta velocidade.", "Isso é o HD; o SSD usa memória flash."),
], 10)

SOURCES = ["Tanenbaum, Organização estruturada de computadores; Free Software Foundation.", SRC_R]
