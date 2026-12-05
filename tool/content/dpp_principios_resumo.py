# -- coding: utf-8 --
"""Direito Processual Penal · Princípios e aplicação da lei processual penal — RESUMO (revisão)."""
from common import *
from dpp_principios_aprof import TOPIC

MATERIAL = material(
    "dpp-principios-01", "DPP", TOPIC, "resumo",
    "Princípios e aplicação da lei processual penal", "Direito Processual Penal · Teoria geral",
    "dpp_principios", "DPP_Principios_Aplicacao_RESUMO.pdf",
    "Direito Processual Penal  ·  Teoria geral",
    ["Princípios e aplicação", "da lei processual penal"], RES_SUB,
    RES_ITEMS("sistema acusatório, princípios e lei no tempo"),
    "Tópico do edital: Aplicação da lei processual; princípios — Direito Processual Penal",
    "Base: CF/1988, art. 5º; CPP, arts. 1º a 3º-A.", 20)

THEORY = [
    exam("O que a banca cobra", "**Tempus regit actum**, **normas mistas**, **presunção de inocência** e **não autoincriminação**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Sistema**", "Acusatório (art. 3º-A): sem iniciativa do juiz na investigação; diligência suplementar pontual admitida (STF)"),
        ("**No tempo**", "Aplicação imediata; atos anteriores válidos; vale ainda que mais gravosa"),
        ("**Normas mistas**", "Seguem o penal: retroagem só se benéficas (decadência, representação, perempção)"),
        ("**No espaço**", "Territorialidade (art. 1º) com ressalvas: tratados, Justiça Militar, tribunais especiais"),
        ("**Interpretação**", "Admite extensiva e analogia (art. 3º)"),
        ("**Presunção de inocência**", "Execução após o trânsito; cautelares permitidas; júri: execução imediata (Tema 1.068)"),
        ("**Não autoincriminação**", "Silêncio não é confissão; não colabora com prova ativa; falsa identidade é crime (Súm. 522 STJ)"),
        ("**Ampla defesa**", "Técnica indispensável; autodefesa renunciável; Súm. 523: falta absoluta, deficiência exige prejuízo"),
        ("**Outros**", "Juiz natural; publicidade restringível; motivação; favor rei; identidade física do juiz"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Lei processual: **aplicação imediata**.",
       "Mista: **regra penal**.",
       "Processo penal **admite analogia**.",
       "Silêncio **não é confissão**.",
       "Bafômetro: **não obrigatório**.",
       "Júri: **execução imediata**.",
       "Falta de defesa: **absoluta**.",
       "Art. 3º-A: **acusatório**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PRINCÍPIOS",
    "rootSub": "Aplicação da lei processual",
    "left": [
        {"label": "Sistema", "items": ["Acusatório", "Art. 3º-A", "Juiz imparcial"]},
        {"label": "No tempo", "items": ["Tempus regit actum", "Atos válidos", "Mistas: regra penal"]},
        {"label": "No espaço", "items": ["Territorialidade", "Ressalvas do art. 1º", "Carta rogatória"]},
        {"label": "Interpretação", "items": ["Extensiva", "Analogia", "Princípios gerais"]},
    ],
    "right": [
        {"label": "Inocência", "items": ["Trânsito em julgado", "In dubio pro reo", "Júri: imediata"]},
        {"label": "Defesa", "items": ["Técnica: indispensável", "Autodefesa", "Súmula 523"]},
        {"label": "Nemo tenetur", "items": ["Silêncio", "Sem prova ativa", "Súmula 522 STJ"]},
        {"label": "Outros", "items": ["Juiz natural", "Publicidade", "Motivação"]},
    ],
}

QUIZ = quiz([
    ("C", "A lei processual penal aplica-se imediatamente aos processos em curso.", "Tempus regit actum."),
    ("E", "As normas processuais mistas mais gravosas retroagem para alcançar fatos anteriores.", "Seguem a irretroatividade penal."),
    ("C", "A lei processual penal admite interpretação extensiva e aplicação analógica.", "Art. 3º."),
    ("E", "O silêncio do réu pode ser interpretado como confissão tácita.", "Art. 186, parágrafo único."),
    ("C", "A falta de defesa técnica gera nulidade absoluta.", "Súmula 523 do STF."),
    ("E", "A autodefesa é irrenunciável.", "A técnica é que é indispensável."),
    ("C", "A Justiça Militar é ressalva à aplicação do CPP.", "Art. 1º."),
    ("E", "A presunção de inocência impede a prisão preventiva.", "Cautelares são permitidas."),
    ("C", "O art. 3º-A do CPP consagra a estrutura acusatória do processo penal.", "Pacote Anticrime."),
    ("E", "O acusado é obrigado a participar da reprodução simulada dos fatos.", "Não autoincriminação."),
], 10)

SOURCES = ["CF/1988; CPP; STF e STJ.", SRC_R]
