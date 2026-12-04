# -- coding: utf-8 --
"""Legislação de Trânsito · Habilitação — RESUMO (revisão)."""
from common import *
from tran_habilitacao_aprof import TOPIC

MATERIAL = material(
    "tran-habilitacao-01", "TRAN", TOPIC, "resumo",
    "Habilitação", "Legislação de Trânsito · CTB",
    "transito_habilitacao", "Transito_Habilitacao_RESUMO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 140 a 160",
    ["Habilitação"], RES_SUB,
    RES_ITEMS("requisitos, categorias, prazos dos exames, Permissão e CNH digital"),
    "Tópico do edital: Habilitação — Legislação de Trânsito",
    "Base: CTB, arts. 140 a 164 e 268-A; Res. CONTRAN 1.020/2025.", 30)

THEORY = [
    exam("O que a banca cobra", "**Números**: idades, tempo de categoria, validade dos exames, toxicológico, Permissão e CNH vencida."),
    tb(["Tema", "Regra"], [0.3, 0.7], [
        ("**Requisitos**", "**18 anos** (imputável), ler e escrever, identidade"),
        ("**Categorias**", "A: 2 ou 3 rodas; B: até **3.500 kg** e **8 lugares** (elétrico até **4.250 kg**); C: carga acima de 3.500 kg; "
         "D: passageiros acima de 8 lugares; E: acoplado com **6.000 kg** ou mais"),
        ("**C**", "**1 ano na B** e no máximo **uma gravíssima** em 12 meses"),
        ("**D / E**", "**21 anos**; D: 2 anos na B ou 1 na C; E: 1 ano na C; no máximo **uma gravíssima** em 12 meses; curso especializado"),
        ("**Aptidão física e mental**", "**10** anos (menos de 50); **5** anos (50 a 69); **3** anos (70 ou mais)"),
        ("**Toxicológico**", "C, D, E: obter, renovar e a cada **2 anos e 6 meses**; 1ª habilitação **A e B**; positivo: suspensão de **3 meses**"),
        ("**Permissão**", "**1 ano**; CNH se não houver grave, gravíssima ou reincidência em média"),
        ("**CNH**", "Física ou **digital**, vale como **identidade**; porte dispensado com consulta ao sistema"),
        ("**RNPC**", "Renovação **automática**, mas **com** exame de aptidão física e mental"),
        ("**Res. 1.020/2025**", "Autoescola opcional; prova com **30 questões** (20 acertos); **2 h** de aula prática"),
    ]),
    bl("Art. 162: sem habilitação ou com CNH cassada/suspensa: gravíssima **x3**; categoria diferente: gravíssima **x2**; CNH vencida há **mais "
       "de 30 dias**: gravíssima. Quem **entrega** ou **permite**: mesmas penalidades.",
       "Condenado por crime de trânsito: **novos exames**, mesmo com prescrição."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("**18** e **21** anos.",
       "C: **1 ano** na B.",
       "E: **1 ano** na C.",
       "Exames: **10, 5, 3**.",
       "Toxicológico: **30 meses**.",
       "Permissão: **1 ano**.",
       "Vencida: **30 dias**.",
       "RNPC: exame médico **fica**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "HABILITAÇÃO",
    "rootSub": "CTB, arts. 140 a 164",
    "left": [
        {"label": "Requisitos", "items": ["Imputável", "Ler e escrever", "Identidade"]},
        {"label": "Categorias", "items": ["B: 3.500 kg e 8 lugares", "Elétrico: 4.250 kg", "E: 6.000 kg acoplado"]},
        {"label": "D e E", "items": ["Maior de 21", "D: 2 anos na B", "E: 1 ano na C"]},
        {"label": "Processo", "items": ["Autoescola opcional", "30 questões", "2 h de aula"]},
    ],
    "right": [
        {"label": "Aptidão", "items": ["10 anos", "5 anos após 50", "3 anos após 70"]},
        {"label": "Toxicológico", "items": ["C, D e E", "1ª habilitação A e B", "A cada 30 meses"]},
        {"label": "Documentos", "items": ["Permissão: 1 ano", "CNH digital", "Vale como identidade"]},
        {"label": "Art. 162", "items": ["Sem CNH: x3", "Categoria errada: x2", "Vencida: 30 dias"]},
    ],
}

QUIZ = quiz([
    ("C", "Para habilitar-se na categoria C, o condutor deve estar habilitado há, no mínimo, um ano na categoria B.", "Art. 143, § 1º."),
    ("E", "A categoria D é exigida para conduzir veículo de carga com peso bruto total superior a 3.500 kg.", "Essa é a categoria C."),
    ("C", "Condutores com 70 anos ou mais renovam o exame de aptidão física e mental a cada três anos.", "Art. 147, § 2º, III."),
    ("E", "O condutor com menos de 50 anos renova o exame de aptidão física e mental a cada cinco anos.", "A cada dez anos."),
    ("C", "O resultado positivo no exame toxicológico acarreta a suspensão do direito de dirigir por três meses.", "Art. 148-A, § 5º."),
    ("E", "Ao final do ano da Permissão para Dirigir, o condutor que não obtiver a CNH pode refazer apenas o exame de direção.",
     "Deve reiniciar todo o processo (art. 148, § 4º)."),
    ("C", "Dirigir com habilitação de categoria diferente da do veículo é infração gravíssima, com multa multiplicada por dois.", "Art. 162, III."),
    ("E", "Dirigir com o direito de dirigir suspenso é infração grave.", "Gravíssima, multa três vezes (art. 162, II)."),
    ("C", "Pela Resolução CONTRAN 1.020/2025, o exame teórico tem trinta questões e exige no mínimo vinte acertos.", "Res. 1.020/2025."),
    ("E", "A renovação automática da CNH do condutor inscrito no RNPC dispensa todos os exames.",
     "Não dispensa o de aptidão física e mental (art. 268-A, § 7º)."),
], 10)

SOURCES = ["CTB, arts. 140 a 164 e 268-A; Res. CONTRAN 1.020/2025.", SRC_R]
