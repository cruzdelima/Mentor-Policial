# -- coding: utf-8 --
"""Legislação de Trânsito · Veículos: classificação, registro e licenciamento — RESUMO (revisão)."""
from common import *
from tran_veiculos_aprof import TOPIC

MATERIAL = material(
    "tran-veiculos-01", "TRAN", TOPIC, "resumo",
    "Veículos: classificação, registro e licenciamento", "Legislação de Trânsito · CTB",
    "transito_veiculos", "Transito_Veiculos_RESUMO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 96 a 135",
    ["Veículos: registro", "e licenciamento"], RES_SUB,
    RES_ITEMS("classificação, equipamentos, CRV, CLA e prazos de transferência"),
    "Tópico do edital: Veículos: classificação, registro e licenciamento — Legislação de Trânsito",
    "Base: CTB, arts. 96 a 135; Súmula 585 do STJ.", 30)

THEORY = [
    exam("O que a banca cobra", "Hipóteses de **novo CRV**, prazos de **30 e 60 dias**, licenciamento **anual** e **tacógrafo**."),
    tb(["Tema", "Regra"], [0.28, 0.72], [
        ("**Classificação**", "Tração, **espécie** (passageiros, carga, misto, competição, tração, especial, coleção) e **categoria** (oficial, "
         "diplomático, particular, aluguel, aprendizagem)"),
        ("**Novo CRV**", "Transferência; mudança de **Município**; alteração de característica; mudança de categoria"),
        ("**Prazos**", "Comprador: **30 dias**; vendedor comunica em **60 dias** (senão, solidário nas penalidades, não no IPVA)"),
        ("**Débitos**", "Sem quitação, não há **novo CRV** nem **licenciamento**"),
        ("**Licenciamento**", "**Anual**, no Estado do registro; o 1º junto com o registro; novos e importados dispensados no trajeto"),
        ("**CLA**", "Porte obrigatório, **dispensado** se houver consulta ao sistema"),
        ("**Tacógrafo**", "Escolar; passageiros com **mais de 10 lugares**; carga com PBT **acima de 4.536 kg**"),
        ("**AET**", "Excesso de peso ou dimensões; órgão **rodoviário**; prazo certo, por viagem"),
        ("**Municipal**", "Registro de veículos de **propulsão humana** e **tração animal**"),
    ]),
    bl("Lei 15.153/2025: **transferência eletrônica**, com assinatura qualificada ou avançada e vistoria eletrônica a critério do Estado.",
       "Transporte de passageiros em veículo de carga: só **sem linha regular** de ônibus, a título **precário**.",
       "Sem registro e licenciamento: **gravíssima** + remoção. Sem documento de porte obrigatório: **leve** + retenção."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Novo CRV: **4 hipóteses**.",
       "Comprador: **30 dias**.",
       "Vendedor: **60 dias**.",
       "IPVA: **Súmula 585**.",
       "Licenciamento **anual**.",
       "CLA: consulta **dispensa**.",
       "Tacógrafo: **4.536 kg**.",
       "Carroça: **Município**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "VEÍCULOS",
    "rootSub": "CTB, arts. 96 a 135",
    "left": [
        {"label": "Classificação", "items": ["Tração", "Espécie", "Categoria"]},
        {"label": "Segurança", "items": ["Modificação autorizada", "AET por viagem", "Tacógrafo"]},
        {"label": "Identificação", "items": ["Chassi gravado", "Placas Mercosul", "Moto: só traseira"]},
        {"label": "Infrações", "items": ["Sem licença: gravíssima", "Sem placa: gravíssima", "Sem documento: leve"]},
    ],
    "right": [
        {"label": "Registro", "items": ["DETRAN do domicílio", "CRV físico ou digital", "Transferência eletrônica"]},
        {"label": "Novo CRV", "items": ["Venda", "Outro Município", "Característica ou categoria"]},
        {"label": "Prazos", "items": ["Comprador: 30 dias", "Vendedor: 60 dias", "IPVA fora"]},
        {"label": "Licenciamento", "items": ["Anual", "Débitos quitados", "CLA dispensável"]},
    ],
}

QUIZ = quiz([
    ("C", "A mudança de categoria do veículo, de particular para aluguel, exige a expedição de novo CRV.", "Art. 123, IV."),
    ("E", "A mudança de endereço dentro do mesmo Município exige a imediata expedição de novo CRV.",
     "Comunica-se em 30 dias e aguarda-se o novo licenciamento (art. 123, § 2º)."),
    ("C", "O antigo proprietário que não comunica a venda em sessenta dias responde solidariamente pelas penalidades até a data da comunicação.",
     "Art. 134."),
    ("E", "O veículo pode ser considerado licenciado ainda que existam multas de trânsito pendentes, desde que o IPVA esteja pago.",
     "Exige a quitação também das multas (art. 131, § 2º)."),
    ("C", "Os veículos importados, no trajeto entre a alfândega e o Município de destino, não estão sujeitos ao licenciamento.", "Art. 132."),
    ("E", "Os veículos de transporte de passageiros com mais de oito lugares devem ter tacógrafo.", "Com mais de dez lugares (art. 105, II)."),
    ("C", "Conduzir veículo que não esteja registrado e devidamente licenciado é infração gravíssima, com remoção do veículo.", "Art. 230, V."),
    ("E", "A Autorização Especial de Trânsito é expedida pelo DETRAN e vale por um ano.",
     "É do órgão rodoviário, com prazo certo, para cada viagem (art. 101)."),
    ("C", "O veículo irrecuperável deve ter seu registro baixado.", "Art. 126."),
    ("E", "O porte do CLA é obrigatório em qualquer hipótese, sob pena de remoção do veículo.",
     "É dispensado com consulta ao sistema; a falta é infração leve com retenção (arts. 133 e 232)."),
], 10)

SOURCES = ["CTB, arts. 96 a 135, 230 e 232; Súmula 585 do STJ.", SRC_R]
