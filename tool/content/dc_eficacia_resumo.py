# -- coding: utf-8 --
"""Direito Constitucional · Eficácia e aplicabilidade das normas constitucionais — RESUMO (revisão)."""
from common import *
from dc_eficacia_aprof import TOPIC, TOPIC_PM

MATERIAL = material(
    "dc-eficacia-01", "DC", TOPIC, "resumo",
    "Eficácia e aplicabilidade das normas constitucionais", "Direito Constitucional · Aplicabilidade das normas",
    "constitucional_eficacia", "Constitucional_Eficacia_Aplicabilidade_RESUMO.pdf",
    "Direito Constitucional  ·  Aplicabilidade das normas",
    ["Eficácia e", "aplicabilidade"], RES_SUB,
    RES_ITEMS("plena, contida e limitada, com os exemplos clássicos"),
    "Tópico do edital: Eficácia e aplicabilidade das normas constitucionais — Direito Constitucional",
    "Base: Constituição Federal de 1988 e doutrina de José Afonso da Silva.", 35)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("O que a banca cobra",
         "Dado o artigo, qual a eficácia? Dada a característica, qual o tipo? E a ideia de que **toda norma constitucional tem eficácia**."),

    h2("1. Os três tipos (José Afonso da Silva)"),
    tb(["Tipo", "Aplicabilidade", "Papel da lei", "Exemplos"], [0.16, 0.28, 0.26, 0.3], [
        ("Plena", "Direta, imediata, **integral**", "Dispensável; não restringe", "Arts. 2º, 14, § 2º, 17, § 4º, 46, § 1º"),
        ("Contida", "Direta, imediata, **possivelmente não integral**", "**Restringe** um direito que já vale", "Art. 5º, XIII, XV, LVIII"),
        ("Limitada", "**Indireta, mediata, reduzida**", "**Completa**: sem ela, efeitos incompletos", "Arts. 37, VII; 88; 196; 205"),
    ]),
    key("Teste rápido",
        "Sem a lei, o direito já pode ser exercido? **Sim** → contida (ou plena, se nem lei restritiva é admitida). **Não** → limitada."),

    h2("2. Limitadas: dois grupos"),
    bl("**Princípio institutivo (organizativo)**: estruturam órgãos e institutos para a lei organizar (art. 33, art. 88). Podem ser impositivas "
       "ou facultativas.",
       "**Princípio programático**: programas e metas do Estado (art. 196 saúde, 205 educação, 215 cultura). Vinculam os Poderes."),
    bl("Omissão do legislador: **mandado de injunção** (art. 5º, LXXI) e **ADO** (art. 103, § 2º).",
       "Greve do servidor (art. 37, VII): **limitada**; STF mandou aplicar a Lei 7.783/1989 (MI 670, 708, 712).",
       "Policiais e servidores da segurança pública: **greve vedada** (STF, ARE 654.432). Militares: vedada pela CF (art. 142, § 3º, IV)."),

    h2("3. Outros pontos"),
    bl("**Toda** norma constitucional tem eficácia jurídica mínima (negativa): revoga, impede e serve de parâmetro.",
       "**Art. 5º, § 1º**: direitos fundamentais têm **aplicação imediata** — o que não os torna todos de eficácia plena.",
       "**Maria Helena Diniz**: absoluta (cláusulas pétreas), plena, relativa restringível (= contida), relativa complementável (= limitada).",
       "**Exaurida** (Bulos): já cumpriu o papel (normas do ADCT)."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Plena = **direta, imediata, integral**.",
       "Contida = **direta, imediata, possivelmente não integral**; lei **restringe**.",
       "Limitada = **indireta, mediata, reduzida**; lei **completa**.",
       "Art. 5º, XIII (profissão) = **contida**.",
       "Art. 37, VII (greve do servidor) = **limitada**.",
       "Arts. 196, 205, 215 = **limitadas programáticas**.",
       "Contida sem lei restritiva = efeitos **plenos**.",
       "Limitada sem lei = efeitos **mínimos**, nunca zero.",
       "Omissão: **MI** e **ADO**.",
       "Policial **não** faz greve."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "EFICÁCIA DAS NORMAS",
    "rootSub": "José Afonso da Silva",
    "left": [
        {"label": "Plena", "items": ["Direta, imediata, integral", "Lei não restringe", "Arts. 2º, 14 e 46"]},
        {"label": "Contida", "items": ["Direta e imediata", "Lei pode restringir", "Art. 5º, XIII, XV e LVIII"]},
        {"label": "Limitada", "items": ["Indireta, mediata, reduzida", "Depende de lei", "Art. 37, VII: greve"]},
        {"label": "Institutivas", "items": ["Estruturam órgãos", "Impositivas ou facultativas", "Arts. 33 e 88"]},
        {"label": "Programáticas", "items": ["Metas do Estado", "Saúde, educação, cultura", "Vinculam os Poderes"]},
    ],
    "right": [
        {"label": "Eficácia mínima", "items": ["Revoga normas incompatíveis", "Impede normas contrárias", "Parâmetro de controle"]},
        {"label": "Omissão", "items": ["Mandado de injunção", "ADO", "Greve: Lei 7.783"]},
        {"label": "Art. 5º, § 1º", "items": ["Aplicação imediata", "Máxima efetividade", "Nem todas são plenas"]},
        {"label": "Maria Helena Diniz", "items": ["Absoluta: pétreas", "Restringível = contida", "Complementável = limitada"]},
        {"label": "Segurança pública", "items": ["Policial não faz greve", "Militar: vedação na CF", "ARE 654.432"]},
    ],
}

QUIZ = quiz([
    ("C", "As normas de eficácia limitada têm aplicabilidade indireta, mediata e reduzida.",
     "Dependem de lei para produzir todos os seus efeitos."),
    ("E", "A norma que assegura a liberdade de exercício profissional, atendidas as qualificações que a lei estabelecer, é de eficácia limitada.",
     "É de eficácia contida: o direito vale desde já e a lei pode restringi-lo."),
    ("C", "O art. 196 da Constituição, segundo o qual a saúde é direito de todos e dever do Estado, é norma programática.",
     "Norma de eficácia limitada de princípio programático."),
    ("E", "As normas de eficácia contida, enquanto não editada a lei restritiva, não produzem efeitos.",
     "Produzem efeitos plenos até que a lei restrinja o seu alcance."),
    ("C", "Mesmo as normas de eficácia limitada servem de parâmetro para o controle de constitucionalidade.",
     "Toda norma constitucional tem eficácia jurídica mínima."),
    ("E", "As normas de eficácia plena podem ter o seu alcance restringido por lei ordinária.",
     "A norma de eficácia plena não admite restrição por lei; a que admite é a contida."),
    ("C", "O mandado de injunção é cabível quando a falta de norma regulamentadora torne inviável o exercício de direitos e liberdades constitucionais.",
     "Art. 5º, LXXI. É um dos remédios contra a omissão em norma de eficácia limitada."),
    ("E", "O direito de greve dos servidores públicos é norma de eficácia contida, exercido plenamente até a edição de lei específica.",
     "É norma de eficácia limitada (art. 37, VII)."),
    ("C", "Normas de princípio institutivo são normas de eficácia limitada que preveem a estruturação de órgãos ou institutos por lei.",
     "Ex.: art. 33 (Territórios) e art. 88 (Ministérios)."),
    ("E", "O art. 5º, § 1º, da Constituição torna todas as normas de direitos fundamentais de eficácia plena.",
     "Impõe aplicação imediata, mas há direitos fundamentais de eficácia limitada."),
], 10)

SOURCES = [
    "Constituição Federal de 1988; STF, MI 670, 708 e 712 e ARE 654.432; José Afonso da Silva, Aplicabilidade das normas constitucionais.",
    SRC_R,
]
