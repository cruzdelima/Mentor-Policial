# -- coding: utf-8 --
"""Direitos Humanos · Estatuto da Pessoa Idosa (Lei 10.741/2003) — RESUMO (revisão)."""
from common import *
from dh_idosa_aprof import TOPIC

MATERIAL = material(
    "dh-idosa-01", "DH", TOPIC, "resumo",
    "Estatuto da Pessoa Idosa (Lei 10.741/2003)", "Direitos Humanos · Proteção específica",
    "direitos_humanos_pessoa_idosa", "Direitos_Humanos_Estatuto_Pessoa_Idosa_RESUMO.pdf",
    "Direitos Humanos  ·  Lei 10.741/2003",
    ["Estatuto da", "Pessoa Idosa"], RES_SUB,
    RES_ITEMS("idades, percentuais, proteção e crimes"),
    "Tópico do edital: Estatuto da Pessoa Idosa (Lei 10.741/2003) — Direitos Humanos",
    "Base: Lei 10.741/2003, atualizada pelas Leis 13.466/2017 e 14.423/2022.", 25)

THEORY = [
    exam("O que a banca cobra", "Os **números** do Estatuto e as regras dos **crimes**."),
    tb(["Número", "Regra"], [0.2, 0.8], [
        ("**60 anos**", "Pessoa idosa; prioridade processual"),
        ("**65 anos**", "Gratuidade no transporte **urbano** e **BPC** de 1 salário mínimo"),
        ("**80 anos**", "**Prioridade especial**, inclusive na saúde e nos processos"),
        ("**10%**", "Assentos reservados no transporte coletivo urbano"),
        ("**2 vagas**", "Gratuitas por veículo no **interestadual** (renda até 2 SM); demais, **50%** de desconto"),
        ("**50%**", "Desconto mínimo em eventos culturais, esportivos e de lazer"),
        ("**3%**", "Unidades residenciais em programas habitacionais"),
        ("**5%**", "Vagas em estacionamentos"),
        ("**70%**", "Teto de participação no custeio de ILPI, sobre o benefício"),
        ("**4 anos**", "Pena máxima para o **rito** da Lei 9.099"),
    ]),
    bl("Alimentos: obrigação **solidária**; transação referendada por **MP ou Defensoria** = título **extrajudicial**.",
       "Planos de saúde: vedada cobrança diferenciada **por idade**; violência: **notificação compulsória**.",
       "Concurso: sem limite de idade (salvo natureza do cargo); desempate pela **maior idade**.",
       "Medidas de proteção: determinadas pelo **MP** ou pelo **Judiciário**.",
       "Prioridade processual não cessa com a morte: estende-se ao cônjuge ou companheiro com **60+**.",
       "Crimes: ação **pública incondicionada**; sem as imunidades dos arts. **181 e 182 do CP**; rito da Lei 9.099 **sem** benefícios (ADI 3.096)."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("60: pessoa idosa.",
       "65: transporte urbano e BPC.",
       "80: prioridade **especial**.",
       "Alimentos: **solidários**.",
       "Desempate: o **mais velho**.",
       "Interestadual: **2 vagas**.",
       "Estacionamento: **5%**.",
       "Crime: ação **incondicionada**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEI 10.741/2003",
    "rootSub": "Estatuto da Pessoa Idosa",
    "left": [
        {"label": "Idades", "items": ["60: pessoa idosa", "65: transporte e BPC", "80: prioridade especial"]},
        {"label": "Prioridade", "items": ["Atendimento imediato", "Políticas públicas", "Restituição do IR"]},
        {"label": "Alimentos", "items": ["Obrigação solidária", "Transação no MP", "Título extrajudicial"]},
        {"label": "Saúde", "items": ["Remédios gratuitos", "Plano sem reajuste etário", "Notificação de violência"]},
    ],
    "right": [
        {"label": "Transporte", "items": ["Dez por cento dos assentos", "Duas vagas interestaduais", "Desconto de 50%"]},
        {"label": "Moradia", "items": ["Três por cento", "Sem barreiras", "ILPI até 70%"]},
        {"label": "Proteção", "items": ["MP ou Judiciário", "Abrigo temporário", "Prioridade processual"]},
        {"label": "Crimes", "items": ["Ação incondicionada", "Rito da Lei 9.099", "Sem imunidade familiar"]},
    ],
}

QUIZ = quiz([
    ("C", "É assegurada prioridade especial às pessoas idosas maiores de oitenta anos.", "Art. 3º, § 2º."),
    ("E", "A obrigação alimentar devida à pessoa idosa não é solidária.", "É solidária (art. 12)."),
    ("C", "É vedada a cobrança de valores diferenciados nos planos de saúde em razão da idade da pessoa idosa.", "Art. 15, § 3º."),
    ("E", "No concurso público, o primeiro critério de desempate é o tempo de serviço público.", "É a idade, preferindo-se a mais elevada (art. 27)."),
    ("C", "O BPC é assegurado à pessoa idosa a partir de sessenta e cinco anos sem meios de subsistência.", "Art. 34."),
    ("E", "São reservados vinte por cento dos assentos do transporte coletivo urbano às pessoas idosas.", "São 10% (art. 39, § 2º)."),
    ("C", "Às pessoas idosas são reservadas cinco por cento das vagas nos estacionamentos públicos e privados.", "Art. 41."),
    ("E", "A prioridade processual da pessoa idosa cessa com sua morte.", "Estende-se ao cônjuge ou companheiro com 60 anos ou mais (art. 71, § 2º)."),
    ("C", "Os crimes do Estatuto são de ação penal pública incondicionada.", "Art. 95."),
    ("E", "Aos crimes do Estatuto com pena máxima de até quatro anos aplicam-se a transação penal e a suspensão condicional do processo, segundo o STF.", "Aplica-se só o procedimento da Lei 9.099 (ADI 3.096)."),
], 10)

SOURCES = ["Lei 10.741/2003, com as Leis 13.466/2017 e 14.423/2022; STF, ADI 3.096.", SRC_R]
