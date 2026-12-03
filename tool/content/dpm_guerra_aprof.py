# -- coding: utf-8 --
"""Direito Penal Militar · Crimes militares em tempo de guerra — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPM-12"

MATERIAL = material(
    "dpm-guerra-02", "DPM", TOPIC, "aprofundado",
    "Crimes militares em tempo de guerra", "Direito Penal Militar · Parte Especial",
    "penal_militar_guerra_aprofundado", "Penal_Militar_Guerra_APROFUNDADO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 10, 15, 20, 56, 57 e 355 a 408",
    ["Crimes militares", "em tempo de guerra"],
    ["Tempo de guerra, pena de morte, traição, cobardia, espionagem, motim e crimes",
     "na zona de operações, com 20 questões no estilo Cebraspe."],
    [("01", "Tempo de guerra", "início, fim e aplicação das penas com aumento"),
     ("02", "Pena de morte", "guerra declarada, fuzilamento e prazo de sete dias"),
     ("03", "Contra a pátria", "traição, favor ao inimigo, espionagem"),
     ("04", "Contra o dever", "cobardia, fuga, deserção em presença do inimigo"),
     ("05", "Outros crimes", "motim, incitamento, genocídio, saque, furto e roubo"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Crimes militares em tempo de guerra — Direito Penal Militar",
    "Base: CPM, arts. 10, 15, 20, 56, 57, 84, 96 e 355 a 408; CF, art. 5º, XLVII.", 90)

THEORY = [
    exam("Como estudar este material",
         "Este tópico raramente cai em detalhe de tipo. A banca cobra a **lógica geral**: quando começa o **tempo de guerra**, o **aumento de 1/3** das "
         "penas de paz, as regras da **pena de morte** e a escala **morte, grau máximo; reclusão de 20 anos, grau mínimo** dos crimes mais graves."),

    h2("1. Tempo de guerra"),
    key("Início e fim (art. 15)",
        "O tempo de guerra, para a aplicação da lei penal militar, **começa** com a **declaração ou o reconhecimento do estado de guerra**, ou com o "
        "**decreto de mobilização** se nele estiver compreendido aquele reconhecimento, e **termina** quando ordenada a **cessação das hostilidades**."),
    bl("**Crimes militares em tempo de guerra** (art. 10): os crimes **especialmente previstos** para o tempo de guerra (Livro II da Parte Especial); os "
       "crimes militares previstos para o tempo de **paz**; e certos crimes da lei penal comum ou especial praticados em **território nacional ou "
       "ocupado** que atentem contra a segurança externa ou as operações militares.",
       "**Aumento das penas** (art. 20): aos crimes praticados em tempo de guerra aplicam-se as penas do tempo de **paz** com o aumento de **1/3**, salvo "
       "disposição especial.",
       "**Sursis** (art. 84 e seguintes) e **livramento condicional** (art. 96) **não se aplicam** aos crimes cometidos em **tempo de guerra**."),

    h2("2. Pena de morte"),
    key("Base constitucional",
        "A CF (art. 5º, XLVII, a) proíbe a pena de morte, **salvo em caso de guerra declarada**, nos termos do art. 84, XIX. A pena de morte é a primeira "
        "das **penas principais** do CPM (art. 55) e só aparece nos crimes de **tempo de guerra**."),
    tb(["Regra", "Conteúdo"], [0.3, 0.7], [
        ("**Execução** (art. 56)", "Por **fuzilamento**"),
        ("**Comunicação** (art. 57)", "A sentença definitiva é comunicada, logo que passe em julgado, ao **Presidente da República**, e só pode ser executada "
         "**7 dias** depois da comunicação"),
        ("**Exceção** (art. 57, parágrafo único)", "Se imposta em **zona de operações de guerra**, pode ser **imediatamente executada** quando o exigir o "
         "interesse da **ordem e da disciplina** militares"),
        ("**Escala de pena**", "Nos crimes mais graves: **morte, grau máximo; reclusão de 20 anos, grau mínimo**"),
    ]),
    nt("O **Presidente da República** pode, ao receber a comunicação, conceder **graça** ou **comutação** da pena, pela competência do art. 84, XII, da CF."),

    h2("3. Crimes contra a pátria e a soberania"),
    tb(["Crime", "Núcleo", "Pena"], [0.24, 0.5, 0.26], [
        ("**Traição** (art. 355)", "**Tomar armas** o brasileiro contra o Brasil ou Estado aliado, ou prestar serviço nas forças armadas de nação em guerra "
         "contra o Brasil", "**Morte**, grau máximo; **reclusão de 20**, grau mínimo"),
        ("**Favor ao inimigo** (art. 356)", "Favorecer ou tentar favorecer o inimigo, prejudicar ou tentar prejudicar as operações militares", "**Morte / 20**"),
        ("**Tentativa contra a soberania** (art. 357)", "Praticar, em tempo de guerra, o crime contra a **soberania** do art. 142 (tentar submeter o território nacional a país estrangeiro)", "**Morte / 20**"),
        ("**Coação a comandante** (art. 358)", "Obrigar o comandante, por conluio, violência, ameaça ou tumulto, a não agir, cessar a ação, **recuar ou render-se**", "**Morte / 20**"),
        ("**Informação ou auxílio ao inimigo** (art. 359)", "Prestar ao inimigo **informação ou auxílio** que lhe facilite a ação militar", "**Morte / 20**"),
        ("**Espionagem** (art. 366)", "Praticar crimes de **violação de segredo** e espionagem do tempo de paz **em favor do inimigo** ou comprometendo as operações; "
         "forma **culposa**: reclusão de **3 a 6 anos**", "**Morte / 20**"),
    ]),

    h2("4. Crimes contra o dever militar"),
    tb(["Crime", "Núcleo", "Pena"], [0.24, 0.5, 0.26], [
        ("**Cobardia** (art. 363)", "Subtrair-se ou tentar subtrair-se, **por temor**, em presença do inimigo, ao cumprimento do dever militar", "Reclusão de **2 "
         "a 8 anos**"),
        ("**Cobardia qualificada** (art. 364)", "Por temor, em presença do inimigo, provocar a **debandada** da tropa, impedir sua reunião ou causar **alarme** para gerar confusão ou desordem", "**Morte / 20**"),
        ("**Fuga em presença do inimigo** (art. 365)", "Fugir o militar ou incitar à fuga em presença do inimigo", "**Morte / 20**"),
        ("**Deserção em presença do inimigo** (art. 392)", "Desertar em presença do inimigo", "**Morte / 20**"),
    ]),
    trap("Pegadinha: cobardia simples x qualificada",
         "A **cobardia simples** (art. 363) tem pena de **reclusão de 2 a 8 anos**. Só a **qualificada** (art. 364), que provoca debandada, alarme ou impede "
         "a reunião da tropa, chega à **pena de morte**."),

    h2("5. Outros crimes de guerra"),
    bl("**Motim, revolta ou conspiração** (art. 368): para os **cabeças**, **morte**, grau máximo; **reclusão de 15 anos**, grau mínimo; para os demais "
       "agentes, **reclusão de 10 a 30 anos**. Em **presença do inimigo**, as penas sobem: cabeças, morte / 20; demais, morte / 15.",
       "**Incitamento** (art. 370): incitar militares à desobediência, à indisciplina ou à prática de crime militar, **reclusão de 3 a 10 anos**; **em "
       "presença do inimigo** (art. 371), **morte**, grau máximo; reclusão de **10 anos**, grau mínimo.",
       "**Genocídio** (art. 401) praticado em **zona militarmente ocupada**: **morte / 20**.",
       "**Saque** (art. 406) em zona de operações militares ou em território ocupado: **morte / 20**.",
       "**Furto** (art. 404) em **zona de operações** ou território ocupado: reclusão no **dobro** da pena do tempo de paz. **Roubo ou extorsão** (art. "
       "405): **morte** se a pena de paz é de **30 anos** (como no latrocínio); nos demais casos, o **dobro**."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Tempo de guerra**: começa com a **declaração ou reconhecimento** do estado de guerra; termina com a **cessação das hostilidades**.",
       "**Penas de paz** em tempo de guerra: **+ 1/3**.",
       "**Pena de morte**: só em **guerra declarada**; **fuzilamento**; **7 dias** após comunicar o **Presidente**.",
       "**Zona de operações**: execução **imediata** se o exigir a ordem e a disciplina.",
       "**Sem sursis** e **sem livramento condicional** em tempo de guerra.",
       "**Cobardia simples**: 2 a 8 anos; **qualificada**: morte."),
]

QUIZ = quiz([
    ("C", "Para a lei penal militar, o tempo de guerra começa com a declaração ou o reconhecimento do estado de guerra.", "Art. 15."),
    ("E", "O tempo de guerra termina com a assinatura do tratado de paz.", "Termina quando ordenada a cessação das hostilidades (art. 15)."),
    ("C", "Aos crimes de tempo de paz praticados em tempo de guerra aplica-se a pena com aumento de um terço, salvo disposição especial.", "Art. 20."),
    ("E", "A pena de morte pode ser aplicada em tempo de paz aos crimes militares mais graves.", "Só em guerra declarada (CF, art. 5º, XLVII, a)."),
    ("C", "A pena de morte no CPM é executada por fuzilamento.", "Art. 56."),
    ("E", "A sentença de morte pode ser executada imediatamente após o trânsito em julgado, em qualquer caso.", "Em regra, só 7 dias após a comunicação ao Presidente (art. 57)."),
    ("C", "Em zona de operações de guerra, a pena de morte pode ser executada imediatamente quando o exigir a ordem e a disciplina militares.", "Art. 57, parágrafo único."),
    ("E", "A suspensão condicional da pena é aplicável aos crimes cometidos em tempo de guerra.", "Não se aplica (art. 88)."),
    ("C", "O livramento condicional não se aplica ao condenado por crime cometido em tempo de guerra.", "Art. 96."),
    ("E", "A traição é punida com reclusão de dois a oito anos.", "Morte, grau máximo; reclusão de 20 anos, grau mínimo (art. 355)."),
    ("C", "Tomar armas o brasileiro contra o Brasil configura traição.", "Art. 355."),
    ("E", "A cobardia simples é punida com pena de morte.", "Reclusão de 2 a 8 anos (art. 363)."),
    ("C", "A cobardia qualificada é punida com pena de morte, em grau máximo.", "Art. 364."),
    ("E", "A deserção em presença do inimigo tem a mesma pena da deserção em tempo de paz.", "Morte, grau máximo (art. 392)."),
    ("C", "A espionagem em tempo de guerra admite forma culposa, punida com reclusão.", "Art. 366, parágrafo único: 3 a 6 anos."),
    ("E", "No motim em tempo de guerra, todos os agentes recebem a mesma pena.", "Cabeças: morte/15 anos; demais: reclusão de 10 a 30 anos (art. 368)."),
    ("C", "O incitamento em presença do inimigo é punido mais gravemente do que o incitamento simples.", "Arts. 370 e 371."),
    ("E", "O furto praticado em zona de operações militares tem a pena reduzida.", "Aplica-se a pena do tempo de paz em dobro (art. 404)."),
    ("C", "Nos crimes mais graves de tempo de guerra, o grau mínimo é a reclusão de vinte anos.", "Morte, grau máximo; reclusão de 20 anos, grau mínimo."),
    ("E", "A CF admite a pena de morte em caso de grave comoção interna.", "Só em caso de guerra declarada."),
], 20)

SOURCES = ["Código Penal Militar, arts. 10, 15, 20, 55 a 57, 88, 96 e 355 a 408; CF, art. 5º, XLVII, a.", SRC_A]
