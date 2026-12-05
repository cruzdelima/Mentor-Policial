# -- coding: utf-8 --
"""Informática · Editores de texto (Word/Writer) — RESUMO (revisão)."""
from common import *
from info_texto_aprof import TOPIC

MATERIAL = material(
    "info-texto-01", "INFO", TOPIC, "resumo",
    "Editores de texto (Word e Writer)", "Informática · Pacotes de escritório",
    "informatica_editores_texto", "Informatica_Editores_Texto_RESUMO.pdf",
    "Informática  ·  Pacotes de escritório",
    ["Editores de texto:", "Word e Writer"], RES_SUB,
    RES_ITEMS("guias, formatação, quebras, revisão e atalhos"),
    "Tópico do edital: Edição de textos (Word e Writer) — Informática",
    "Base: Suporte do Microsoft 365 e Ajuda do LibreOffice.", 25)

THEORY = [
    exam("O que a banca cobra", "**Atalhos** (Word x Writer), **quebras**, **sumário**, **revisão** e **formatos**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Guias do Word**", "Layout: margens, orientação, colunas, quebras; Design: marca d'água; Referências: sumário e notas; "
         "Correspondências: mala direta; Revisão: ortografia e alterações"),
        ("**Quebras**", "Página: Ctrl + Enter; seção: configurações próprias (paisagem no meio)"),
        ("**Sumário**", "Usa estilos de título; precisa ser atualizado"),
        ("**Pincel**", "Copia só a formatação; duplo clique fixa"),
        ("**Enter x Shift + Enter**", "Novo parágrafo x quebra de linha"),
        ("**Notas**", "Rodapé: pé da página; fim: final do documento"),
        ("**Mala direta**", "Documento principal + fonte de dados"),
        ("**Formatos**", "Word .docx (modelo .dotx); Writer .odt (modelo .ott); ambos exportam PDF"),
        ("**Word (PT)**", "Ctrl + N negrito; Ctrl + S sublinhado; Ctrl + B salvar; Ctrl + T tudo; Ctrl + L localizar; F12 salvar como"),
        ("**Writer**", "Ctrl + B negrito; Ctrl + U sublinhado; Ctrl + S salvar; Ctrl + A tudo; Ctrl + H substituir; F11 estilos; F5 Navegador"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Word: Ctrl + N = **negrito**.",
       "Writer: Ctrl + B = **negrito**.",
       "Word: Ctrl + B = **salvar**.",
       "Paisagem no meio: **seção**.",
       "Sumário: **estilos de título**.",
       "Pincel: **só formatação**.",
       "Writer salva em **.odt**.",
       "F7: **ortografia**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "EDITORES DE TEXTO",
    "rootSub": "Word e Writer",
    "left": [
        {"label": "Guias", "items": ["Layout: margens", "Design: marca", "Referências"]},
        {"label": "Formatação", "items": ["Fonte e parágrafo", "Estilos", "Pincel"]},
        {"label": "Estrutura", "items": ["Quebra de página", "Quebra de seção", "Sumário"]},
        {"label": "Revisão", "items": ["F7: ortografia", "Alterações", "Comentários"]},
    ],
    "right": [
        {"label": "Word (PT)", "items": ["Ctrl + N: negrito", "Ctrl + S: sublinhado", "Ctrl + B: salvar"]},
        {"label": "Writer", "items": ["Ctrl + B: negrito", "Ctrl + U: sublinhado", "Ctrl + S: salvar"]},
        {"label": "Formatos", "items": [".docx e .dotx", ".odt e .ott", "PDF: exporta"]},
        {"label": "Mala direta", "items": ["Principal", "Fonte de dados", "Campos"]},
    ],
}

QUIZ = quiz([
    ("C", "No Word em português, Ctrl + B aciona o comando Salvar.", "Negrito é Ctrl + N."),
    ("E", "No Writer, Ctrl + B aciona o comando Salvar.", "No Writer, Ctrl + B é negrito."),
    ("C", "A quebra de seção permite configurar margens e orientação diferentes em partes do mesmo documento.", "Configuração por seção."),
    ("E", "O Pincel de Formatação copia o texto selecionado para a área de transferência.", "Copia só a formatação."),
    ("C", "O sumário automático é construído a partir dos estilos de título aplicados ao texto.", "Título 1, Título 2..."),
    ("E", "A mala direta dispensa uma fonte de dados.", "Combina documento principal e fonte de dados."),
    ("C", "O formato .odt é o padrão do LibreOffice Writer.", "OpenDocument."),
    ("E", "No Word, a guia Correspondências reúne os recursos de sumário e notas de rodapé.", "Ficam em Referências."),
    ("C", "A tecla F7 inicia a verificação ortográfica no Word e no Writer.", "Atalho comum."),
    ("E", "A combinação Shift + Enter insere quebra de página.", "Insere quebra de linha; página é Ctrl + Enter."),
], 10)

SOURCES = ["Suporte do Microsoft 365 (Word); Ajuda do LibreOffice Writer.", SRC_R]
