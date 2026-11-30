# -- coding: utf-8 --
"""Direito Constitucional · Controle de constitucionalidade — RESUMO (revisão)."""
from common import *
from dc_controle_aprof import TOPIC, TOPIC_PM

MATERIAL = material(
    "dc-controle-01", "DC", TOPIC, "resumo",
    "Controle de constitucionalidade", "Direito Constitucional · Controle de constitucionalidade",
    "constitucional_controle", "Constitucional_Controle_de_Constitucionalidade_RESUMO.pdf",
    "Direito Constitucional  ·  Controle de constitucionalidade",
    ["Controle de", "constitucionalidade"], RES_SUB,
    RES_ITEMS("difuso e concentrado, ADI, ADC, ADO, ADPF e legitimados"),
    "Tópico do edital: Controle de constitucionalidade — Direito Constitucional",
    "Base: Constituição Federal de 1988, Leis 9.868/1999 e 9.882/1999 e jurisprudência do STF.", 45)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("O que a banca cobra",
         "**Legitimados** do art. 103, **objeto** de cada ação, **reserva de plenário**, **efeitos** e **momentos** do controle."),

    h2("1. Espécies e momentos"),
    bl("**Ação** × **omissão**. **Formal** (orgânica: ente incompetente; propriamente dita: processo/iniciativa) × **material** (conteúdo).",
       "Sanção **não** convalida vício de iniciativa.",
       "Lei anterior a 1988 incompatível = **não recepção** (cabe ADPF, não ADI).",
       "**Preventivo**: CCJ, **veto jurídico**, **MS de parlamentar** no STF.",
       "**Repressivo**: Judiciário; exceções no Legislativo (art. 49, V — sustar atos; rejeição de MP)."),

    h2("2. Difuso × concentrado"),
    tb(["", "Difuso", "Concentrado"], [0.2, 0.4, 0.4], [
        ("Quem", "Qualquer juiz ou tribunal", "STF (CF) ou TJ (Constituição estadual)"),
        ("Como", "Incidental, caso concreto", "Principal, processo objetivo"),
        ("Efeitos", "**Inter partes**, ex tunc", "**Erga omnes**, **vinculante**, ex tunc (modulável por 2/3)"),
        ("Ampliação", "Senado suspende (art. 52, X); súmula vinculante; repercussão geral", "—"),
    ]),
    key("Reserva de plenário (art. 97) e SV 10",
        "Tribunal só declara inconstitucionalidade pela **maioria absoluta** do plenário ou do **órgão especial**. Órgão fracionário que **afasta** "
        "a lei sem dizer que é inconstitucional também viola (SV 10). Não vale para juiz singular; dispensada se já houver decisão do plenário "
        "ou do STF."),

    h2("3. As ações"),
    tb(["Ação", "Objeto"], [0.2, 0.8], [
        ("ADI", "Lei/ato **federal ou estadual** pós-1988"),
        ("ADC", "Lei/ato **federal**; exige **controvérsia judicial relevante**"),
        ("ADO", "**Omissão** normativa; órgão administrativo tem **30 dias**"),
        ("ADPF", "Inclusive **municipal** e **pré-constitucional**; **subsidiária**"),
        ("ADI interventiva", "Princípios sensíveis; **só o PGR**"),
    ]),
    key("Legitimados (art. 103)",
        "Presidente; Mesas do **Senado** e da **Câmara**; Mesa de **Assembleia**/Câmara Legislativa; **Governador**; **PGR**; **Conselho "
        "Federal da OAB**; **partido** com representação no Congresso; **confederação sindical** ou **entidade de classe nacional**. "
        "Pertinência temática: Mesa de Assembleia, Governador, confederação/entidade."),
    bl("**Não** são legitimados: Mesa do Congresso, Prefeito, AGU, Defensor Público-Geral, sindicatos e federações.",
       "**AGU** defende a norma; **PGR** é sempre ouvido.",
       "Sem desistência, sem intervenção de terceiros (só **amicus curiae**), sem rescisória.",
       "Quórum: **8** presentes, **6** votos; cautelar por maioria absoluta.",
       "Vinculação: Judiciário e administração pública; **não** o Legislativo ao legislar."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Pressupostos: **supremacia** e **rigidez**.",
       "Vício de **iniciativa** = formal; sanção não salva.",
       "MS no STF contra PEC: **só parlamentar**.",
       "Art. 97: **maioria absoluta** do tribunal ou órgão especial.",
       "Difuso: **inter partes**; Senado suspende (art. 52, X).",
       "ADC: só lei **federal**.",
       "Lei **municipal**: ADPF ou TJ (art. 125, § 2º), nunca ADI no STF.",
       "ADPF: **subsidiária**; cabe contra lei **pré-1988**.",
       "Modulação: **2/3** (8 ministros).",
       "Vinculante **não** alcança o Legislativo."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CONTROLE DE CONSTITUCIONALIDADE",
    "rootSub": "difuso · concentrado",
    "left": [
        {"label": "Pressupostos", "items": ["Supremacia", "Rigidez", "Órgão competente"]},
        {"label": "Espécies", "items": ["Ação e omissão", "Formal: orgânica ou processo", "Material: conteúdo"]},
        {"label": "Preventivo", "items": ["CCJ do Legislativo", "Veto jurídico", "MS de parlamentar"]},
        {"label": "Difuso", "items": ["Qualquer juiz, caso concreto", "Efeitos entre as partes", "Senado: art. 52, X"]},
        {"label": "Reserva de plenário", "items": ["Art. 97: maioria absoluta", "Súmula Vinculante 10", "Juiz singular não se sujeita"]},
    ],
    "right": [
        {"label": "ADI e ADC", "items": ["ADI: federal e estadual", "ADC: só federal", "Ações dúplices"]},
        {"label": "ADO e ADPF", "items": ["ADO: omissão, 30 dias", "ADPF: subsidiária", "ADPF: municipal e pré-1988"]},
        {"label": "Legitimados", "items": ["Presidente, Mesas, PGR, OAB", "Governador e Assembleia", "Partido e confederação"]},
        {"label": "Efeitos", "items": ["Contra todos e vinculante", "Não vincula o Legislativo", "Modulação por dois terços"]},
        {"label": "Estadual", "items": ["Art. 125, par. 2º", "Tribunal de Justiça", "Lei estadual ou municipal"]},
    ],
}

QUIZ = quiz([
    ("C", "O controle difuso de constitucionalidade pode ser exercido por qualquer juiz ou tribunal, no julgamento de caso concreto.",
     "É incidental: a inconstitucionalidade é questão prejudicial."),
    ("E", "A ação declaratória de constitucionalidade pode ser proposta em face de lei estadual.",
     "A ADC só tem por objeto lei ou ato normativo federal."),
    ("C", "O partido político com representação no Congresso Nacional é legitimado universal para a propositura de ADI.",
     "Não precisa demonstrar pertinência temática."),
    ("E", "O prefeito municipal pode propor ação direta de inconstitucionalidade perante o STF contra lei estadual que prejudique o seu município.",
     "Prefeito não consta do rol do art. 103."),
    ("C", "Cabe arguição de descumprimento de preceito fundamental contra lei municipal.",
     "A ADPF alcança atos municipais e pré-constitucionais (Lei 9.882/1999)."),
    ("E", "A decisão do STF em ADI impede o Poder Legislativo de editar nova lei com o mesmo conteúdo da norma declarada inconstitucional.",
     "O efeito vinculante não alcança o Legislativo na função de legislar."),
    ("C", "O veto jurídico do chefe do Poder Executivo é forma de controle preventivo de constitucionalidade.",
     "Ocorre antes de o projeto se tornar lei."),
    ("E", "O juiz de primeiro grau só pode deixar de aplicar lei inconstitucional após manifestação do plenário do tribunal ao qual está vinculado.",
     "A reserva de plenário vale para os tribunais, não para o juiz singular."),
    ("C", "Compete ao Senado Federal suspender a execução, no todo ou em parte, de lei declarada inconstitucional por decisão definitiva do STF.",
     "Art. 52, X, no âmbito do controle difuso."),
    ("E", "Na ADI, admite-se a desistência da ação pelo autor, desde que antes da manifestação do Procurador-Geral da República.",
     "Não se admite desistência na ADI."),
], 10)

SOURCES = [
    "Constituição Federal de 1988, arts. 52, X, 97, 102, 103 e 125, § 2º; Leis 9.868/1999 e 9.882/1999; STF, Súmula Vinculante 10.",
    SRC_R,
]
