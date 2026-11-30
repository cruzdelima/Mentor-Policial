# -- coding: utf-8 --
"""Direito Constitucional · Poder constituinte e mutação constitucional — RESUMO (revisão)."""
from common import *
from dc_constituinte_aprof import TOPIC, TOPIC_PM

MATERIAL = material(
    "dc-constituinte-01", "DC", TOPIC, "resumo",
    "Poder constituinte e mutação constitucional", "Direito Constitucional · Poder constituinte",
    "constitucional_constituinte", "Constitucional_Poder_Constituinte_RESUMO.pdf",
    "Direito Constitucional  ·  Poder constituinte",
    ["Poder", "constituinte"], RES_SUB,
    RES_ITEMS("originário, derivado, difuso, art. 60 e direito intertemporal"),
    "Tópico do edital: Poder constituinte; mutação, recepção, repristinação e desconstitucionalização — Direito Constitucional",
    "Base: Constituição Federal de 1988 (art. 60; ADCT, art. 3º) e jurisprudência do STF.", 40)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("O que a banca cobra",
         "As **características** de cada espécie, os **números do art. 60**, as **cláusulas pétreas** e os fenômenos **recepção, "
         "repristinação, desconstitucionalização e mutação**."),

    h2("1. Espécies"),
    tb(["Espécie", "Características"], [0.26, 0.74], [
        ("Originário", "Cria nova Constituição. **Inicial, autônomo, ilimitado** (juridicamente), **incondicionado, permanente**. Titular: **povo**"),
        ("Derivado reformador", "Emendas (art. 60). **Subordinado e condicionado**: limites formais, circunstanciais e materiais"),
        ("Derivado revisor", "ADCT, art. 3º: após **5 anos**, **maioria absoluta**, **sessão unicameral**. Usado em 1994 (6 ECR). **Exaurido**"),
        ("Derivado decorrente", "Constituições **estaduais** (art. 25; ADCT, art. 11). Municípios não exercem"),
        ("Difuso", "**Mutação constitucional**: muda o sentido sem mudar o texto"),
        ("Supranacional", "Constituição de comunidade de Estados"),
    ]),

    h2("2. Art. 60 em números"),
    tb(["Regra", "Conteúdo"], [0.28, 0.72], [
        ("Iniciativa", "**1/3** da Câmara **ou** do Senado · **Presidente** · **mais da metade** das Assembleias, cada uma por **maioria relativa**"),
        ("Votação", "Cada Casa, **dois turnos**, **3/5** em ambos"),
        ("Promulgação", "**Mesas** da Câmara e do Senado; **sem sanção ou veto**"),
        ("Circunstanciais", "Não emenda em **intervenção federal, estado de defesa ou de sítio**"),
        ("Rejeitada", "Não volta na **mesma sessão legislativa**"),
    ]),
    key("Cláusulas pétreas: FO-VO-SE-DI",
        "**FO**rma federativa · **VO**to direto, secreto, universal e periódico · **SE**paração dos Poderes · **DI**reitos e garantias individuais. "
        "Proíbe-se emenda **tendente a abolir** (o núcleo essencial)."),
    bl("**Não** são cláusulas pétreas: república, presidencialismo, voto obrigatório.",
       "Limites implícitos: não alterar o titular do poder nem o próprio art. 60 (**dupla revisão**).",
       "Não há direito adquirido contra o **originário**; emendas respeitam o direito adquirido."),

    h2("3. Nova Constituição e direito anterior"),
    tb(["Fenômeno", "No Brasil"], [0.32, 0.68], [
        ("Recepção", "**Sim**: vale o que for **materialmente** compatível (CTN recebido como lei complementar)"),
        ("Não recepção", "**Revogação**. Não há inconstitucionalidade superveniente; cabe **ADPF**, não ADI"),
        ("Repristinação", "Só **expressa** (LINDB, art. 2º, § 3º)"),
        ("Desconstitucionalização", "Só **expressa**; não é automática"),
        ("Mutação", "Muda o **sentido**, não o texto (ex.: união homoafetiva, ADI 4.277)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Originário: **inicial, ilimitado, incondicionado, permanente**.",
       "Derivado: **subordinado e condicionado**.",
       "PEC: **1/3** de uma Casa, **Presidente** ou **mais da metade** das Assembleias (maioria **relativa**).",
       "**Dois turnos**, **3/5**, nas **duas Casas**; promulgação pelas **Mesas**.",
       "Sem emenda durante **intervenção, estado de defesa ou de sítio**.",
       "Pétreas: forma federativa, voto (direto, secreto, universal, periódico), separação dos Poderes, direitos individuais.",
       "Revisão: **uma vez**, 1994, **maioria absoluta**, **unicameral**.",
       "Lei anterior incompatível = **revogada**, não inconstitucional.",
       "Repristinação e desconstitucionalização só **expressas**.",
       "Mutação: **sem** mudar o texto."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PODER CONSTITUINTE",
    "rootSub": "criar e modificar a Constituição",
    "left": [
        {"label": "Originário", "items": ["Inicial e autônomo", "Ilimitado e incondicionado", "Titular: o povo"]},
        {"label": "Reformador", "items": ["Emendas: art. 60", "Dois turnos, três quintos", "Promulgação pelas Mesas"]},
        {"label": "Iniciativa da PEC", "items": ["Um terço da Câmara ou Senado", "Presidente da República", "Metade das Assembleias"]},
        {"label": "Limites", "items": ["Formais e circunstanciais", "Materiais: cláusulas pétreas", "Implícitos: dupla revisão"]},
        {"label": "Cláusulas pétreas", "items": ["Forma federativa · voto", "Separação dos Poderes", "Direitos individuais"]},
    ],
    "right": [
        {"label": "Revisor", "items": ["ADCT, art. 3º", "Maioria absoluta, unicameral", "Exaurido em 1994"]},
        {"label": "Decorrente", "items": ["Constituições estaduais", "Art. 25 e ADCT, art. 11", "Municípios não exercem"]},
        {"label": "Difuso", "items": ["Mutação constitucional", "Muda o sentido, não o texto", "União homoafetiva"]},
        {"label": "Direito anterior", "items": ["Recepção: compatível", "Incompatível: revogado", "Cabe ADPF, não ADI"]},
        {"label": "Só se expressa", "items": ["Repristinação", "Desconstitucionalização", "Recepção material: ADCT 34"]},
    ],
}

QUIZ = quiz([
    ("C", "O poder constituinte derivado é subordinado e condicionado, pois encontra limites e regras de procedimento na própria Constituição.",
     "Diferentemente do originário, que é ilimitado e incondicionado."),
    ("E", "Pode propor emenda à Constituição Federal um terço das assembleias legislativas das unidades da Federação.",
     "Exige-se mais da metade das assembleias, cada uma pela maioria relativa de seus membros."),
    ("C", "A emenda constitucional não se submete à sanção ou ao veto do presidente da República.",
     "É promulgada diretamente pelas Mesas da Câmara e do Senado."),
    ("E", "Durante o estado de defesa, a Constituição pode ser emendada desde que a proposta seja aprovada por quatro quintos dos membros de cada Casa.",
     "Não há exceção: a Constituição não pode ser emendada durante intervenção federal, estado de defesa ou estado de sítio."),
    ("C", "A separação dos Poderes e a forma federativa de Estado são cláusulas pétreas.",
     "Art. 60, § 4º, I e III."),
    ("E", "O poder constituinte revisor pode ser novamente exercido a qualquer tempo, por maioria absoluta do Congresso Nacional.",
     "A revisão do art. 3º do ADCT foi feita uma única vez e está exaurida."),
    ("C", "Os estados-membros exercem o poder constituinte derivado decorrente ao elaborar suas constituições.",
     "Art. 25 da Constituição Federal."),
    ("E", "A mutação constitucional consiste na alteração formal do texto da Constituição por emenda.",
     "A alteração formal é a reforma. A mutação muda o sentido da norma sem alterar o texto."),
    ("C", "Lei anterior à Constituição e com ela materialmente compatível é recepcionada, ainda que tenha sido editada por forma hoje não prevista.",
     "Na recepção, importa o conteúdo; a forma passa a ser a exigida pela nova Constituição."),
    ("E", "A repristinação é automática no direito brasileiro.",
     "Só ocorre quando houver previsão expressa (LINDB, art. 2º, § 3º)."),
], 10)

SOURCES = [
    "Constituição Federal de 1988, arts. 25 e 60; ADCT, arts. 3º, 11 e 34; LINDB, art. 2º, § 3º.",
    SRC_R,
]
