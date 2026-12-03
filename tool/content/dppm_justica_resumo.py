# -- coding: utf-8 --
"""Direito Processual Penal Militar · Justiça Militar, aplicação do CPPM, foro e competência — RESUMO (revisão)."""
from common import *
from dppm_justica_aprof import TOPIC

MATERIAL = material(
    "dppm-justica-01", "DPPM", TOPIC, "resumo",
    "Justiça Militar: aplicação do CPPM, foro e competência", "Direito Processual Penal Militar · Jurisdição e competência",
    "processual_penal_militar_justica", "Processual_Penal_Militar_Justica_Competencia_RESUMO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 1º a 6º e 82 a 121",
    ["Justiça Militar:", "foro e competência"], RES_SUB,
    RES_ITEMS("aplicação do CPPM, Justiça Militar estadual, foro, competência e súmulas"),
    "Tópico do edital: Justiça Militar: organização e competência — Direito Processual Penal Militar",
    "Base: CPPM, arts. 1º a 6º e 82 a 121; CF, art. 125.", 25)

THEORY = [
    exam("O que a banca cobra", "**Quem julga** cada caso e o **art. 6º** do CPPM."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Aplicação (art. 1º)", "Paz e guerra; **tratado prevalece** sobre o CPPM"),
        ("Omissões (art. 3º)", "Processo penal comum, jurisprudência, costumes militares, princípios gerais, **analogia**"),
        ("Lei no tempo (art. 5º)", "Imediata, **inclusive** processos pendentes; atos anteriores válidos"),
        ("JM estadual (art. 6º)", "Aplica o CPPM, **salvo** organização, recursos e execução"),
        ("JM da União", "Julga militares das Forças Armadas **e civis**; 2º grau: **STM**"),
        ("JM dos Estados", "Só **militares estaduais**; 2º grau: TJ ou **TJM** (efetivo **> 20 mil**)"),
        ("Juiz de direito singular", "Crimes militares **contra civis** e ações contra **atos disciplinares**"),
        ("Conselho de Justiça", "**Demais** crimes militares; Especial (oficiais) e Permanente (praças, trimestre)"),
        ("Doloso contra a vida de civil", "**Júri**; IPM remetido à justiça comum (art. 82, § 2º)"),
        ("Lugar da infração (art. 88)", "Regra; na tentativa, **último ato de execução**"),
        ("Conexão (art. 102)", "Unidade, **salvo** militar x comum e militar x menores"),
        ("Súmulas do STJ", "**53** (civil: justiça comum), **78** (outro Estado: JM), **90** (crimes separados)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Tratado **prevalece** sobre o CPPM.",
       "Art. 6º: tudo, **menos** organização, recursos e execução.",
       "JM estadual **nunca** julga civil.",
       "Contra civil: **juiz singular**; os demais: **Conselho**.",
       "Doloso contra a vida de civil: **júri**.",
       "TJM: efetivo **acima de 20 mil** (PE não tem).",
       "Crime militar + comum: processos **separados**.",
       "Tentativa: lugar do **último ato**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "JUSTIÇA MILITAR",
    "rootSub": "foro e competência",
    "left": [
        {"label": "Aplicação do CPPM", "items": ["Paz e guerra", "Tratado prevalece", "Lei nova: imediata"]},
        {"label": "Art. 6º", "items": ["Vale na JM estadual", "Exceto organização", "Recursos e execução"]},
        {"label": "JM da União", "items": ["Forças Armadas", "Julga civis", "2º grau: STM"]},
        {"label": "JM dos Estados", "items": ["Só PM e CBM", "Atos disciplinares", "TJ ou TJM (20 mil)"]},
    ],
    "right": [
        {"label": "1º grau estadual", "items": ["Juiz: crime contra civil", "Conselho: os demais", "Especial e Permanente"]},
        {"label": "Foro militar", "items": ["Doloso vida civil: júri", "IPM vai à comum", "Lei 9.299/1996"]},
        {"label": "Competência", "items": ["Lugar da infração", "Residência, prevenção", "Sede do serviço"]},
        {"label": "Súmulas STJ", "items": ["53: civil na comum", "78: outro Estado", "90: separação"]},
    ],
}

QUIZ = quiz([
    ("C", "A Justiça Militar estadual aplica o CPPM, salvo quanto à organização da Justiça, aos recursos e à execução da sentença.", "Art. 6º."),
    ("E", "Em caso de divergência, o CPPM prevalece sobre tratado internacional ratificado pelo Brasil.", "O tratado prevalece (art. 1º, § 1º)."),
    ("C", "A Justiça Militar da União pode julgar civis.", "CF, art. 124; a estadual, não."),
    ("E", "A Justiça Militar estadual julga o civil que comete crime contra a polícia militar.", "Justiça comum estadual (Súmula 53 do STJ)."),
    ("C", "O crime doloso contra a vida de civil praticado por policial militar é julgado pelo tribunal do júri.", "CF, art. 125, § 4º."),
    ("E", "Os crimes militares praticados contra civis são julgados pelo Conselho de Justiça.", "Pelo juiz de direito, singularmente (CF, art. 125, § 5º)."),
    ("C", "O Tribunal de Justiça Militar só pode ser criado nos Estados com efetivo militar superior a vinte mil integrantes.", "CF, art. 125, § 3º."),
    ("E", "Crime militar e crime comum conexos são julgados conjuntamente pela Justiça Militar.", "Há separação (art. 102 e Súmula 90 do STJ)."),
    ("C", "Na tentativa, a competência é do lugar do último ato de execução.", "Art. 88."),
    ("E", "A lei processual penal militar nova não se aplica aos processos já em curso.", "Aplica-se aos pendentes, preservados os atos anteriores (art. 5º)."),
], 10)

SOURCES = ["CPPM, arts. 1º a 6º e 82 a 121; CF, art. 125; Súmulas 53, 78 e 90 do STJ.", SRC_R]
