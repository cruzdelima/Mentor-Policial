# -- coding: utf-8 --
"""Legislação de Trânsito · Normas gerais de circulação e conduta — RESUMO (revisão)."""
from common import *
from tran_circulacao_aprof import TOPIC

MATERIAL = material(
    "tran-circulacao-01", "TRAN", TOPIC, "resumo",
    "Normas gerais de circulação e conduta", "Legislação de Trânsito · CTB",
    "transito_circulacao", "Transito_Circulacao_RESUMO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 26 a 67-E",
    ["Normas gerais de", "circulação e conduta"], RES_SUB,
    RES_ITEMS("preferência, ultrapassagem, luzes, velocidades e tempo de direção"),
    "Tópico do edital: Normas gerais de circulação e conduta — Legislação de Trânsito",
    "Base: CTB, arts. 26 a 67-E.", 35)

THEORY = [
    exam("O que a banca cobra", "Preferência, ultrapassagem, **luzes**, **velocidades** do art. 61, crianças e **tempo de direção**."),
    bl("Cruzamento sem sinal: **rodovia** > quem está na **rotatória** > quem vem pela **direita**.",
       "Maior pelo menor; motorizado pelo não motorizado; **todos** pelo pedestre.",
       "Ultrapassagem **pela esquerda** (exceto se o da frente vai entrar à esquerda); proibida em curva e aclive sem visibilidade, ponte, "
       "viaduto, passagem de nível, faixa de pedestres e **interseções**.",
       "Ultrapassado: vai para a direita **sem acelerar**. Coletivo parado: **reduzir** e dar preferência ao pedestre.",
       "Emergência: livre circulação, parada e estacionamento **só em serviço de urgência**; demais condutores liberam a **faixa da esquerda**.",
       "Conversão à esquerda em via com acostamento: **aguardar no acostamento à direita**."),
    tb(["Tema", "Número"], [0.42, 0.58], [
        ("Trânsito rápido / arterial / coletora / local", "**80 / 60 / 40 / 30 km/h**"),
        ("Rodovia pista dupla", "**110** (autos, camionetas, caminhonetes, motos) / **90** demais"),
        ("Rodovia pista simples", "**100** / **90**"),
        ("Estrada (não pavimentada)", "**60 km/h**"),
        ("Velocidade mínima", "**Metade** da máxima"),
        ("Crianças no banco traseiro", "**Menos de 10 anos e menos de 1,45 m**"),
        ("Direção ininterrupta", "Máximo **5h30**"),
        ("Pausas", "Carga: **30 min a cada 6 h**; passageiros: **30 min a cada 4 h**"),
        ("Descanso diário", "**11 h** em 24 h (8 h seguidas no 1º período)"),
    ]),
    nt("Farol de dia: rodovia de **pista simples fora do perímetro urbano**, veículo **sem DRL**; também em túnel, chuva, neblina e cerração. "
       "Moto e ciclomotor: luz baixa **sempre**."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Rodovia, rotatória, **direita**.",
       "Ultrapassar **pela esquerda**.",
       "Sirene só em **urgência**.",
       "80, 60, 40, **30**.",
       "110/90 e **100/90**.",
       "Mínima: **metade**.",
       "**10 anos e 1,45 m**.",
       "**5h30** de direção."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CIRCULAÇÃO",
    "rootSub": "CTB, arts. 26 a 67-E",
    "left": [
        {"label": "Preferência", "items": ["Rodovia", "Rotatória: quem está", "Quem vem pela direita"]},
        {"label": "Ultrapassagem", "items": ["Pela esquerda", "Proibida em curva e ponte", "Ultrapassado não acelera"]},
        {"label": "Emergência", "items": ["Luz vermelha e sirene", "Só em urgência", "Liberar a esquerda"]},
        {"label": "Luzes", "items": ["Baixa à noite e túnel", "Pista simples sem DRL", "Moto: sempre"]},
    ],
    "right": [
        {"label": "Urbanas", "items": ["Trânsito rápido: 80", "Arterial 60, coletora 40", "Local: 30"]},
        {"label": "Rurais", "items": ["Dupla: 110 e 90", "Simples: 100 e 90", "Estrada: 60"]},
        {"label": "Segurança", "items": ["Cinto em todas as vias", "Menor de 10 anos", "Menos de 1,45 m"]},
        {"label": "Profissional", "items": ["Máximo 5h30", "Pausa de 30 min", "11 h de descanso"]},
    ],
}

QUIZ = quiz([
    ("C", "Em cruzamento não sinalizado, não se tratando de rodovia nem de rotatória, tem preferência o veículo que vier pela direita do condutor.",
     "Art. 29, III, c."),
    ("E", "Os veículos não motorizados são responsáveis pela segurança dos motorizados, por serem mais lentos.",
     "É o contrário: motorizados respondem pelos não motorizados (art. 29, § 2º)."),
    ("C", "É proibida a ultrapassagem nas interseções e suas proximidades.", "Art. 33."),
    ("E", "Em via coletora sem sinalização, a velocidade máxima é de 60 km/h.", "Coletora: 40 km/h."),
    ("C", "Em estrada sem sinalização regulamentadora, a velocidade máxima é de 60 km/h.", "Art. 61, § 1º, II, c."),
    ("E", "Em rodovia de pista dupla cuja máxima é de 110 km/h, a velocidade mínima é de 60 km/h.", "Metade: 55 km/h (art. 62)."),
    ("C", "O pisca-alerta deve ser usado em imobilizações ou situações de emergência.", "Art. 40, V."),
    ("E", "O uso da buzina é livre fora das áreas urbanas, inclusive em toques prolongados.", "Só toque breve (art. 41)."),
    ("C", "O motorista profissional deve cumprir onze horas de descanso a cada vinte e quatro horas, podendo fracioná-las.", "Art. 67-C, § 3º."),
    ("E", "Os ciclomotores podem circular nas vias de trânsito rápido, desde que pela faixa da direita.", "São proibidos nessas vias (art. 57)."),
], 10)

SOURCES = ["CTB, arts. 26 a 67-E.", SRC_R]
