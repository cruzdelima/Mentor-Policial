# -- coding: utf-8 --
"""Direito Processual Penal Militar · Polícia judiciária militar e inquérito policial militar — RESUMO (revisão)."""
from common import *
from dppm_ipm_aprof import TOPIC

MATERIAL = material(
    "dppm-ipm-01", "DPPM", TOPIC, "resumo",
    "Polícia judiciária militar e inquérito policial militar", "Direito Processual Penal Militar · Investigação",
    "processual_penal_militar_ipm", "Processual_Penal_Militar_PJM_IPM_RESUMO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 7º a 28",
    ["Polícia judiciária militar", "e inquérito policial militar"], RES_SUB,
    RES_ITEMS("delegação, instauração, prazos, detenção, arquivamento e dispensa"),
    "Tópico do edital: Polícia judiciária militar e inquérito policial militar — Direito Processual Penal Militar",
    "Base: CPPM, arts. 7º a 28 (art. 16-A pela Lei 13.964/2019).", 25)

THEORY = [
    exam("O que a banca cobra", "**Números** (prazos e postos) e **quem pode** fazer o quê no IPM."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Delegação (art. 7º)", "A oficial **da ativa**, fim específico, tempo limitado"),
        ("Encarregado", "Posto **superior**; ou mesmo posto e **mais antigo**; se possível, **capitão** ou acima"),
        ("Indiciado da reserva", "**Não prevalece** a antiguidade de posto"),
        ("Natureza (art. 9º)", "Apuração **sumária**, **instrução provisória**; perícias são instrutórias"),
        ("Instauração (art. 10)", "**Portaria**: ofício, delegação, requisição do MP, tribunal, ofendido, sindicância"),
        ("Escrivão (art. 11)", "Tenente (indiciado oficial); sargento a subtenente (demais)"),
        ("Horário (art. 19)", "**7 às 18 h**; testemunha: até **4 h** seguidas"),
        ("Força letal (art. 16-A)", "Defensor em **48 h**; sem defensor, a instituição indica em **48 h**"),
        ("Prazos (art. 20)", "Preso **20**; solto **40 + 20**"),
        ("Detenção (art. 18)", "**30 + 20** dias, comunicada ao juiz"),
        ("Incomunicabilidade (art. 17)", "**3 dias**; não recepcionada (doutrina)"),
        ("Arquivamento (art. 24)", "Autoridade militar **não arquiva**; novas provas: novo IPM"),
        ("Dispensa (art. 28)", "Fato e autoria provados; honra por escrito; CPM, arts. **341 e 349**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Encarregado: **superior** ou igual **mais antigo**.",
       "IPM: **portaria**, sempre.",
       "Preso **20**, solto **40 + 20**.",
       "Detenção: **30 + 20**.",
       "Militar **não arquiva** IPM.",
       "Volta à PJM: só por **MP ou juiz** (20 dias).",
       "Força letal: defensor em **48 h**.",
       "SV 14: defensor vê o que já está **documentado**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "IPM",
    "rootSub": "CPPM, arts. 7º a 28",
    "left": [
        {"label": "Polícia judiciária", "items": ["Autoridade com comando", "Delega a oficial ativo", "Fim e prazo definidos"]},
        {"label": "Encarregado", "items": ["Posto superior", "Ou igual mais antigo", "Capitão ou acima"]},
        {"label": "Natureza", "items": ["Apuração sumária", "Instrução provisória", "Perícia é instrutória"]},
        {"label": "Instauração", "items": ["Sempre por portaria", "Ofício ou requisição", "Ofendido, sindicância"]},
    ],
    "right": [
        {"label": "Prazos", "items": ["Preso: 20 dias", "Solto: 40 + 20 dias", "Volta à PJM: 20 dias"]},
        {"label": "Indiciado", "items": ["Detenção 30 + 20", "Incomunicável 3 dias", "Força letal: 48 h"]},
        {"label": "Encerramento", "items": ["Relatório e solução", "Militar não arquiva", "Nova prova, novo IPM"]},
        {"label": "Dispensa", "items": ["Fato e autor provados", "Honra por escrito", "CPM, 341 e 349"]},
    ],
}

QUIZ = quiz([
    ("C", "O encarregado do IPM deve ter posto superior ao do indiciado ou, não sendo possível, o mesmo posto e maior antiguidade.", "Art. 7º, §§ 2º e 3º."),
    ("E", "A delegação das atribuições de polícia judiciária militar pode recair em oficial da reserva não convocado, por prazo indeterminado.",
     "Recai em oficiais da ativa, para fins especificados e por tempo limitado (art. 7º, § 1º)."),
    ("C", "O IPM é sempre instaurado mediante portaria.", "Art. 10."),
    ("E", "Com o indiciado preso, o IPM deve ser concluído em quarenta dias.", "Vinte dias (art. 20)."),
    ("C", "O prazo do IPM com indiciado solto pode ser prorrogado por mais vinte dias pela autoridade militar superior.", "Art. 20, § 1º."),
    ("E", "A autoridade militar pode arquivar o IPM quando concluir que não houve crime.", "É vedado (art. 24)."),
    ("C", "O indiciado pode ser detido durante as investigações por até trinta dias, com comunicação à autoridade judiciária.", "Art. 18."),
    ("E", "O IPM não pode ser dispensado em nenhuma hipótese.", "O art. 28 prevê hipóteses de dispensa."),
    ("C", "Os exames e perícias realizados regularmente no IPM são efetivamente instrutórios da ação penal.", "Art. 9º, parágrafo único."),
    ("E", "O policial militar investigado por uso de força letal só pode constituir defensor após o recebimento da denúncia.",
     "Pode constituir defensor já no IPM, em até 48 horas da citação (art. 16-A)."),
], 10)

SOURCES = ["CPPM, arts. 7º a 28; Súmula Vinculante 14.", SRC_R]
