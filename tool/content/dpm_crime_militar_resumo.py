# -- coding: utf-8 --
"""Direito Penal Militar · Crime militar e art. 9º do CPM — RESUMO (revisão)."""
from common import *
from dpm_crime_militar_aprof import TOPIC

MATERIAL = material(
    "dpm-crime-militar-01", "DPM", TOPIC, "resumo",
    "Crime militar: conceito, art. 9º do CPM e classificação", "Direito Penal Militar · Parte Geral",
    "penal_militar_crime_militar", "Penal_Militar_Crime_Militar_RESUMO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 9º e 10",
    ["Crime militar", "e o art. 9º do CPM"], RES_SUB,
    RES_ITEMS("classificação, alíneas do art. 9º, júri e competência"),
    "Tópico do edital: Crime militar: conceito, art. 9º do CPM e classificação — Direito Penal Militar",
    "Base: CPM, arts. 9º e 10; CF, arts. 124 e 125.", 30)

THEORY = [
    exam("O que a banca cobra", "Classificação, as **alíneas** do art. 9º, o **júri** e as **súmulas** de competência."),
    bl("Critério **ratione legis**. **Próprio**: só o militar comete (deserção). **Impróprio**: igual na lei comum (homicídio). **Por extensão**: "
       "só na legislação comum, nas hipóteses do art. 9º, II (Lei 13.491/2017).",
       "Prisão sem flagrante nem ordem judicial: só em **transgressão** ou **crime propriamente militar** (CF, art. 5º, LXI)."),
    tb(["Art. 9º", "Hipótese"], [0.14, 0.86], [
        ("**I**", "Crimes só do CPM ou nele definidos de modo diverso, **qualquer que seja o agente**"),
        ("**II, a**", "Militar da **ativa** x militar da **ativa**"),
        ("**II, b**", "Militar da ativa, em **local militar**, x reserva, reformado ou civil"),
        ("**II, c**", "Militar **em serviço** ou em razão da função, **ainda que fora** do local militar"),
        ("**II, d**", "Militar em **manobras ou exercício**"),
        ("**II, e**", "Militar da ativa x **patrimônio** ou **ordem administrativa** militar"),
        ("**III**", "Reserva, reformado ou **civil** contra as **instituições militares** (alíneas a a d)"),
        ("**§ 1º**", "Doloso contra a vida de **civil** por militar: **júri**"),
        ("**§ 2º**", "Forças Armadas em missões do Presidente, Ministro da Defesa, GLO, paz: **JMU**"),
    ]),
    nt("Alínea “f” (arma da corporação) **revogada** em 1996: Súmula 47 do STJ superada."),
    bl("JMU julga **civis**; JME **não** (Súmula 53 do STJ).",
       "JME: juiz de direito **singular** para crimes contra **civis** e ações contra **atos disciplinares**; Conselho de Justiça nos demais.",
       "Súmula 78 do STJ: PM julgado pela Justiça Militar **de sua corporação**, mesmo se o crime ocorreu em outro Estado.",
       "Súmula 90 do STJ: crime militar na JME e crime comum na Justiça comum, **sem unidade** de processo."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Critério **legal**.",
       "Próprio: **só militar**.",
       "Extensão: Lei **13.491/2017**.",
       "Serviço: **ainda que fora**.",
       "Arma da corporação: **não basta**.",
       "Civil: JMU **sim**, JME **não**.",
       "Vida de civil: **júri**.",
       "Súmulas **53, 78 e 90**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CRIME MILITAR",
    "rootSub": "Arts. 9º e 10 do CPM",
    "left": [
        {"label": "Classificação", "items": ["Propriamente militar", "Impropriamente militar", "Por extensão"]},
        {"label": "Inciso I", "items": ["Só no CPM", "Definição diversa", "Qualquer agente"]},
        {"label": "Inciso II", "items": ["Ativa contra ativa", "Em serviço, mesmo fora", "Patrimônio militar"]},
        {"label": "Inciso III", "items": ["Civil e inativo", "Contra instituições", "Local ou função militar"]},
    ],
    "right": [
        {"label": "Júri", "items": ["Vida de civil", "Militar estadual", "Continua crime militar"]},
        {"label": "Forças Armadas", "items": ["Missão presidencial", "GLO e paz", "Justiça Militar da União"]},
        {"label": "JME", "items": ["Só militar estadual", "Juiz singular: civil", "Atos disciplinares"]},
        {"label": "Súmulas STJ", "items": ["53: civil na comum", "78: corporação", "90: sem unidade"]},
    ],
}

QUIZ = quiz([
    ("C", "Crimes previstos apenas na legislação penal comum podem ser militares, se praticados nas hipóteses do art. 9º, II, do CPM.", "Lei 13.491/2017."),
    ("E", "A deserção é crime impropriamente militar.", "É propriamente militar."),
    ("C", "É crime militar o praticado por militar durante manobras contra civil.", "Art. 9º, II, d."),
    ("E", "O uso de arma da corporação torna militar qualquer crime praticado por militar de folga.", "A alínea f foi revogada."),
    ("C", "O civil pode praticar crime militar contra as instituições militares federais.", "Art. 9º, III."),
    ("E", "A Justiça Militar estadual pode julgar civil que pratique crime contra a Polícia Militar.", "Súmula 53 do STJ."),
    ("C", "O homicídio doloso de civil praticado por policial militar é julgado pelo Tribunal do Júri.", "Art. 9º, § 1º."),
    ("E", "A Justiça Militar estadual não tem competência para ações judiciais contra atos disciplinares militares.", "Tem (CF, art. 125, § 4º)."),
    ("C", "O policial militar é julgado pela Justiça Militar de sua corporação ainda que o crime tenha ocorrido em outro Estado.", "Súmula 78 do STJ."),
    ("E", "Havendo crime militar e crime comum simultâneos, a Justiça Militar julga ambos, por conexão.", "Súmula 90 do STJ."),
], 10)

SOURCES = ["CPM, arts. 9º e 10; CF, arts. 124 e 125; Súmulas 47, 53, 78 e 90 do STJ.", SRC_R]
