# -- coding: utf-8 --
"""Informática · Editores de texto (Word/Writer) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "INFO-04"

MATERIAL = material(
    "info-texto-02", "INFO", TOPIC, "aprofundado",
    "Editores de texto (Word e Writer)", "Informática · Pacotes de escritório",
    "informatica_editores_texto_aprofundado", "Informatica_Editores_Texto_APROFUNDADO.pdf",
    "Informática  ·  Pacotes de escritório",
    ["Editores de texto:", "Word e Writer"],
    ["Interface, formatação, estilos e sumário, quebras, tabelas, revisão, mala direta,",
     "formatos de arquivo e atalhos, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Interface", "guias do Word e menus do Writer"),
     ("02", "Formatação", "caractere, parágrafo, estilos e pincel"),
     ("03", "Estrutura do documento", "quebras, seções, cabeçalho, sumário e notas"),
     ("04", "Revisão e mala direta", "controle de alterações, comentários e correspondências"),
     ("05", "Arquivos e atalhos", "formatos, PDF e as teclas mais cobradas"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Edição de textos (Microsoft Word e LibreOffice Writer) — Informática",
    "Base: Suporte do Microsoft 365 (Word) e Ajuda do LibreOffice Writer.", 120)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra **onde fica cada recurso** (guia do Word, menu do Writer), **o que ele faz** e os **atalhos**, que mudam de um programa "
         "para o outro. O ponto mais traiçoeiro: no Word em português, **Ctrl + N** é negrito e **Ctrl + S** é sublinhado; no Writer, **Ctrl + B** "
         "é negrito e **Ctrl + S** é salvar."),

    h2("1. Interface"),
    p("O **Word** organiza os comandos na **Faixa de Opções** (ribbon), dividida em **guias**; o **Writer** (LibreOffice) usa **menus** tradicionais "
      "(Arquivo, Editar, Exibir, Inserir, Formatar, Estilos, Tabela, Formulário, Ferramentas, Janela, Ajuda), e também pode exibir uma interface em abas."),
    tb(["Guia do Word", "Recursos principais"], [0.22, 0.78], [
        ("**Arquivo**", "Novo, abrir, salvar, salvar como, imprimir, exportar (PDF), informações e opções (modo Backstage)"),
        ("**Página Inicial**", "Área de transferência (pincel), fonte, parágrafo, **estilos**, localizar e substituir"),
        ("**Inserir**", "Folha de rosto, página em branco, **quebra de página**, tabela, imagens, formas, gráfico, link, comentário, "
         "**cabeçalho, rodapé e número de página**, caixa de texto, WordArt, equação, símbolo"),
        ("**Design**", "Temas, cores e fontes do documento, **marca d'água**, cor e bordas da página"),
        ("**Layout**", "**Margens**, **orientação**, **tamanho**, **colunas**, **quebras** (página e seção), hifenização, recuo e espaçamento"),
        ("**Referências**", "**Sumário**, **notas de rodapé** e de fim, citações e bibliografia, legendas, índice remissivo"),
        ("**Correspondências**", "**Mala direta**, envelopes e etiquetas"),
        ("**Revisão**", "Ortografia e gramática, contagem de palavras, **comentários**, **controlar alterações**, comparar, **restringir edição**"),
        ("**Exibir**", "Modos de exibição (leitura, layout de impressão, web, estrutura de tópicos, rascunho), régua, zoom, dividir janela, macros"),
    ]),

    h2("2. Formatação"),
    bl("**Caractere** (fonte): tipo, tamanho, negrito, itálico, sublinhado, tachado, sobrescrito, subscrito, cor, realce, **maiúsculas e minúsculas** "
       "(no Word, **Shift + F3** alterna).",
       "**Parágrafo**: **alinhamento** (esquerda, centro, direita, justificado), **recuos** (primeira linha, deslocamento), **espaçamento** antes, depois e "
       "entre linhas, marcadores e numeração, bordas e sombreamento. No Word, um **parágrafo** termina quando se pressiona **Enter**.",
       "**Shift + Enter**: quebra de **linha** sem criar novo parágrafo (a formatação de parágrafo continua a mesma).",
       "**Pincel de Formatação**: copia a **formatação** (não o texto) de um trecho para outro. Clique simples aplica uma vez; **duplo clique** "
       "mantém o pincel ativo para várias aplicações.",
       "**Estilos**: conjuntos de formatação com nome (Normal, Título 1, Título 2). Alterar o estilo atualiza todo o texto que o usa. No Writer, a janela "
       "de estilos abre com **F11**.",
       "**Mostrar tudo** (botão ¶ do Word; no Writer, **Ctrl + F10**): exibe marcas de formatação ocultas (parágrafos, espaços, tabulações)."),

    h2("3. Estrutura do documento"),
    bl("**Quebra de página** (**Ctrl + Enter** no Word e no Writer): começa nova página.",
       "**Quebra de seção**: divide o documento em partes com **configurações próprias** de página (orientação, margens, colunas, cabeçalho e "
       "numeração diferentes). É o recurso para ter uma página em paisagem no meio de um documento em retrato.",
       "**Cabeçalho e rodapé**: repetem-se em todas as páginas da seção; podem ser diferentes na primeira página e em páginas pares e ímpares.",
       "**Sumário automático**: gerado a partir dos **estilos de título** (Título 1, Título 2...). Não se atualiza sozinho a cada edição: é preciso "
       "**atualizar** o sumário (no Word, botão Atualizar Sumário ou F9).",
       "**Nota de rodapé** fica no pé da **página**; **nota de fim**, no final do **documento** ou da seção.",
       "**Colunas** (Layout > Colunas): texto em estilo jornal; **quebra de coluna** força a passagem para a coluna seguinte.",
       "**Tabelas**: inserir linhas e colunas, **mesclar** e **dividir** células, repetir linha de cabeçalho, converter texto em tabela, classificar e "
       "fazer contas simples (=SUM(ABOVE) no Word).",
       "**Navegador** do Writer (**F5**) e **Painel de Navegação** do Word (Ctrl + L abre a busca): saltam entre títulos, tabelas e imagens."),

    h2("4. Revisão, proteção e mala direta"),
    bl("**Controlar Alterações** (Word: Revisão; Writer: Editar > Rastrear alterações): registra inserções e exclusões, com autor, para "
       "**aceitar** ou **rejeitar** depois.",
       "**Comentários**: anotações à margem, sem alterar o texto.",
       "**Comparar** documentos: mostra as diferenças entre duas versões.",
       "**Ortografia e gramática**: **F7** (Word e Writer). Sublinhado **vermelho** ondulado = possível erro de ortografia; azul (Word) = gramática.",
       "**Proteção**: senha para abrir ou para modificar; **restringir edição**; marcar como final.",
       "**Mala direta**: combina um **documento principal** (carta, etiqueta, envelope) com uma **fonte de dados** (planilha, lista de contatos, banco "
       "de dados), gerando uma cópia personalizada para cada registro, por meio de **campos de mesclagem**."),

    h2("5. Formatos de arquivo"),
    tb(["Formato", "Uso"], [0.22, 0.78], [
        ("**.docx**", "Padrão do Word desde 2007 (Office Open XML)"),
        ("**.doc**", "Formato antigo do Word (97 a 2003)"),
        ("**.dotx**", "**Modelo** do Word (.dotm com macros; .docm: documento com macros)"),
        ("**.odt**", "Padrão do Writer (**ODF**, OpenDocument, norma ISO); **.ott** é o modelo"),
        ("**.rtf** e **.txt**", "Texto formatado simples / texto puro, sem formatação"),
        ("**.pdf**", "Formato de documento portátil: Word e Writer **exportam** para PDF nativamente; o Word também abre e edita PDF"),
    ]),
    p("O Word abre e salva .odt; o Writer abre e salva .docx. Pode haver pequenas perdas de formatação na conversão."),

    h2("6. Atalhos mais cobrados"),
    tb(["Ação", "Word (português)", "Writer"], [0.32, 0.34, 0.34], [
        ("Negrito", "**Ctrl + N**", "**Ctrl + B**"),
        ("Itálico", "Ctrl + I", "Ctrl + I"),
        ("Sublinhado", "**Ctrl + S**", "**Ctrl + U**"),
        ("Salvar", "**Ctrl + B**", "**Ctrl + S**"),
        ("Novo documento", "Ctrl + O", "Ctrl + N"),
        ("Abrir", "Ctrl + A", "Ctrl + O"),
        ("Selecionar tudo", "Ctrl + T", "Ctrl + A"),
        ("Imprimir", "Ctrl + P", "Ctrl + P"),
        ("Localizar", "Ctrl + L", "Ctrl + F"),
        ("Substituir", "Ctrl + U", "Ctrl + H"),
        ("Centralizar", "Ctrl + E", "Ctrl + E"),
        ("Justificar", "Ctrl + J", "Ctrl + J"),
        ("Alinhar à esquerda / direita", "Ctrl + Q / Ctrl + G", "Ctrl + L / Ctrl + R"),
        ("Quebra de página", "Ctrl + Enter", "Ctrl + Enter"),
        ("Ortografia", "F7", "F7"),
        ("Salvar como", "F12", "Ctrl + Shift + S"),
        ("Hiperlink", "Ctrl + K", "Ctrl + K"),
        ("Desfazer / refazer", "Ctrl + Z / Ctrl + Y", "Ctrl + Z / Ctrl + Y"),
    ]),
    nt("O Word em inglês usa Ctrl + B (bold) para negrito e Ctrl + S para salvar, como o Writer. Se o item não disser a versão, considere o Word em "
       "português, que é o cobrado pelas bancas brasileiras."),

    h2("7. Como o Cebraspe cobra"),
    bl("Atalhos trocados entre Word e Writer (Ctrl + S, Ctrl + N, Ctrl + B).",
       "Quebra de **seção** x quebra de **página** (orientação diferente exige seção).",
       "Sumário depende dos **estilos de título** e precisa ser **atualizado**.",
       "Pincel copia **formatação**, não conteúdo.",
       "Mala direta: documento principal + fonte de dados."),
]

QUIZ = quiz([
    ("C", "No Microsoft Word em português, a combinação Ctrl + N aplica negrito ao texto selecionado.", "No Writer, é Ctrl + B."),
    ("E", "No LibreOffice Writer, a combinação Ctrl + S aplica sublinhado ao texto selecionado.", "No Writer, Ctrl + S salva; sublinhado é Ctrl + U."),
    ("C", "Para que apenas uma página de um documento do Word fique em orientação paisagem, é necessário inserir quebras de seção.",
     "A orientação é configuração da seção."),
    ("E", "O sumário automático do Word é gerado com base no tamanho da fonte dos parágrafos.", "Baseia-se nos estilos de título."),
    ("C", "O Pincel de Formatação copia a formatação de um trecho e a aplica a outro, sem copiar o texto.", "Duplo clique mantém ativo."),
    ("E", "A combinação Shift + Enter cria um novo parágrafo.", "Cria quebra de linha no mesmo parágrafo."),
    ("C", "A mala direta combina um documento principal com uma fonte de dados para gerar documentos personalizados.", "Campos de mesclagem."),
    ("E", "O formato padrão de documentos do LibreOffice Writer é o .docx.", "É o .odt (ODF)."),
    ("C", "Tanto o Word quanto o Writer permitem exportar documentos diretamente para PDF.", "Recurso nativo."),
    ("E", "No Word, os recursos de margens, orientação e colunas ficam na guia Revisão.", "Ficam na guia Layout."),
    ("C", "O recurso Controlar Alterações registra as modificações feitas no documento, que podem ser aceitas ou rejeitadas posteriormente.",
     "Guia Revisão."),
    ("E", "A nota de fim é exibida no rodapé da página em que foi inserida a referência.", "Fica no final do documento ou da seção."),
    ("C", "No Word, a tecla F7 inicia a verificação de ortografia e gramática.", "Também no Writer."),
    ("E", "A marca d'água é inserida no Word por meio da guia Correspondências.", "Fica na guia Design."),
    ("C", "A combinação Ctrl + Enter insere quebra de página tanto no Word quanto no Writer.", "Atalho comum."),
    ("E", "Após a inclusão de novos títulos, o sumário automático do Word é atualizado sozinho, sem nenhuma ação do usuário.",
     "É preciso atualizar o campo."),
    ("C", "O arquivo com extensão .dotx é um modelo do Word.", "Base para novos documentos."),
    ("E", "No Writer, a tecla F5 abre a janela de estilos.", "F5 abre o Navegador; estilos: F11."),
    ("C", "No Word em português, Ctrl + L abre o recurso de localização de texto.", "No Writer, Ctrl + F."),
    ("E", "O cabeçalho de um documento do Word é necessariamente idêntico em todas as páginas.", "Pode variar na primeira página, pares, ímpares e por seção."),
], 20)

SOURCES = ["Suporte do Microsoft 365: atalhos de teclado do Word, quebras de seção, sumário, mala direta; Ajuda do LibreOffice Writer.", SRC_A]
