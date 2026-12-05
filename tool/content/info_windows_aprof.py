# -- coding: utf-8 --
"""Informática · Windows: arquivos, pastas e atalhos — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "INFO-02"

MATERIAL = material(
    "info-windows-02", "INFO", TOPIC, "aprofundado",
    "Windows: arquivos, pastas e atalhos", "Informática · Sistemas operacionais",
    "informatica_windows_aprofundado", "Informatica_Windows_APROFUNDADO.pdf",
    "Informática  ·  Sistemas operacionais",
    ["Windows:", "arquivos, pastas e atalhos"],
    ["Explorador de Arquivos, nomes e extensões, copiar e mover, Lixeira, atalhos de teclado,",
     "configurações e segurança, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Conceitos", "arquivos, pastas, caminhos, extensões e sistemas de arquivos"),
     ("02", "Explorador de Arquivos", "modos de exibição, copiar, mover, renomear e excluir"),
     ("03", "Lixeira e atalhos", "o que vai e o que não vai para a Lixeira; arquivos .lnk"),
     ("04", "Teclas de atalho", "as combinações mais cobradas no Windows 10 e 11"),
     ("05", "Recursos do sistema", "Configurações, Gerenciador de Tarefas, segurança e OneDrive"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Sistema operacional Windows: conceitos de organização e gerenciamento de arquivos e pastas — Informática",
    "Base: documentação oficial da Microsoft (Suporte do Windows 10 e 11).", 120)

THEORY = [
    exam("Como estudar este material",
         "O Cebraspe cobra Windows com itens práticos: “ao arrastar o arquivo para outra unidade, ele será movido”, “o arquivo excluído do pen drive "
         "vai para a Lixeira”, “o atalho Windows + L encerra a sessão”. Estude com o Windows aberto e **teste cada atalho**: a memória motora "
         "ajuda muito na hora da prova."),

    h2("1. Arquivos, pastas e caminhos"),
    bl("**Arquivo**: conjunto de dados gravado com um nome. **Pasta** (diretório): contêiner que organiza arquivos e outras pastas (subpastas), em estrutura "
       "de **árvore**.",
       "**Caminho absoluto**: começa na unidade: C:\\Usuarios\\Ana\\Documentos\\relatorio.docx. No Windows, a barra separadora é a **invertida** (\\).",
       "**Extensão**: sufixo após o último ponto (.docx, .xlsx, .pdf, .exe, .zip, .jpg). Indica o tipo e o programa associado. Por padrão, o Windows "
       "**oculta as extensões de tipos conhecidos**; dá para exibi-las no Explorador (Exibir > Mostrar > Extensões de nomes de arquivos).",
       "**Caracteres proibidos** em nomes: \\ / : * ? \" < > | . Espaços, acentos, hífen e ponto são permitidos.",
       "O Windows **não diferencia maiúsculas de minúsculas** nos nomes: Relatorio.txt e RELATORIO.txt na mesma pasta são o mesmo arquivo.",
       "**Nomes reservados**: CON, PRN, AUX, NUL, COM1, LPT1 não podem ser usados como nomes de arquivo."),
    tb(["Sistema de arquivos", "Características"], [0.25, 0.75], [
        ("**NTFS**", "Padrão do Windows: permissões, criptografia (EFS), compactação, cotas, registro (journaling); arquivos muito grandes"),
        ("**FAT32**", "Compatível com quase tudo, mas limita cada arquivo a **4 GB**"),
        ("**exFAT**", "Para pen drives e cartões: sem o limite de 4 GB por arquivo"),
    ]),

    h2("2. Explorador de Arquivos"),
    p("O **Explorador de Arquivos** (Windows + **E**) é o gerenciador de arquivos do Windows. Tem **painel de navegação** (à esquerda: Acesso rápido, "
      "no Windows 11 chamado de Início, OneDrive, Este Computador, Rede), **barra de endereços**, **caixa de pesquisa** e área de conteúdo. Modos de "
      "exibição: ícones (extra grandes a pequenos), **lista**, **detalhes** (mostra data, tipo e tamanho), blocos e conteúdo."),
    h3("Copiar e mover"),
    tb(["Ação", "Resultado"], [0.45, 0.55], [
        ("Arrastar para pasta da **mesma unidade**", "**Move**"),
        ("Arrastar para **outra unidade**", "**Copia**"),
        ("Arrastar com **Ctrl** pressionado", "**Copia** sempre"),
        ("Arrastar com **Shift** pressionado", "**Move** sempre"),
        ("Arrastar com **Alt** (ou Ctrl + Shift)", "Cria **atalho**"),
        ("Arrastar com o **botão direito**", "Abre menu: copiar, mover ou criar atalho"),
        ("**Ctrl + C** e **Ctrl + V**", "Copia e cola"),
        ("**Ctrl + X** e **Ctrl + V**", "Recorta e cola (move)"),
    ]),
    bl("**Renomear**: **F2**. Ao renomear, cuidado com a extensão: trocar .docx por .pdf **não converte** o arquivo.",
       "**Selecionar**: Ctrl + clique seleciona itens **alternados**; Shift + clique seleciona um **intervalo**; Ctrl + A seleciona **tudo**.",
       "**Nova pasta**: **Ctrl + Shift + N**.",
       "**Propriedades**: **Alt + Enter**. Atributos: **somente leitura** e **oculto**.",
       "**Pesquisa**: aceita curingas (*.pdf) e filtros (tipo:, tamanho:, datamodificação:)."),

    h2("3. Lixeira"),
    bl("Arquivos excluídos de **unidades internas** do computador vão para a **Lixeira** e podem ser **restaurados** ao local original.",
       "**Não vão para a Lixeira**: arquivos excluídos com **Shift + Delete** (exclusão definitiva, com confirmação), os excluídos de **pen drive**, "
       "**cartão de memória** e **pastas de rede**, e os **maiores que a capacidade** configurada para a Lixeira.",
       "A Lixeira tem **tamanho máximo** configurável por unidade. Quando enche, os itens mais antigos são removidos.",
       "Esvaziar a Lixeira remove os arquivos do sistema, mas o espaço só é sobrescrito com o tempo (por isso há programas de recuperação)."),

    h2("4. Atalhos (arquivos .lnk)"),
    p("Um **atalho** é um pequeno arquivo (extensão **.lnk**) que **aponta** para outro arquivo, pasta ou programa. Tem uma **seta** no ícone. "
      "**Excluir o atalho não apaga o original**; se o original for excluído ou movido, o atalho fica **quebrado**."),

    h2("5. Teclas de atalho mais cobradas"),
    tb(["Atalho", "Função"], [0.3, 0.7], [
        ("**Windows**", "Abre o menu Iniciar"),
        ("**Windows + E**", "Abre o Explorador de Arquivos"),
        ("**Windows + D**", "Mostra a área de trabalho (minimiza e restaura tudo)"),
        ("**Windows + L**", "**Bloqueia** o computador (não desliga e não encerra os programas)"),
        ("**Windows + R**", "Abre o Executar"),
        ("**Windows + I**", "Abre as Configurações"),
        ("**Windows + X**", "Menu de link rápido (botão direito no Iniciar)"),
        ("**Windows + V**", "Histórico da área de transferência"),
        ("**Windows + Shift + S**", "Captura de parte da tela (Ferramenta de Captura)"),
        ("**Windows + Tab**", "Visão de tarefas e áreas de trabalho virtuais"),
        ("**Windows + Ctrl + D**", "Cria nova **área de trabalho virtual**"),
        ("**Windows + seta**", "Ajusta (encaixa) a janela na tela"),
        ("**Windows + .** (ponto)", "Painel de emojis"),
        ("**Alt + Tab**", "Alterna entre as janelas abertas"),
        ("**Alt + F4**", "Fecha a janela ou o programa ativo; na área de trabalho, abre o desligar"),
        ("**Ctrl + Shift + Esc**", "Abre direto o **Gerenciador de Tarefas**"),
        ("**Ctrl + Alt + Del**", "Tela de segurança (bloquear, trocar usuário, sair, Gerenciador de Tarefas)"),
        ("**Ctrl + Z / Ctrl + Y**", "Desfazer / refazer"),
        ("**F5**", "Atualizar a janela"),
        ("**Print Screen**", "Copia a tela inteira para a área de transferência (ou abre a captura, conforme a configuração)"),
    ]),

    h2("6. Recursos do sistema"),
    bl("**Configurações** (Windows + I) substituem, aos poucos, o **Painel de Controle**, que ainda existe para opções avançadas.",
       "**Gerenciador de Tarefas**: processos, desempenho, aplicativos de **inicialização**; permite **finalizar** programa travado.",
       "**Segurança do Windows** (Microsoft Defender): antivírus, firewall e proteção contra ransomware nativos.",
       "**BitLocker**: **criptografia de unidade inteira** (edições Pro e superiores). **EFS**: criptografia de arquivos e pastas no NTFS.",
       "**Windows Update**: atualizações do sistema e de segurança.",
       "**OneDrive**: armazenamento em nuvem integrado ao Explorador; com “arquivos sob demanda”, o arquivo aparece na pasta mesmo sem estar baixado.",
       "**Contas**: administrador (instala programas e altera configurações) e padrão (uso comum). O **Controle de Conta de Usuário (UAC)** pede "
       "confirmação para ações administrativas.",
       "**Ponto de restauração**: volta as configurações do sistema a um estado anterior **sem apagar** os arquivos pessoais.",
       "**Bibliotecas**: reúnem conteúdo de várias pastas em uma visão só, sem mover os arquivos."),

    h2("7. Como o Cebraspe cobra"),
    bl("Arrastar entre unidades **copia**; na mesma unidade, **move**.",
       "Pen drive e rede **não** usam a Lixeira; Shift + Delete também não.",
       "Atalho .lnk excluído **não** afeta o original.",
       "Windows + L **bloqueia**; não faz logoff nem desliga.",
       "Trocar a extensão **não** converte o formato do arquivo."),
]

QUIZ = quiz([
    ("C", "No Windows, ao se arrastar um arquivo de uma pasta para outra da mesma unidade, sem pressionar nenhuma tecla, o arquivo é movido.", "Mesma unidade: move."),
    ("E", "Arrastar um arquivo do disco C: para um pen drive, sem pressionar nenhuma tecla, faz que ele seja movido.", "Para outra unidade, copia."),
    ("C", "Arquivos excluídos de um pen drive não são enviados para a Lixeira.", "Exclusão definitiva."),
    ("E", "O atalho Shift + Delete envia o arquivo selecionado para a Lixeira sem pedir confirmação.", "Exclui definitivamente, sem passar pela Lixeira."),
    ("C", "A exclusão de um atalho não afeta o arquivo ao qual ele aponta.", "O atalho é só um ponteiro (.lnk)."),
    ("E", "A combinação Windows + L desliga o computador.", "Bloqueia a sessão."),
    ("C", "A tecla F2 permite renomear o item selecionado no Explorador de Arquivos.", "Atalho clássico."),
    ("E", "Os caracteres hífen e sublinhado não podem ser usados em nomes de arquivos no Windows.", "São permitidos; proibidos: \\ / : * ? \" < > |."),
    ("C", "O sistema de arquivos FAT32 não admite arquivos individuais com mais de 4 GB.", "Limite clássico; NTFS e exFAT superam."),
    ("E", "Alterar a extensão de um arquivo de .docx para .pdf converte o documento para o formato PDF.", "Só muda o nome; não converte."),
    ("C", "A combinação Ctrl + Shift + Esc abre diretamente o Gerenciador de Tarefas do Windows.", "Atalho direto."),
    ("E", "No Windows, os arquivos Contrato.txt e CONTRATO.txt podem coexistir na mesma pasta.", "O Windows não diferencia maiúsculas de minúsculas."),
    ("C", "Ao arrastar um arquivo com a tecla Ctrl pressionada, cria-se uma cópia dele no destino, ainda que na mesma unidade.", "Ctrl força a cópia."),
    ("E", "O BitLocker é o recurso do Windows destinado a compactar arquivos para economizar espaço.", "BitLocker criptografa a unidade inteira."),
    ("C", "A combinação Windows + D exibe a área de trabalho, minimizando as janelas abertas.", "Pressionada de novo, restaura."),
    ("E", "Os pontos de restauração do Windows apagam os documentos pessoais criados após a data escolhida.", "Restauram configurações; preservam arquivos pessoais."),
    ("C", "O histórico da área de transferência pode ser acessado com a combinação Windows + V.", "Precisa estar ativado."),
    ("E", "Para selecionar arquivos não contíguos no Explorador, usa-se Shift + clique em cada arquivo.", "Não contíguos: Ctrl + clique; Shift seleciona intervalo."),
    ("C", "A combinação Windows + Ctrl + D cria uma nova área de trabalho virtual.", "Gerenciadas pela Visão de Tarefas."),
    ("E", "Um arquivo maior que o espaço reservado para a Lixeira é enviado a ela normalmente quando excluído.", "É excluído definitivamente, com aviso."),
], 20)

SOURCES = ["Microsoft, Suporte do Windows: atalhos de teclado, Explorador de Arquivos, Lixeira, BitLocker e OneDrive.", SRC_A]
