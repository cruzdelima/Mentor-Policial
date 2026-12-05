# -- coding: utf-8 --
"""Informática · Linux: conceitos e comandos básicos — RESUMO (revisão)."""
from common import *
from info_linux_aprof import TOPIC

MATERIAL = material(
    "info-linux-01", "INFO", TOPIC, "resumo",
    "Linux: conceitos e comandos básicos", "Informática · Sistemas operacionais",
    "informatica_linux", "Informatica_Linux_RESUMO.pdf",
    "Informática  ·  Sistemas operacionais",
    ["Linux:", "conceitos e comandos"], RES_SUB,
    RES_ITEMS("diretórios, permissões e comandos"),
    "Tópico do edital: Sistema operacional Linux — Informática",
    "Base: FHS; páginas de manual do GNU/Linux.", 25)

THEORY = [
    exam("O que a banca cobra", "**Comandos**, **permissões** e **diretórios**."),
    tb(["Tema", "Regra"], [0.24, 0.76], [
        ("**Conceitos**", "Kernel Linux + GNU; livre (GPL); multiusuário; case sensitive; oculto começa com ponto"),
        ("**Diretórios**", "/ raiz; /etc configuração; /home usuários; /root do root; /dev dispositivos; /var/log logs; /tmp temporários"),
        ("**Usuários**", "root (#) x comum ($); sudo executa como root"),
        ("**Permissões**", "r 4, w 2, x 1; dono, grupo, outros; 755 = rwxr-xr-x; 644 = rw-r--r--"),
        ("**Navegação**", "pwd, ls (-l, -a), cd (.. pai, ~ pessoal)"),
        ("**Arquivos**", "cp copia; mv move e renomeia; rm apaga (sem Lixeira); rmdir só vazio; mkdir; touch"),
        ("**Conteúdo**", "cat, less, head, tail; grep busca texto; find busca arquivos"),
        ("**Sistema**", "chmod, chown, ps, top, kill, df, du, man, apt"),
        ("**Redirecionar**", "> sobrescreve; >> acrescenta; | pipe"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Raiz: **/**.",
       "/etc: **configuração**.",
       "rm: **sem Lixeira**.",
       "rmdir: **só vazio**.",
       "mv **renomeia**.",
       "grep: **texto**; find: **arquivo**.",
       "755 = **rwxr-xr-x**.",
       "# = **root**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LINUX",
    "rootSub": "Conceitos e comandos",
    "left": [
        {"label": "Conceitos", "items": ["Kernel + GNU", "GPL: livre", "Case sensitive"]},
        {"label": "Diretórios", "items": ["/etc: config", "/home: usuários", "/dev: dispositivos"]},
        {"label": "Usuários", "items": ["root: #", "comum: $", "sudo"]},
        {"label": "Permissões", "items": ["r4 w2 x1", "755 e 644", "chmod, chown"]},
    ],
    "right": [
        {"label": "Navegar", "items": ["pwd", "ls -la", "cd .."]},
        {"label": "Arquivos", "items": ["cp, mv", "rm -r", "mkdir, rmdir"]},
        {"label": "Buscar", "items": ["grep: texto", "find: arquivo", "cat, tail"]},
        {"label": "Sistema", "items": ["ps, top, kill", "df, du", "> e |"]},
    ],
}

QUIZ = quiz([
    ("C", "O diretório /var/log costuma armazenar os arquivos de registro do sistema.", "Logs."),
    ("E", "O comando cp move o arquivo para o destino indicado.", "cp copia; mv move."),
    ("C", "A permissão 700 concede todos os direitos ao dono e nenhum aos demais.", "rwx------."),
    ("E", "O comando find procura um texto dentro do conteúdo dos arquivos.", "Isso é o grep."),
    ("C", "O comando sudo permite executar um comando com privilégios administrativos.", "Como root."),
    ("E", "No Linux, todo arquivo precisa ter extensão para que o sistema reconheça seu tipo.", "Extensão é opcional."),
    ("C", "O operador >> acrescenta a saída ao final do arquivo.", "> sobrescreve."),
    ("E", "rmdir apaga diretórios que contenham arquivos.", "Só vazios."),
    ("C", "O comando ls -a exibe também os arquivos ocultos.", "Começam com ponto."),
    ("E", "O Linux utiliza a barra invertida como separador de diretórios.", "Usa a barra normal /."),
], 10)

SOURCES = ["FHS 3.0; páginas de manual do GNU coreutils.", SRC_R]
