# -- coding: utf-8 --
"""Informática · Windows 11: Prompt de Comando — RESUMO (revisão)."""
from common import *
from info_prompt_aprof import TOPIC, TOPIC_BM

MATERIAL = material(
    "info-prompt-01", "INFO", TOPIC, "resumo",
    "Windows 11: Prompt de Comando", "Informática · Sistemas operacionais",
    "informatica_prompt", "Informatica_Windows_Prompt_Comando_RESUMO.pdf",
    "Informática  ·  Windows 11",
    ["Windows 11:", "Prompt de Comando"], RES_SUB,
    RES_ITEMS("navegação, arquivos, rede, sistema e redirecionamento"),
    "Tópico do edital: Windows 11: Prompt de Comando — Informática",
    "Base: documentação oficial da Microsoft.", 18)

MATERIAL["topicIds"].append(TOPIC_BM)

THEORY = [
    exam("O que a banca cobra", "**O que cada comando faz** e as **opções** mais comuns."),
    tb(["Comando", "Função"], [0.32, 0.68], [
        ("**dir** /a /s", "Lista; ocultos; subpastas"),
        ("**cd ..** / **cd \\**", "Sobe um nível / vai à raiz"),
        ("**md** / **rd** / **rd /s**", "Cria / remove vazia / remove com conteúdo"),
        ("**copy** / **xcopy** / **robocopy**", "Arquivos / árvores / cópia robusta"),
        ("**move** / **ren** / **del**", "Move / renomeia / exclui **sem Lixeira**"),
        ("**type** / **attrib**", "Mostra texto / atributos (+h oculto, +r leitura)"),
        ("**ipconfig /all** / **/flushdns**", "MAC e DNS / limpa cache DNS"),
        ("**ping** / **tracert**", "ICMP, 4 pacotes / rota"),
        ("**netstat** / **nslookup**", "Conexões e portas / consulta DNS"),
        ("**tasklist** / **taskkill**", "Lista / encerra processos"),
        ("**shutdown** /s /r /a", "Desliga / reinicia / cancela"),
        ("Símbolos: * ? > >> |", "Curingas; sobrescreve; acrescenta; pipe"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("**/?** mostra a ajuda de qualquer comando.",
       "Prompt **não** diferencia maiúsculas.",
       "**del**: **sem** Lixeira.",
       "**rd** comum: só pasta **vazia**.",
       "**ping**: **ICMP**.",
       "**>** apaga e grava; **>>** soma.",
       "**sfc**: exige **administrador**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PROMPT",
    "rootSub": "Windows 11 · cmd.exe",
    "left": [
        {"label": "Navegação", "items": ["dir /a /s", "cd .. e cd \\", "tree"]},
        {"label": "Pastas", "items": ["md cria", "rd: só vazia", "rd /s: tudo"]},
        {"label": "Arquivos", "items": ["copy e xcopy", "move e ren", "del: sem Lixeira"]},
        {"label": "Atributos", "items": ["attrib +h oculto", "+r leitura", "type mostra"]},
    ],
    "right": [
        {"label": "Rede", "items": ["ipconfig /all", "ping: ICMP", "tracert: rota"]},
        {"label": "Mais rede", "items": ["netstat: portas", "nslookup: DNS", "/flushdns"]},
        {"label": "Sistema", "items": ["tasklist", "taskkill /F", "sfc /scannow"]},
        {"label": "Símbolos", "items": ["* e ?", "> e >>", "pipe e &&"]},
    ],
}

QUIZ = quiz([
    ("C", "O comando cd \\ torna ativa a pasta raiz da unidade atual.", "Raiz."),
    ("E", "O comando del envia os arquivos excluídos para a Lixeira.", "Remove diretamente."),
    ("C", "O comando ipconfig /flushdns limpa o cache DNS do computador.", "Opção /flushdns."),
    ("E", "O comando tracert lista as conexões e portas abertas no computador.", "Isso é netstat."),
    ("C", "O comando tasklist exibe os processos em execução.", "Equivale à lista do Gerenciador de Tarefas."),
    ("E", "O operador >> substitui todo o conteúdo do arquivo de destino.", "Acrescenta ao fim; > substitui."),
    ("C", "O comando shutdown /s desliga o computador.", "/s = shutdown."),
    ("E", "O comando md remove uma pasta vazia.", "md cria; rd remove."),
    ("C", "Digitar o nome de um comando seguido de /? exibe a ajuda desse comando.", "Ex.: copy /?."),
    ("E", "O comando ping -t envia exatamente dez pacotes ao destino.", "-t envia até ser interrompido (Ctrl + C)."),
], 10)

SOURCES = ["Microsoft Learn: Windows commands.", SRC_R]
