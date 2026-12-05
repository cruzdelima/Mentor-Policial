# -- coding: utf-8 --
"""Informática · Planilhas (Excel/Calc) — RESUMO (revisão)."""
from common import *
from info_planilhas_aprof import TOPIC

TAB = ("**Planilha de apoio**\n"
       "A1: 10 · B1: 4\n"
       "A2: 20 · B2: texto\n"
       "A3: 30 · B3: (vazia)")

MATERIAL = material(
    "info-planilhas-01", "INFO", TOPIC, "resumo",
    "Planilhas eletrônicas (Excel e Calc)", "Informática · Pacotes de escritório",
    "informatica_planilhas", "Informatica_Planilhas_RESUMO.pdf",
    "Informática  ·  Pacotes de escritório",
    ["Planilhas:", "Excel e Calc"], RES_SUB,
    RES_ITEMS("referências, precedência, funções e erros"),
    "Tópico do edital: Planilhas eletrônicas (Excel e Calc) — Informática",
    "Base: Suporte do Microsoft 365 e Ajuda do LibreOffice.", 30)

THEORY = [
    exam("O que a banca cobra", "**Resultado de fórmulas**, **cópia com $**, **funções** e **erros**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Separadores**", "A1:B3 intervalo (até); A1;B3 união (e) e argumentos"),
        ("**Precedência**", "( ) > negação > % > ^ > * / > + - > & > comparação; =-2^2 dá 4"),
        ("**Referências**", "A1 relativa; $A$1 absoluta; $A1 e A$1 mistas; F4 alterna (Calc: Shift + F4)"),
        ("**Outra planilha**", "Excel Plan2!A1; Calc Planilha2.A1"),
        ("**Contagem**", "CONT.NÚM: números; CONT.VALORES: não vazias; CONTAR.VAZIO; CONT.SE: critério"),
        ("**Condicionais**", "SE(teste; v; f); SOMASE(int; crit; soma); E exige todos; OU basta um"),
        ("**Busca**", "PROCV: 1ª coluna, 0 = exata; PROCH: 1ª linha; PROCX: qualquer direção"),
        ("**Estatística**", "MÉDIA ignora vazias e textos; MED mediana; MODO; MAIOR(int; k)"),
        ("**Erros**", "#DIV/0! zero; #N/D não achou; #NOME? função errada; #REF! célula excluída; #VALOR! tipo; ###### coluna estreita"),
        ("**Alça**", "Sequências (Jan, Fev); Excel: número só copia (Ctrl gera sequência)"),
        ("**Dados**", "Filtro oculta; validação restringe; formatação condicional; tabela dinâmica resume"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("**:** intervalo; **;** união.",
       "**$** fixa o que vem depois.",
       "=2+3*4 = **14**.",
       "=-2^2 = **4**.",
       "CONT.VALORES: **não vazias**.",
       "PROCV sem achar: **#N/D**.",
       "###### = **coluna estreita**.",
       "Filtro **oculta**, não apaga."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PLANILHAS",
    "rootSub": "Excel e Calc",
    "left": [
        {"label": "Estrutura", "items": ["Célula: B3", "A1:B3: intervalo", "A1;B3: união"]},
        {"label": "Referências", "items": ["Relativa: A1", "Absoluta: $A$1", "Mista: $A1"]},
        {"label": "Precedência", "items": ["Negação", "%, ^", "* / + -"]},
        {"label": "Erros", "items": ["#DIV/0!", "#REF!", "#N/D"]},
    ],
    "right": [
        {"label": "Contagem", "items": ["CONT.NÚM", "CONT.VALORES", "CONT.SE"]},
        {"label": "Condicionais", "items": ["SE", "SOMASE", "E, OU"]},
        {"label": "Busca", "items": ["PROCV", "PROCH", "PROCX"]},
        {"label": "Dados", "items": ["Filtro: oculta", "Validação", "Dinâmica"]},
    ],
}

QUIZ = quiz([
    ("C", "Considerando a planilha de apoio, =CONT.NÚM(A1:B3) retorna 4.", "Números: 10, 20, 30 e 4.", TAB),
    ("E", "Considerando a planilha de apoio, =CONT.VALORES(A1:B3) retorna 6.", "B3 está vazia: retorna 5."),
    ("C", "Considerando a planilha de apoio, =MÉDIA(A1:A3) retorna 20.", "60 ÷ 3."),
    ("E", "Considerando a planilha de apoio, =A1/B3 retorna 0.", "B3 vazia: #DIV/0!."),
    ("C", "Considerando a planilha de apoio, =SE(A2>B1;\"sim\";\"não\") retorna sim.", "20 > 4."),
    ("E", "A fórmula =$A1, copiada uma linha abaixo, continua =$A1.", "A linha é relativa: vira =$A2."),
    ("C", "O erro #N/D aparece quando o PROCV não encontra o valor procurado.", "Valor não disponível."),
    ("E", "No Excel, =2^2*3 retorna 64.", "Potência primeiro: 4 × 3 = 12."),
    ("C", "No Excel, a referência Plan2!B5 aponta para a célula B5 da planilha Plan2.", "No Calc, usa-se ponto."),
    ("E", "A validação de dados serve para ocultar linhas que não atendem a um critério.", "Isso é o filtro; validação restringe a digitação."),
], 10)

SOURCES = ["Suporte do Microsoft 365 (Excel); Ajuda do LibreOffice Calc.", SRC_R]
