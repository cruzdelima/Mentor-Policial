# -- coding: utf-8 --
"""Informática · Apresentações (PowerPoint e Impress) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:apresentacoes-powerpoint-e-impress"

TOPIC_BM = "CBMPE26_TEN:apresentacoes-powerpoint-e-impress"

MATERIAL = material(
    "info-apresentacoes-02", "INFO", TOPIC, "aprofundado",
    "Apresentações (PowerPoint e Impress)", "Informática · Editores de apresentação",
    "informatica_apresentacoes_aprofundado", "Informatica_Apresentacoes_PowerPoint_Impress_APROFUNDADO.pdf",
    "Informática  ·  Microsoft Office 2019 e LibreOffice 7",
    ["Apresentações:", "PowerPoint e Impress"],
    ["Formatos de arquivo, modos de exibição, slide mestre, layouts e temas, transições e animações, apresentação de slides,",
     "modo do apresentador e exportação, com 20 questões no estilo Cebraspe."],
    [("01", "Conceitos e formatos", ".pptx, .ppsx, .potx, .odp e .otp"),
     ("02", "Modos de exibição", "Normal, Classificação, Anotações, Leitura e Mestres"),
     ("03", "Slides, layouts e temas", "slide mestre, cabeçalho e rodapé, tamanho"),
     ("04", "Transições e animações", "a diferença que a banca cobra"),
     ("05", "Apresentação de slides", "F5, Shift + F5, ocultar slide, modo do apresentador"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Apresentações (PowerPoint e Impress) — Informática",
    "Base: documentação oficial da Microsoft (PowerPoint 2019) e ajuda do LibreOffice 7 (Impress).", 75)

MATERIAL["topicIds"].append(TOPIC_BM)

THEORY = [
    exam("Como estudar este material",
         "As questões mais comuns: **transição** (efeito **entre slides**) x **animação** (efeito **em objetos** dentro do slide); **F5** (do início) x "
         "**Shift + F5** (do slide atual); o **slide mestre** (muda o visual de todos os slides de uma vez); **ocultar slide** (fica no arquivo, mas não "
         "aparece na apresentação); e as **extensões** de arquivo de cada programa."),

    h2("1. Conceitos e formatos de arquivo"),
    tb(["Arquivo", "PowerPoint 2019", "Impress (LibreOffice 7)"], [0.3, 0.35, 0.35], [
        ("Apresentação padrão", "**.pptx**", "**.odp** (formato ODF)"),
        ("Modelo", "**.potx**", "**.otp**"),
        ("Abre direto em apresentação", "**.ppsx**", "—"),
        ("Com macros", "**.pptm**", "—"),
        ("Versão antiga (97-2003)", "**.ppt**", "—"),
    ]),
    bl("O **Impress abre e salva** arquivos do PowerPoint (.pptx e .ppt), e o PowerPoint abre arquivos **.odp**; formatações complexas podem mudar na "
       "conversão.",
       "Ambos **exportam para PDF**: no PowerPoint, **Arquivo > Exportar > Criar PDF/XPS**; no Impress, **Arquivo > Exportar como PDF**. O PowerPoint também "
       "**cria vídeo** da apresentação (Arquivo > Exportar > Criar um Vídeo)."),

    h2("2. Modos de exibição"),
    tb(["PowerPoint (guia Exibir)", "Impress (menu Exibir)", "Para que serve"], [0.32, 0.3, 0.38], [
        ("**Normal**", "**Normal**", "Edição do slide, com miniaturas e painel de anotações"),
        ("**Modo de Exibição de Estrutura de Tópicos**", "**Estrutura de tópicos**", "Edita apenas os **textos** (títulos e tópicos)"),
        ("**Classificação de Slides**", "**Organizador de slides**", "Miniaturas para **reordenar**, copiar e excluir slides"),
        ("**Anotações**", "**Notas**", "Slide com as **anotações do orador** abaixo"),
        ("**Modo de Exibição de Leitura**", "—", "Apresentação dentro da janela do programa"),
        ("**Slide Mestre**, Folheto Mestre, Anotações Mestras", "**Slide mestre**, Notas mestre, Folheto mestre", "Modelos que controlam a aparência de todos os slides, folhetos e notas"),
    ]),

    h2("3. Slides, layouts, temas e mestre"),
    bl("**Novo slide**: no PowerPoint, **Ctrl + M** ou Página Inicial > Novo Slide; no Impress, **Slide > Novo slide**.",
       "**Layout** é a disposição dos espaços reservados no slide (Título; Título e Conteúdo; Duas Partes; Em branco...).",
       "**Temas** (guia **Design**) aplicam cores, fontes e efeitos combinados; **variantes** mudam a paleta do tema.",
       "**Tamanho do slide** (Design > Tamanho do Slide): **Widescreen 16:9** é o padrão; também há **Padrão 4:3** e tamanhos personalizados.",
       "O **slide mestre** guarda o modelo de formatação: uma alteração nele (logotipo, fonte do título, plano de fundo) **reflete em todos os slides** "
       "baseados nele.",
       "**Cabeçalho e rodapé** (Inserir > Cabeçalho e Rodapé): nos **slides**, há **data e hora**, **número do slide** e **rodapé**; o **cabeçalho** existe "
       "apenas em **anotações e folhetos**. É possível **não mostrar no slide de título**."),
    trap("Pegadinha: mudar um slide x mudar todos",
         "Formatar um slide no modo **Normal** muda **só aquele slide**. Para mudar **todos** de uma vez, use o **slide mestre** ou aplique um **tema**."),

    h2("4. Transições x animações"),
    tb(["", "Transição", "Animação"], [0.2, 0.4, 0.4], [
        ("**O que é**", "Efeito na **passagem de um slide para outro**", "Efeito aplicado a um **objeto** (texto, imagem, forma) dentro do slide"),
        ("**Onde fica**", "PowerPoint: guia **Transições**; Impress: **Slide > Transição de slides**", "PowerPoint: guia **Animações** e **Painel de Animação**; Impress: painel **Animação**"),
        ("**Opções**", "Som, duração, avançar **ao clicar** ou **após** um tempo, **Aplicar a todos**", "Tipos: **entrada**, **ênfase**, **saída** e **trajetória** (caminho de movimento)"),
    ]),
    bl("A ordem e o início das animações (**ao clicar**, **com a anterior**, **após a anterior**) são ajustados no **Painel de Animação**.",
       "O **Pincel de Animação** copia a animação de um objeto para outro."),

    h2("5. Apresentação de slides"),
    tb(["Ação", "Como fazer"], [0.4, 0.6], [
        ("Iniciar do **primeiro** slide", "**F5** (PowerPoint e Impress)"),
        ("Iniciar do slide **atual**", "**Shift + F5** (PowerPoint e Impress)"),
        ("Avançar / voltar", "Clique, Enter, Espaço, seta para a direita, **N** / Backspace, seta para a esquerda, **P**"),
        ("Ir para um slide", "Digitar o **número** e **Enter**"),
        ("Tela preta / branca (PowerPoint)", "**B** ou ponto / **W** ou vírgula"),
        ("Encerrar", "**Esc**"),
    ]),
    bl("**Ocultar slide**: o slide **continua no arquivo** e aparece na edição, mas é **pulado** na apresentação.",
       "**Modo de Exibição do Apresentador**: no monitor do orador, mostra o slide atual, o **próximo slide**, as **anotações** e o **tempo**; o público vê só "
       "o slide.",
       "**Testar Intervalos** (ensaiar) grava o tempo de cada slide; **Gravar** registra narração e anotações a tinta.",
       "**Configurar Apresentação**: apresentada por um **orador** (tela inteira), **navegada por indivíduo** (janela) ou **apresentada em quiosque** (tela "
       "inteira, reinicia sozinha).",
       "**Apresentação personalizada**: mostra só uma seleção de slides, na ordem escolhida, sem alterar o arquivo.",
       "**Hiperlinks** e **botões de ação** levam a outro slide, arquivo ou página da web."),

    h2("6. Como o Cebraspe cobra"),
    bl("Transição: **entre** slides; animação: **objetos**.",
       "**F5** do início; **Shift + F5** do atual.",
       "Slide **mestre** muda todos os slides.",
       "Slide **oculto** fica no arquivo.",
       "**.pptx** (PowerPoint) x **.odp** (Impress); **.ppsx** abre direto na apresentação.",
       "Cabeçalho: só em **anotações e folhetos**."),
]

QUIZ = quiz([
    ("C", "No PowerPoint 2019, o formato padrão de gravação de uma apresentação é o .pptx.", "Formato Open XML."),
    ("E", "O formato nativo de apresentação do LibreOffice Impress é o .ods.", "É .odp; .ods é planilha do Calc."),
    ("C", "O LibreOffice Impress permite abrir e salvar apresentações no formato do PowerPoint.", "Compatibilidade com .pptx e .ppt."),
    ("E", "Arquivos com extensão .potx são apresentações que se abrem diretamente no modo de apresentação de slides.", ".potx é modelo; .ppsx abre direto na apresentação."),
    ("C", "No PowerPoint, o modo de exibição Classificação de Slides exibe miniaturas dos slides, facilitando a sua reorganização.", "Guia Exibir."),
    ("E", "O modo de exibição Anotações é utilizado para editar o slide mestre da apresentação.", "Anotações mostra o slide com as notas do orador."),
    ("C", "Alterações feitas no slide mestre refletem-se em todos os slides baseados nele.", "Modelo de formatação."),
    ("E", "Para alterar a fonte dos títulos de todos os slides de uma vez, o usuário deve editar cada slide no modo Normal.", "Use o slide mestre ou o tema."),
    ("C", "Transição é o efeito aplicado na passagem de um slide para outro durante a apresentação.", "Guia Transições."),
    ("E", "Animação é o efeito exibido na passagem de um slide para o slide seguinte.", "Isso é transição; animação é aplicada a objetos."),
    ("C", "No PowerPoint, as animações podem ser de entrada, ênfase, saída ou trajetória.", "Tipos de animação."),
    ("E", "A transição de slides só pode ser aplicada individualmente, não sendo possível aplicá-la a todos os slides de uma vez.", "Há o botão Aplicar a Todos."),
    ("C", "No PowerPoint e no Impress, a tecla F5 inicia a apresentação a partir do primeiro slide.", "F5."),
    ("E", "A combinação Shift + F5 inicia a apresentação a partir do primeiro slide, independentemente do slide selecionado.", "Inicia do slide atual."),
    ("C", "Um slide oculto permanece no arquivo, mas não é exibido durante a apresentação de slides.", "Ocultar Slide."),
    ("E", "Ocultar um slide equivale a excluí-lo do arquivo da apresentação.", "Ele continua no arquivo."),
    ("C", "O modo de exibição do apresentador permite ao orador ver as anotações e o próximo slide, enquanto o público vê apenas o slide atual.", "Presenter View."),
    ("E", "No PowerPoint, o cabeçalho pode ser exibido nos slides, assim como o rodapé.", "Cabeçalho só em anotações e folhetos."),
    ("C", "O PowerPoint 2019 permite exportar a apresentação como arquivo PDF.", "Arquivo > Exportar."),
    ("E", "Durante a apresentação de slides no PowerPoint, a tecla Esc avança para o slide seguinte.", "Esc encerra a apresentação."),
], 20)

SOURCES = ["Suporte da Microsoft: PowerPoint 2019 (modos de exibição, transições, animações e atalhos de teclado).",
           "Ajuda do LibreOffice 7: Impress.", SRC_A]
