# -- coding: utf-8 --
"""Direito Penal Militar · Aplicação da lei penal militar — RESUMO (revisão)."""
from common import *
from dpm_aplicacao_aprof import TOPIC

MATERIAL = material(
    "dpm-aplicacao-01", "DPM", TOPIC, "resumo",
    "Aplicação da lei penal militar", "Direito Penal Militar · Parte Geral",
    "penal_militar_aplicacao", "Penal_Militar_Aplicacao_RESUMO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 1º a 28",
    ["Aplicação da lei", "penal militar"], RES_SUB,
    RES_ITEMS("lei no tempo, lugar, território e quem é militar"),
    "Tópico do edital: Aplicação da lei penal militar — Direito Penal Militar",
    "Base: CPM, arts. 1º a 28 (Lei 14.688/2023).", 20)

THEORY = [
    exam("O que a banca cobra", "As **diferenças** entre o CPM e o CP comum."),
    tb(["Tema", "Regra do CPM"], [0.28, 0.72], [
        ("Lei benéfica", "Retroage **mesmo após o trânsito**; abolitio cessa execução e efeitos penais"),
        ("Lei mais benigna", "Leis comparadas **em bloco**: vedada a combinação"),
        ("Medida de segurança", "Lei da **sentença** ou, se diversa, a da **execução**"),
        ("Tempo do crime", "**Atividade**"),
        ("Lugar do crime", "**Ubiquidade**; no **omissivo**, onde **deveria** agir"),
        ("Território", "Aplica-se **mesmo que** julgado no estrangeiro (incondicionada)"),
        ("Navio", "Toda embarcação sob **comando militar**, ainda que privada"),
        ("Pena no estrangeiro", "**Atenua** (diversas) ou é **computada** (idênticas)"),
        ("Reserva empregada na administração militar", "**Equiparada** ao militar da ativa"),
        ("Defeito de incorporação", "Não exclui, salvo se conhecido **antes** do crime"),
        ("Assemelhado", "**Revogado** (Lei 14.688/2023)"),
        ("Superior", "Posto ou graduação **mais alto** ou autoridade pela **função** sobre igual"),
        ("Tempo de guerra", "Penas de paz **+ 1/3**, salvo disposição especial"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Retroage após o trânsito.",
       "Sem **combinação** de leis.",
       "Omissivo: onde **deveria** agir.",
       "Extraterritorialidade **incondicionada**.",
       "Navio: **comando militar**.",
       "Reserva na administração = **ativa**.",
       "Assemelhado: **revogado**.",
       "Guerra: **+ 1/3**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CPM, ARTS. 1º A 28",
    "rootSub": "Aplicação da lei penal militar",
    "left": [
        {"label": "Lei no tempo", "items": ["Abolitio criminis", "Retroação benéfica", "Sem combinar leis"]},
        {"label": "Tempo e lugar", "items": ["Teoria da atividade", "Ubiquidade", "Omissivo: dever de agir"]},
        {"label": "Território", "items": ["Dentro e fora do país", "Mesmo se já julgado", "Pena: atenua ou computa"]},
        {"label": "Navios", "items": ["Sob comando militar", "Ainda que privados", "Estrangeiro em área militar"]},
    ],
    "right": [
        {"label": "Militar", "items": ["Incorporado ou matriculado", "PM e BM incluídos", "Assemelhado revogado"]},
        {"label": "Inatividade", "items": ["Reserva na administração", "Equiparada à ativa", "Mantém prerrogativas"]},
        {"label": "Superior", "items": ["Posto mais alto", "Antiguidade", "Autoridade pela função"]},
        {"label": "Guerra", "items": ["Pena de paz + 1/3", "Começa na declaração", "Termina na cessação"]},
    ],
}

QUIZ = quiz([
    ("C", "No CPM, a lei posterior mais benéfica retroage ainda que já exista sentença condenatória irrecorrível.", "Art. 2º, § 1º."),
    ("E", "Nos crimes omissivos, o CPM adota o lugar em que o agente se encontrava.", "Lugar onde deveria realizar-se a ação omitida (art. 6º)."),
    ("C", "A lei penal militar aplica-se ao crime cometido no estrangeiro ainda que o agente tenha sido julgado pela justiça estrangeira.", "Art. 7º."),
    ("E", "Embarcação de propriedade privada nunca é considerada extensão do território nacional para o CPM.", "É, se sob comando militar ou militarmente utilizada (art. 7º, § 1º)."),
    ("C", "O militar da reserva empregado na administração militar equipara-se ao da ativa para a lei penal militar.", "Art. 12."),
    ("E", "O assemelhado continua previsto no CPM como sujeito ativo de crime militar.", "A figura foi revogada pela Lei 14.688/2023."),
    ("C", "Também é superior o militar que, em razão da função, exerce autoridade sobre outro de igual posto ou graduação.", "Art. 24, II."),
    ("E", "No CPM, a apuração da lei mais benigna permite combinar dispositivos das duas leis.", "Art. 2º, § 2º."),
    ("C", "Salvo disposição especial, as penas do tempo de paz são aumentadas de um terço para os crimes praticados em tempo de guerra.", "Art. 20."),
    ("E", "O defeito do ato de incorporação exclui a lei penal militar ainda que descoberto após o crime.", "Só se alegado ou conhecido antes (art. 14)."),
], 10)

SOURCES = ["Código Penal Militar, arts. 1º a 28.", SRC_R]
