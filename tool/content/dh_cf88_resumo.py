# -- coding: utf-8 --
"""Direitos Humanos · Direitos humanos na Constituição de 1988 — RESUMO (revisão)."""
from common import *
from dh_cf88_aprof import TOPIC

MATERIAL = material(
    "dh-cf88-01", "DH", TOPIC, "resumo",
    "Direitos humanos na Constituição de 1988", "Direitos Humanos · Direito interno",
    "direitos_humanos_cf88", "Direitos_Humanos_CF88_RESUMO.pdf",
    "Direitos Humanos  ·  Constituição de 1988",
    ["Direitos humanos", "na Constituição de 1988"], RES_SUB,
    RES_ITEMS("tratados, hierarquia, TPI e IDC"),
    "Tópico do edital: Direitos humanos na Constituição de 1988 — Direitos Humanos",
    "Base: Constituição Federal de 1988; STF, RE 466.343 e SV 25.", 25)

THEORY = [
    exam("O que a banca cobra", "Art. 5º, §§ 1º a 4º, **hierarquia dos tratados** e **IDC**."),
    h2("1. Fundamentos e tratados"),
    bl("Dignidade da pessoa humana: **fundamento** (art. 1º, III). Prevalência dos DH: princípio das **relações internacionais** (art. 4º, II).",
       "§ 1º: **aplicação imediata**. § 2º: **cláusula de abertura** (regime, princípios e tratados).",
       "§ 3º: tratado de **DH**, **cada Casa**, **dois turnos**, **3/5** = **emenda constitucional**.",
       "§ 4º: submissão ao **TPI**."),
    tb(["Tratado", "Hierarquia"], [0.55, 0.45], [
        ("DH com o rito do § 3º (PcD, Marraqueche, Racismo)", "**Emenda constitucional**"),
        ("DH sem o rito (San José, PIDCP, Tortura)", "**Supralegal** (RE 466.343)"),
        ("Tratado comum", "**Lei ordinária**"),
    ]),
    nt("SV 25: é **ilícita** a prisão civil do **depositário infiel**, em qualquer modalidade; só cabe a do devedor de **alimentos**."),
    h2("2. IDC e proteção reforçada"),
    bl("IDC: **grave violação** de DH; **PGR** suscita no **STJ**, **em qualquer fase**, deslocando para a **Justiça Federal**.",
       "Requisitos do STJ: gravidade, risco de **responsabilização internacional** e **incapacidade** das autoridades locais.",
       "Direitos individuais são **cláusulas pétreas** (art. 60, § 4º, IV).",
       "Intervenção federal por **direitos da pessoa humana**: representação do **PGR** provida pelo **STF**.",
       "ADCT, art. 7º: o Brasil propugnará por um **tribunal internacional** dos direitos humanos."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Dignidade: **fundamento**.",
       "Prevalência dos DH: **art. 4º**.",
       "Emenda: **3/5**, dois turnos, cada Casa.",
       "Sem o rito: **supralegal**.",
       "SV 25: sem depositário infiel.",
       "IDC: **PGR** no **STJ**.",
       "Destino do IDC: **Justiça Federal**.",
       "TPI: art. 5º, **§ 4º**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CF/88",
    "rootSub": "Direitos humanos na Constituição",
    "left": [
        {"label": "Fundamentos", "items": ["Dignidade humana", "Prevalência dos DH", "Repúdio ao racismo"]},
        {"label": "Art. 5º", "items": ["Aplicação imediata", "Cláusula de abertura", "Submissão ao TPI"]},
        {"label": "Rito especial", "items": ["Tratado de DH", "Dois turnos, 3/5", "Vale como emenda"]},
        {"label": "Supralegal", "items": ["RE 466.343", "Súmula Vinculante 25", "Controle de convencionalidade"]},
    ],
    "right": [
        {"label": "Com força de emenda", "items": ["Pessoa com deficiência", "Marraqueche", "Contra o racismo"]},
        {"label": "IDC", "items": ["Grave violação", "PGR no STJ", "Vai à Justiça Federal"]},
        {"label": "Proteção", "items": ["Cláusula pétrea", "Intervenção federal", "Remédios"]},
        {"label": "Jurisdição", "items": ["TPI complementar", "Corte IDH desde 1998", "Tribunal de DH no ADCT"]},
    ],
}

QUIZ = quiz([
    ("C", "Os tratados de direitos humanos aprovados pelo rito do art. 5º, § 3º, equivalem às emendas constitucionais.", "Dois turnos, 3/5, em cada Casa."),
    ("E", "Os tratados de direitos humanos aprovados por maioria simples têm hierarquia de lei complementar.", "Têm status supralegal (RE 466.343)."),
    ("C", "É ilícita a prisão civil de depositário infiel, qualquer que seja a modalidade do depósito.", "SV 25."),
    ("E", "O Pacto de San José foi aprovado com força de emenda constitucional.", "Tem status supralegal."),
    ("C", "O Tratado de Marraqueche foi incorporado com equivalência de emenda constitucional.", "Rito do art. 5º, § 3º."),
    ("E", "O incidente de deslocamento de competência é julgado pelo STF.", "É julgado pelo STJ."),
    ("C", "Somente o Procurador-Geral da República pode suscitar o IDC.", "Art. 109, § 5º."),
    ("E", "O IDC só pode ser suscitado antes do oferecimento da denúncia.", "Em qualquer fase do inquérito ou do processo."),
    ("C", "A prevalência dos direitos humanos rege o Brasil nas relações internacionais.", "Art. 4º, II."),
    ("E", "O Brasil não se submete à jurisdição de nenhum tribunal penal internacional.", "Submete-se ao TPI (art. 5º, § 4º)."),
], 10)

SOURCES = ["Constituição Federal de 1988; STF, RE 466.343 e SV 25.", SRC_R]
