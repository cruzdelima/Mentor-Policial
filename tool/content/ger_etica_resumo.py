# -- coding: utf-8 --
"""Conhecimentos Gerais e Ética · Ética e moral; ética no serviço público — RESUMO (revisão)."""
from common import *
from ger_etica_aprof import TOPIC

MATERIAL = material(
    "ger-etica-01", "GER", TOPIC, "resumo",
    "Ética e moral; ética no serviço público", "Conhecimentos Gerais e Ética · Ética e cidadania",
    "etica_servico_publico", "Etica_ServicoPublico_RESUMO.pdf",
    "Ética e cidadania  ·  Decretos 1.171/1994, 6.029/2007 e 9.203/2017",
    ["Ética no", "serviço público"], RES_SUB,
    RES_ITEMS("ética e moral, Código de Ética, comissões, LAI, conflito de interesses e nepotismo"),
    "Tópico do edital: Ética e moral; ética no serviço público — Conhecimentos Gerais e Ética",
    "Base: Decretos 1.171/1994, 6.029/2007, 7.203/2010, 7.724/2012 e 9.203/2017; Leis 12.527/2011 e 12.813/2013; SV 13.", 30)

THEORY = [
    exam("O que a banca cobra", "Conceitos de **ética e moral**, a **letra** dos decretos e os **números** da LAI e das comissões."),
    tb(["Tema", "Regra"], [0.3, 0.7], [
        ("**Ética x moral**", "Ética: **reflexão**, universal; moral: **normas e costumes**, cultural e histórica"),
        ("**Moralidade**", "CF, art. 37; dever do servidor (Lei 8.112, art. 116, IX)"),
        ("**Governança (9.203/2017)**", "**Liderança, estratégia e controle**; princípios: capacidade de resposta, integridade, confiabilidade, "
         "melhoria regulatória, prestação de contas, transparência"),
        ("**Código de Ética (1.171/1994)**", "Honesto x desonesto; **bem comum**; vida privada conta; **direito à verdade**; filas = dano moral; "
         "pena única: **censura**"),
        ("**Servidor (Código)**", "Qualquer vínculo, inclusive **temporário** e **sem remuneração**"),
        ("**CEP (6.029/2007)**", "**7** membros, designados pelo Presidente; **3 anos**, uma recondução; sem remuneração"),
        ("**Comissões dos órgãos**", "**3 titulares + 3 suplentes**, quadro permanente, **3 anos**; denunciante sob reserva **se quiser**"),
        ("**Alta Administração**", "Informações à CEP em **10 dias**; sanções: **advertência** (no cargo) e **censura ética** (fora)"),
        ("**LAI**", "Sem exigir **motivo**; **20 + 10** dias; recurso em **10**, decisão em **5**; 25/15/5 anos; pessoais **100**"),
        ("**Conflito (12.813/2013)**", "Independe de dano ou vantagem; quarentena de **6 meses**; consulta à **CEP** ou à **CGU**"),
        ("**Nepotismo**", "Até o **3º grau** (inclui afinidade e cruzado); **primo é 4º grau**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Ética **reflete**; moral **prescreve**.",
       "Governança: **liderança, estratégia, controle**.",
       "Comissão aplica só **censura**.",
       "CEP: **7** e **3 anos**.",
       "Comissões: **3 + 3**.",
       "LAI: **20 + 10** dias.",
       "Quarentena: **6 meses**.",
       "Nepotismo: **3º grau**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ÉTICA PÚBLICA",
    "rootSub": "Ética e cidadania",
    "left": [
        {"label": "Conceitos", "items": ["Ética: reflexão", "Moral: costumes", "Integridade"]},
        {"label": "Governança", "items": ["Liderança", "Estratégia", "Controle"]},
        {"label": "Código 1.171", "items": ["Bem comum", "Direito à verdade", "Pena: censura"]},
        {"label": "Gestão da ética", "items": ["CEP: 7 membros", "Comissões: 3 + 3", "Mandato: 3 anos"]},
    ],
    "right": [
        {"label": "Alta Administração", "items": ["Informações em 10 dias", "Presentes vedados", "Advertência e censura"]},
        {"label": "LAI", "items": ["Sem motivo", "20 + 10 dias", "25, 15 e 5 anos"]},
        {"label": "Conflito", "items": ["Sem dano ou vantagem", "Quarentena: 6 meses", "CEP ou CGU"]},
        {"label": "Nepotismo", "items": ["Até o 3º grau", "Afinidade e cruzado", "Primo: 4º grau"]},
    ],
}

QUIZ = quiz([
    ("C", "A moral tem caráter prático e normativo, enquanto a ética tem caráter reflexivo e teórico.", "Distinção clássica."),
    ("E", "A Comissão de Ética do órgão pode aplicar a pena de demissão ao servidor que violar o Código de Ética.",
     "Aplica apenas censura; demissão é penalidade disciplinar da Lei 8.112."),
    ("C", "As comissões de ética dos órgãos federais são compostas por três membros titulares e três suplentes, com mandatos de três anos.",
     "Decreto 6.029/2007."),
    ("E", "A autoridade da Alta Administração Federal que já deixou o cargo não pode mais ser sancionada pela CEP.",
     "Pode receber censura ética."),
    ("C", "Na LAI, as informações pessoais têm acesso restrito por até cem anos.", "Art. 31."),
    ("E", "A informação classificada como ultrassecreta tem prazo máximo de restrição de quinze anos.", "São 25 anos; 15 é a secreta."),
    ("C", "Após deixar o cargo, o agente público não pode, a qualquer tempo, divulgar ou usar informação privilegiada obtida no exercício.",
     "Lei 12.813, art. 6º, I."),
    ("E", "A Súmula Vinculante 13 alcança parentes até o 4º grau.", "Alcança até o 3º grau, inclusive."),
    ("C", "O nepotismo cruzado, por designações recíprocas, também viola a Constituição.", "SV 13."),
    ("E", "Pelo Decreto 9.203/2017, os princípios da governança pública são apenas a legalidade e a eficiência.",
     "São capacidade de resposta, integridade, confiabilidade, melhoria regulatória, prestação de contas e transparência."),
], 10)

SOURCES = ["Decretos 1.171/1994, 6.029/2007, 7.203/2010, 7.724/2012 e 9.203/2017; Leis 12.527/2011 e 12.813/2013; SV 13.", SRC_R]
