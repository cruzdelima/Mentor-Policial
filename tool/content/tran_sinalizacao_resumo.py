# -- coding: utf-8 --
"""Legislação de Trânsito · Sinalização de trânsito — RESUMO (revisão)."""
from common import *
from tran_sinalizacao_aprof import TOPIC

MATERIAL = material(
    "tran-sinalizacao-01", "TRAN", TOPIC, "resumo",
    "Sinalização de trânsito", "Legislação de Trânsito · CTB",
    "transito_sinalizacao", "Transito_Sinalizacao_RESUMO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 80 a 95 e Anexo II",
    ["Sinalização", "de trânsito"], RES_SUB,
    RES_ITEMS("prevalência, placas, cores, semáforos, gestos e apitos"),
    "Tópico do edital: Sinalização de trânsito — Legislação de Trânsito",
    "Base: CTB, arts. 80 a 95 e Anexo II.", 30)

THEORY = [
    exam("O que a banca cobra", "**Prevalência** (art. 89), sinalização **incorreta** (art. 90), **48 horas** e o **Anexo II**."),
    bl("Classificação: **verticais, horizontais, auxiliares, luminosos, sonoros e gestos**.",
       "Prevalência: **agente** > **semáforo** > **sinais** > normas gerais.",
       "Sinalização **insuficiente ou incorreta**: **sem sanção**; o órgão responde pela falha.",
       "Via só é entregue ou reaberta **sinalizada vertical e horizontalmente**.",
       "Obra ou evento: **permissão prévia**; quem executa **sinaliza**; interdição avisada com **48 h**.",
       "Lombada e sonorizador: **proibidos**, salvo casos especiais no padrão do CONTRAN.",
       "Publicidade ao longo da via: **prévia aprovação**; sobre a placa: **proibida**."),
    tb(["Item", "Regra"], [0.3, 0.7], [
        ("**Regulamentação**", "Circular, branca, orla vermelha; **R-1** octógono, **R-2** triângulo"),
        ("**Advertência**", "Losango **amarelo** (obras: laranja; passagem de nível: cruz de Santo André)"),
        ("**Indicação**", "Retangular; serviços **azul**, turismo **marrom**"),
        ("**Marcas**", "**Amarela**: sentidos opostos; **branca**: mesmo sentido; **vermelha**: ciclovia; **azul**: pessoa com deficiência"),
        ("**Apito**", "1 breve: **siga**; 2 breves: **pare**; 1 longo: **diminua**"),
        ("**Agente**", "Braço vertical: **todos param**; braços horizontais: param os que **cortam**; vaivém: **reduzir**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Agente, semáforo, **sinal**.",
       "Sinal errado: **sem multa**.",
       "Interdição: **48 horas**.",
       "Obra: sinaliza **quem executa**.",
       "R-1 **octógono**.",
       "Advertência: **losango amarelo**.",
       "Amarela: **sentidos opostos**.",
       "Dois silvos: **pare**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "SINALIZAÇÃO",
    "rootSub": "CTB, arts. 80 a 95",
    "left": [
        {"label": "Prevalência", "items": ["Agente", "Semáforo", "Sinais sobre normas"]},
        {"label": "Art. 90", "items": ["Insuficiente: sem sanção", "Incorreta: sem sanção", "Órgão responde"]},
        {"label": "Obras", "items": ["Permissão prévia", "Quem executa sinaliza", "Aviso com 48 horas"]},
        {"label": "Proibições", "items": ["Publicidade na placa", "Lombada sem padrão", "Sinal não previsto"]},
    ],
    "right": [
        {"label": "Vertical", "items": ["Regulamentação circular", "Advertência losango", "Indicação retangular"]},
        {"label": "Horizontal", "items": ["Amarela: opostos", "Branca: mesmo sentido", "Azul: deficiência"]},
        {"label": "Luminosa", "items": ["Amarelo: parar", "Amarelo piscante: atenção", "Pedestre: não iniciar"]},
        {"label": "Gestos e sons", "items": ["Braço vertical: pare", "Um silvo: siga", "Silvo longo: diminua"]},
    ],
}

QUIZ = quiz([
    ("C", "As indicações do semáforo prevalecem sobre os demais sinais de trânsito.", "Art. 89, II."),
    ("E", "As normas gerais de circulação prevalecem sobre as indicações das placas.", "Os sinais prevalecem sobre as demais normas (art. 89, III)."),
    ("C", "O órgão com circunscrição sobre a via responde pela falta, insuficiência ou incorreta colocação da sinalização.", "Art. 90, § 1º."),
    ("E", "A placa de dê a preferência tem forma octogonal.", "É triangular; a octogonal é a de parada obrigatória."),
    ("C", "Na sinalização horizontal, a cor branca separa fluxos de mesmo sentido.", "Anexo II."),
    ("E", "Um silvo longo de apito significa siga.", "Significa diminua a marcha."),
    ("C", "Nenhuma obra que possa perturbar a circulação pode ser iniciada sem permissão prévia do órgão com circunscrição sobre a via.",
     "Art. 95."),
    ("E", "A publicidade ao longo das vias independe de autorização, desde que não seja afixada sobre a sinalização.",
     "Depende de prévia aprovação (art. 83)."),
    ("C", "As placas de advertência alertam para condições potencialmente perigosas e têm, em regra, fundo amarelo.", "Anexo II."),
    ("E", "No semáforo veicular, o amarelo indica que o condutor deve acelerar para cruzar antes do vermelho.",
     "Indica parar, salvo se isso gerar situação de perigo."),
], 10)

SOURCES = ["CTB, arts. 80 a 95 e Anexo II.", SRC_R]
