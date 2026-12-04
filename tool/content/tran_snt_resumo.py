# -- coding: utf-8 --
"""Legislação de Trânsito · Sistema Nacional de Trânsito e disposições preliminares — RESUMO (revisão)."""
from common import *
from tran_snt_aprof import TOPIC

MATERIAL = material(
    "tran-snt-01", "TRAN", TOPIC, "resumo",
    "Sistema Nacional de Trânsito e disposições preliminares", "Legislação de Trânsito · CTB",
    "transito_snt", "Transito_SNT_RESUMO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 1º a 25",
    ["Sistema Nacional", "de Trânsito"], RES_SUB,
    RES_ITEMS("âmbito do CTB, composição do SNT, órgãos e competências da PRF"),
    "Tópico do edital: Sistema Nacional de Trânsito e disposições preliminares — Legislação de Trânsito",
    "Base: CTB, arts. 1º a 25 e Anexo I; CF, art. 144, § 2º.", 30)

THEORY = [
    exam("O que a banca cobra", "Conceito de **trânsito**, vias **equiparadas**, **composição** do SNT, quem **julga** recursos e o **art. 20** (PRF)."),
    bl("**Trânsito**: pessoas, veículos e **animais**, para **circulação, parada, estacionamento e carga ou descarga** (art. 1º, § 1º).",
       "Trânsito seguro: **direito de todos**, dever do SNT; responsabilidade **objetiva** dos órgãos; prioridade à **defesa da vida**.",
       "Vias equiparadas: **praias** abertas, **vias internas de condomínios**, **estacionamentos** privados de uso coletivo.",
       "**Rodovia** = rural pavimentada; **estrada** = rural não pavimentada."),
    tb(["Órgão", "Papel"], [0.26, 0.74], [
        ("**CONTRAN**", "Coordenador e órgão máximo **normativo e consultivo**; Ministros de Estado; dirime conflitos entre União, Estados e DF; "
         "deliberação de urgência vale **120 dias** sem referendo"),
        ("**CETRAN / CONTRANDIFE**", "Julgam recurso contra **JARI** e inaptidão permanente (sem recurso administrativo); membros nomeados pelo "
         "**Governador**, mandato de **2 anos**, recondução admitida"),
        ("**JARI**", "Junto a **cada** órgão executivo de trânsito ou rodoviário; julgam os recursos contra as penalidades **desse** órgão"),
        ("**Senatran**", "Órgão máximo executivo da União: RENACH, RENAVAM, RNPC; pode assumir DETRAN deficiente (com aprovação do CONTRAN)"),
        ("**PRF**", "Rodovias federais: patrulhamento, autuação, advertência e multa, medidas administrativas, escolta, perícia, "
         "**suspensão específica**"),
        ("**DETRAN**", "Habilitação, registro e licenciamento, **suspensão por pontos**"),
        ("**Município**", "Privativas: velocidade (**218**), estacionamento, parada; precisa **integrar o SNT**"),
        ("**PM**", "Fiscaliza **mediante convênio**"),
    ]),
    nt("O SNT tem 7 grupos: CONTRAN; CETRAN/CONTRANDIFE; executivos de trânsito; executivos rodoviários; PRF; PM; JARI. PF e Polícia Civil **não**."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Trânsito inclui **animais**.",
       "Responsabilidade **objetiva**.",
       "Condomínio e estacionamento de uso coletivo: **via**.",
       "CONTRAN **normatiza**, não julga multa.",
       "CETRAN julga recurso da **JARI**.",
       "PRF: suspensão só **específica**.",
       "Pontos: suspensão pelo **DETRAN**.",
       "Velocidade urbana: **Município**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "SNT",
    "rootSub": "CTB, arts. 1º a 25",
    "left": [
        {"label": "Art. 1º", "items": ["Pessoas, veículos, animais", "Direito de todos", "Responsabilidade objetiva"]},
        {"label": "Vias", "items": ["Rodovia pavimentada", "Praias e condomínios", "Estacionamento coletivo"]},
        {"label": "CONTRAN", "items": ["Normativo e consultivo", "Ministros de Estado", "Urgência: 120 dias"]},
        {"label": "CETRAN e JARI", "items": ["JARI: 1ª instância", "CETRAN: recurso da JARI", "Mandato de 2 anos"]},
    ],
    "right": [
        {"label": "PRF", "items": ["Rodovias federais", "Advertência e multa", "Suspensão específica"]},
        {"label": "DETRAN", "items": ["Habilitação", "Registro e licenciamento", "Suspensão por pontos"]},
        {"label": "Município", "items": ["Velocidade (218)", "Estacionamento", "Integrar o SNT"]},
        {"label": "Outros", "items": ["DNIT: rodoviário", "PM: convênio", "Senatran: registros"]},
    ],
}

QUIZ = quiz([
    ("C", "As vias e áreas de estacionamento de estabelecimentos privados de uso coletivo são consideradas vias terrestres para os fins do CTB.",
     "Art. 2º, parágrafo único."),
    ("E", "O conceito legal de trânsito abrange a utilização das vias por pessoas e veículos, mas não por animais.", "Inclui animais (art. 1º, § 1º)."),
    ("C", "A responsabilidade dos órgãos do SNT por danos decorrentes de erro na manutenção de serviços de trânsito é objetiva.",
     "Art. 1º, § 3º."),
    ("E", "As Polícias Civis dos Estados integram o Sistema Nacional de Trânsito.", "Não constam do art. 7º."),
    ("C", "O CONTRAN é composto por Ministros de Estado e é presidido pelo Ministro ao qual se subordina o órgão máximo executivo de trânsito da União.",
     "Art. 10, § 3º-A."),
    ("E", "Das decisões do CETRAN que julgam recursos contra decisões das JARI cabe recurso administrativo ao CONTRAN.",
     "Não cabe recurso administrativo (art. 14, parágrafo único)."),
    ("C", "Compete à PRF realizar perícia administrativa nos locais de sinistros de trânsito ocorridos em rodovias federais.",
     "Art. 20, XIII (Lei 14.599/2023)."),
    ("E", "Compete à PRF aplicar a suspensão do direito de dirigir por atingimento do limite de pontos.", "É do órgão estadual (art. 22, § 1º)."),
    ("C", "Os órgãos executivos rodoviários aplicam penalidades por excesso de peso, dimensões e lotação dos veículos.", "Art. 21."),
    ("E", "A Polícia Militar fiscaliza o trânsito independentemente de convênio, por ser órgão do SNT.", "Depende de convênio (art. 23, III)."),
], 10)

SOURCES = ["CTB, arts. 1º a 25 e Anexo I; CF, art. 144, § 2º.", SRC_R]
