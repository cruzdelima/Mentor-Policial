# -- coding: utf-8 --
"""Informática · Hardware e software: conceitos básicos — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "INFO-01"

MATERIAL = material(
    "info-hardware-02", "INFO", TOPIC, "aprofundado",
    "Hardware e software: conceitos básicos", "Informática · Fundamentos",
    "informatica_hardware_aprofundado", "Informatica_Hardware_Software_APROFUNDADO.pdf",
    "Informática  ·  Fundamentos",
    ["Hardware", "e software"],
    ["Processador, memórias, armazenamento, periféricos, unidades de medida, tipos de software",
     "e licenças, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Arquitetura", "processador, barramentos e placa-mãe"),
     ("02", "Memórias", "registradores, cache, RAM, ROM e armazenamento"),
     ("03", "Periféricos e medidas", "entrada, saída, mistos; bit, byte e múltiplos"),
     ("04", "Software", "básico, aplicativo, utilitário, firmware e licenças"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Conceitos básicos de hardware e software — Informática",
    "Base: Tanenbaum, Organização estruturada de computadores; Free Software Foundation (definição de software livre).", 90)

THEORY = [
    exam("Como estudar este material",
         "Assunto curto, mas presente em quase toda prova como porta de entrada da Informática. A banca cobra **hierarquia de memória** "
         "(velocidade, custo e volatilidade), **função de cada componente**, **unidades de medida** e **tipos de licença de software**. "
         "Decore as comparações: são elas que viram itens."),

    h2("1. Hardware e software"),
    p("**Hardware** é a parte física do computador: tudo o que se pode tocar (processador, memória, disco, teclado, monitor). **Software** é a parte "
      "lógica: os programas, conjuntos de instruções que dizem ao hardware o que fazer. Entre os dois está o **firmware**, software gravado em um chip "
      "do próprio hardware (por exemplo, o firmware da placa-mãe, o BIOS ou o UEFI)."),
    p("O modelo clássico de computador é o de **von Neumann**: dados e programas ficam na **mesma memória**, e o processador busca, decodifica e executa "
      "as instruções uma após a outra (ciclo **busca-decodificação-execução**)."),

    h2("2. Processador (CPU)"),
    p("A **CPU** (Unidade Central de Processamento) executa as instruções dos programas. Tem três partes:"),
    tb(["Parte", "Função"], [0.3, 0.7], [
        ("**Unidade de Controle (UC)**", "Busca as instruções na memória, decodifica e coordena a execução, gerando os sinais de controle"),
        ("**Unidade Lógica e Aritmética (ULA)**", "Faz as operações aritméticas (soma, subtração) e lógicas (E, OU, comparação)"),
        ("**Registradores**", "Memórias internas da CPU, as **mais rápidas** e de **menor capacidade** do computador"),
    ]),
    bl("**Clock**: frequência de operação, medida em **hertz** (GHz = bilhões de ciclos por segundo). Clock maior não garante, sozinho, desempenho maior.",
       "**Núcleos (cores)**: processadores independentes no mesmo chip; permitem executar tarefas em paralelo.",
       "**32 x 64 bits**: tamanho da palavra processada. Sistemas de 32 bits endereçam, em regra, até **4 GB** de RAM; os de 64 bits, muito mais.",
       "**GPU**: processador gráfico, especializado em cálculos paralelos (imagens, vídeos e também inteligência artificial)."),

    h2("3. Hierarquia de memória"),
    p("Quanto **mais perto** do processador, **mais rápida, mais cara e menor** é a memória. A pirâmide, do topo para a base:"),
    tb(["Memória", "Características"], [0.28, 0.72], [
        ("**Registradores**", "Dentro da CPU; as mais rápidas e as menores"),
        ("**Cache** (L1, L2, L3)", "Memória **SRAM**, rápida, entre a CPU e a RAM; guarda o que o processador usa com frequência. **Volátil**"),
        ("**RAM** (principal)", "Memória de **trabalho**: guarda programas e dados **em uso**. **Volátil**: perde o conteúdo sem energia. Em geral **DRAM**"),
        ("**ROM**", "Memória **não volátil**, de leitura (em regra), com o firmware de inicialização. Hoje regravável (flash)"),
        ("**Armazenamento** (secundária)", "HD, SSD, pen drive, cartão, mídias ópticas: **não volátil**, grande capacidade, mais lenta"),
    ]),
    bl("**RAM** = Random Access Memory (acesso aleatório): qualquer posição é acessada no mesmo tempo. **Não** significa memória “de leitura”.",
       "**Memória virtual**: o sistema operacional usa parte do **disco** como extensão da RAM (arquivo de paginação ou swap). É **mais lenta** que a RAM.",
       "**HD** (disco rígido): pratos magnéticos e partes móveis. **SSD**: memória **flash**, sem partes móveis, mais rápido e resistente a impactos.",
       "**Mídias ópticas**: CD (cerca de 700 MB), DVD (4,7 GB em camada simples) e Blu-ray (25 GB por camada), gravadas e lidas por laser."),
    key("Ponto-chave",
        "Volátil: **registradores, cache e RAM**. Não volátil: **ROM, HD, SSD, pen drive, mídias ópticas**. Se o item disser que a RAM guarda os dados "
        "depois que o computador é desligado, está **errado**."),

    h2("4. Placa-mãe e barramentos"),
    p("A **placa-mãe** interliga todos os componentes. Os **barramentos** são as vias de comunicação: de **dados**, de **endereços** e de **controle**. "
      "Interfaces comuns: **SATA** (discos), **NVMe** sobre **PCI Express** (SSDs mais rápidos), **PCIe** (placas de vídeo), **USB** (periféricos externos, "
      "com conexão **a quente**, sem desligar o computador) e **HDMI** e **DisplayPort** (vídeo e áudio digitais)."),
    p("Na inicialização, o firmware (**BIOS** ou o sucessor **UEFI**) faz o **POST** (teste dos componentes) e carrega o sistema operacional. O **SETUP** "
      "é o programa de configuração do firmware; as configurações ficam guardadas em memória mantida pela bateria da placa-mãe (CMOS)."),

    h2("5. Periféricos"),
    tb(["Tipo", "Exemplos"], [0.22, 0.78], [
        ("**Entrada**", "Teclado, mouse, scanner, microfone, webcam, leitor de código de barras, leitor biométrico"),
        ("**Saída**", "Monitor, impressora, caixa de som, projetor"),
        ("**Entrada e saída** (mistos)", "**Tela sensível ao toque**, impressora multifuncional, modem, placa de rede, **pen drive e HD externo** "
         "(armazenamento: lê e grava)"),
    ]),

    h2("6. Unidades de medida"),
    bl("**Bit** (binary digit): a menor unidade, 0 ou 1. **Byte** = **8 bits** (representa um caractere em codificações simples).",
       "Na convenção usada pelas bancas, cada múltiplo vale **1.024** vezes o anterior: 1 KB = 1.024 bytes; 1 MB = 1.024 KB; 1 GB = 1.024 MB; "
       "1 TB = 1.024 GB.",
       "Pelo padrão IEC, os múltiplos binários se escrevem KiB, MiB, GiB; KB, MB, GB no SI valem potências de 1.000. Por isso um HD “de 1 TB” aparece "
       "com cerca de 931 GB no sistema.",
       "Velocidade de transmissão usa **bits por segundo** (Mbps), com **b minúsculo**; tamanho de arquivo usa **bytes** (MB), com **B maiúsculo**. "
       "Uma internet de 100 Mbps baixa, no máximo, cerca de 12,5 MB por segundo."),

    h2("7. Software"),
    tb(["Categoria", "O que é", "Exemplos"], [0.2, 0.45, 0.35], [
        ("**Básico** (de sistema)", "Controla o hardware e serve de base para os demais", "Sistema operacional, drivers, firmware"),
        ("**Aplicativo**", "Atende a uma tarefa do usuário", "Editor de texto, planilha, navegador"),
        ("**Utilitário**", "Manutenção e apoio ao sistema", "Antivírus, compactador, desfragmentador, backup"),
        ("**Linguagens e tradutores**", "Criam e traduzem programas", "Compilador, interpretador"),
    ]),
    bl("**Sistema operacional**: gerencia processador, memória, arquivos e dispositivos e oferece a interface ao usuário. Seu núcleo é o **kernel**.",
       "**Driver**: software que permite ao sistema operacional comunicar-se com um dispositivo específico.",
       "**Compilador** traduz o programa inteiro antes da execução, gerando um executável; **interpretador** traduz e executa instrução por instrução."),

    h2("8. Licenças de software"),
    tb(["Licença", "Características"], [0.24, 0.76], [
        ("**Software livre**", "Garante as **4 liberdades** (FSF): **executar** para qualquer fim, **estudar** e adaptar (exige acesso ao código-fonte), "
         "**redistribuir** cópias e **distribuir versões modificadas**. **Pode ser vendido**: livre não é sinônimo de gratuito"),
        ("**Código aberto** (open source)", "Código-fonte disponível, conforme os critérios da OSI; foco no modelo de desenvolvimento"),
        ("**Copyleft** (ex.: GPL)", "Obriga que as versões derivadas mantenham a mesma licença livre"),
        ("**Freeware**", "Gratuito, mas o código, em regra, é **fechado**; não é necessariamente livre"),
        ("**Shareware** (demo, trial)", "Distribuído para avaliação, com limite de tempo ou de recursos"),
        ("**Proprietário**", "Uso, cópia e modificação restritos pelo titular; código fechado"),
        ("**Domínio público**", "Sem direitos autorais patrimoniais protegidos"),
    ]),
    trap("Pegadinha clássica",
         "“Todo software livre é gratuito” e “todo software gratuito é livre” são **errados**. O Linux e o LibreOffice são livres; um freeware pode ter "
         "código fechado; e um software livre pode ser comercializado."),

    h2("9. Como o Cebraspe cobra"),
    bl("Compara memórias: velocidade, custo, capacidade e **volatilidade**.",
       "Troca a função das partes da CPU (UC x ULA).",
       "Confunde memória virtual com cache, ou RAM com ROM.",
       "Classifica periféricos (o pen drive é de entrada e saída; a tela touch também).",
       "Explora as licenças: software livre pode ser pago; freeware não é livre."),
]

QUIZ = quiz([
    ("C", "Os registradores são as memórias de maior velocidade do computador e ficam no interior do processador.", "Topo da hierarquia de memória."),
    ("E", "A unidade lógica e aritmética é responsável por buscar as instruções na memória e decodificá-las.", "Isso é função da unidade de controle."),
    ("C", "A memória RAM é volátil: seu conteúdo se perde quando o equipamento é desligado.", "Por isso os arquivos precisam ser salvos no armazenamento."),
    ("E", "A memória cache é uma área do disco rígido usada como extensão da memória principal.", "Isso é memória virtual. A cache é SRAM, entre CPU e RAM."),
    ("C", "O SSD não possui partes móveis e, em geral, oferece acesso mais rápido que o HD.", "Usa memória flash."),
    ("E", "Um byte é formado por dez bits.", "Um byte tem 8 bits."),
    ("C", "O pen drive é classificado como dispositivo de entrada e saída de dados.", "Lê e grava."),
    ("E", "Todo software livre deve ser distribuído gratuitamente.", "Software livre pode ser vendido."),
    ("C", "O driver é o software que permite ao sistema operacional comunicar-se com determinado dispositivo de hardware.", "Software básico."),
    ("E", "O BIOS e o UEFI são exemplos de software aplicativo.", "São firmwares, software básico gravado na placa-mãe."),
    ("C", "Em um computador, quanto mais próxima do processador está a memória, maior tende a ser seu custo por byte e menor sua capacidade.",
     "Pirâmide da hierarquia de memória."),
    ("E", "A sigla RAM indica que essa memória permite apenas operações de leitura.", "Random Access Memory: acesso aleatório, leitura e escrita."),
    ("C", "Uma conexão de internet de 100 Mbps transfere, no máximo, cerca de 12,5 megabytes por segundo.", "100 ÷ 8 = 12,5."),
    ("E", "O software freeware assegura ao usuário acesso ao código-fonte e liberdade para modificá-lo.", "Freeware é gratuito; o código costuma ser fechado."),
    ("C", "A memória ROM é não volátil e armazena, em regra, o firmware responsável pela inicialização do computador.", "BIOS ou UEFI."),
    ("E", "A memória virtual é mais rápida que a memória RAM, pois utiliza o disco rígido.", "É mais lenta, justamente por usar o disco."),
    ("C", "A licença GPL é exemplo de copyleft, pois exige que as obras derivadas mantenham a mesma licença.", "Licença livre com copyleft."),
    ("E", "A tela sensível ao toque é periférico exclusivamente de saída.", "É de entrada e saída."),
    ("C", "O compilador traduz o programa-fonte inteiro e gera um código executável, ao passo que o interpretador traduz e executa instrução por instrução.",
     "Diferença clássica."),
    ("E", "Antivírus e compactadores de arquivos são exemplos de software básico.", "São utilitários."),
], 20)

SOURCES = ["Tanenbaum, Organização estruturada de computadores; Free Software Foundation, “O que é o software livre?”.", SRC_A]
