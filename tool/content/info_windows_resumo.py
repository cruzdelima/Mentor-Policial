# -- coding: utf-8 --
"""Informática · Windows: arquivos, pastas e atalhos — RESUMO (revisão)."""
from common import *
from info_windows_aprof import TOPIC

MATERIAL = material(
    "info-windows-01", "INFO", TOPIC, "resumo",
    "Windows: arquivos, pastas e atalhos", "Informática · Sistemas operacionais",
    "informatica_windows", "Informatica_Windows_RESUMO.pdf",
    "Informática  ·  Sistemas operacionais",
    ["Windows:", "arquivos, pastas e atalhos"], RES_SUB,
    RES_ITEMS("copiar e mover, Lixeira, atalhos e recursos"),
    "Tópico do edital: Sistema operacional Windows — Informática",
    "Base: documentação oficial da Microsoft.", 25)

THEORY = [
    exam("O que a banca cobra", "**Copiar x mover**, **Lixeira**, **atalhos de teclado** e **extensões**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Arrastar**", "Mesma unidade: move; outra unidade: copia; Ctrl: copia; Shift: move; Alt: atalho"),
        ("**Lixeira**", "Não vão: Shift + Delete, pen drive, cartão, rede e arquivo maior que a Lixeira"),
        ("**Atalho .lnk**", "Aponta para o original; apagar o atalho não apaga o original"),
        ("**Nomes**", "Proibidos: \\ / : * ? \" < > |; não diferencia maiúsculas"),
        ("**Extensão**", "Indica o tipo; trocar não converte"),
        ("**Sistemas**", "NTFS: permissões e criptografia; FAT32: até 4 GB por arquivo; exFAT: pen drives"),
        ("**Tecla Windows +**", "E: Explorador; D: área de trabalho; L: bloquear; R: Executar; I: Configurações; V: histórico; Tab: tarefas"),
        ("**Outros**", "F2: renomear; Ctrl + Shift + N: nova pasta; Ctrl + Shift + Esc: Gerenciador; Alt + F4: fechar"),
        ("**Segurança**", "Defender; BitLocker (unidade); EFS (arquivos); UAC"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Outra unidade: **copia**.",
       "Ctrl **copia**; Shift **move**.",
       "Pen drive: **sem Lixeira**.",
       "Shift + Delete: **definitivo**.",
       "Windows + L: **bloqueia**.",
       "F2: **renomear**.",
       "FAT32: **4 GB** por arquivo.",
       "Atalho apagado: **original fica**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "WINDOWS",
    "rootSub": "Arquivos e atalhos",
    "left": [
        {"label": "Arquivos", "items": ["Extensão: tipo", "Barra invertida", "Sem maiúsculas"]},
        {"label": "Arrastar", "items": ["Mesma: move", "Outra: copia", "Alt: atalho"]},
        {"label": "Lixeira", "items": ["Restaura", "Shift + Delete", "Pen drive: não"]},
        {"label": "Sistemas", "items": ["NTFS", "FAT32: 4 GB", "exFAT"]},
    ],
    "right": [
        {"label": "Tecla Windows", "items": ["E: Explorador", "L: bloquear", "D: desktop"]},
        {"label": "Outros atalhos", "items": ["F2: renomear", "Alt + Tab", "Ctrl + Shift + Esc"]},
        {"label": "Segurança", "items": ["Defender", "BitLocker", "UAC"]},
        {"label": "Recursos", "items": ["OneDrive", "Restauração", "Bibliotecas"]},
    ],
}

QUIZ = quiz([
    ("C", "Arrastar um arquivo com a tecla Shift pressionada para outra unidade faz que ele seja movido.", "Shift força mover."),
    ("E", "Arquivos excluídos de pastas compartilhadas na rede podem ser recuperados na Lixeira do computador local.", "Não passam pela Lixeira."),
    ("C", "Atalhos do Windows são arquivos com extensão .lnk.", "Ponteiros para o original."),
    ("E", "O asterisco pode compor o nome de arquivos no Windows.", "É caractere proibido."),
    ("C", "Windows + E abre o Explorador de Arquivos.", "Atalho clássico."),
    ("E", "Windows + L encerra todos os programas abertos e faz logoff.", "Apenas bloqueia."),
    ("C", "O sistema de arquivos NTFS oferece permissões de acesso e criptografia de arquivos.", "EFS."),
    ("E", "O exFAT limita os arquivos a 4 GB.", "O limite é do FAT32."),
    ("C", "A tecla F2 renomeia o arquivo selecionado.", "No Explorador."),
    ("E", "Ao arrastar um arquivo entre pastas do disco C:, sem tecla alguma, cria-se uma cópia.", "Na mesma unidade, move."),
], 10)

SOURCES = ["Microsoft, Suporte do Windows.", SRC_R]
