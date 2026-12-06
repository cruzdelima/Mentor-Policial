# -- coding: utf-8 --
"""Química · Produtos químicos perigosos — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:produtos-quimicos-perigosos"

MATERIAL = material(
    "qui-perigosos-02", "QUI", TOPIC, "aprofundado",
    "Produtos químicos perigosos", "Química · Produtos perigosos",
    "quimica_produtos_perigosos_aprofundado", "Quimica_Produtos_Perigosos_APROFUNDADO.pdf",
    "Química  ·  Produtos perigosos",
    ["Produtos químicos", "perigosos"],
    ["Substâncias inflamáveis, oxidantes, corrosivas, tóxicas e reativas, classes de risco da ONU, painel de segurança e",
     "rótulos, incompatibilidades químicas e Ficha com Dados de Segurança (FDS), com 20 questões no estilo Cebraspe."],
    [("01", "Tipos de perigo", "inflamáveis, oxidantes, corrosivos, tóxicos e reativos"),
     ("02", "Classes de risco", "as 9 classes da ONU"),
     ("03", "Identificação no transporte", "painel de segurança, número ONU e rótulo"),
     ("04", "Incompatibilidades", "misturas que geram fogo, explosão ou gás tóxico"),
     ("05", "FDS e GHS", "as 16 seções e os pictogramas"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Produtos químicos perigosos — Química",
    "Base: Resolução ANTT 5.998/2022 (transporte terrestre de produtos perigosos); ABNT NBR 14725 (FDS); GHS da ONU.", 65)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra a **leitura do painel de segurança** (número de risco em cima, número ONU embaixo; **X** = reage perigosamente com **água**), as **classes "
         "de risco**, as **incompatibilidades** clássicas (água sanitária com amônia ou com ácido; oxidante com combustível) e o conteúdo da **FDS**. São "
         "informações usadas na primeira resposta a acidentes com produtos perigosos."),

    h2("1. Tipos de perigo"),
    tb(["Perigo", "Característica", "Exemplos"], [0.18, 0.44, 0.38], [
        ("**Inflamáveis**", "Queimam com facilidade; baixo ponto de fulgor", "Gasolina, etanol, acetona, GLP, hidrogênio"),
        ("**Oxidantes**", "Fornecem oxigênio e **intensificam** a combustão de outros materiais", "Nitrato de amônio, peróxido de hidrogênio concentrado, permanganato, hipoclorito"),
        ("**Corrosivos**", "Destroem tecidos vivos e materiais (metais)", "Ácido sulfúrico, ácido clorídrico, soda cáustica"),
        ("**Tóxicos**", "Causam dano à saúde por inalação, ingestão ou contato com a pele", "Cloro, amônia, cianetos, monóxido de carbono, agrotóxicos"),
        ("**Reativos**", "Reagem violentamente (com água, ar ou entre si), podendo explodir", "Sódio e potássio metálicos, carbureto de cálcio, peróxidos orgânicos"),
    ]),

    h2("2. Classes de risco (ONU)"),
    tb(["Classe", "Produtos"], [0.12, 0.88], [
        ("**1**", "**Explosivos**"),
        ("**2**", "**Gases**: 2.1 inflamáveis (GLP); 2.2 não inflamáveis e não tóxicos (nitrogênio, CO2); 2.3 tóxicos (cloro)"),
        ("**3**", "**Líquidos inflamáveis** (gasolina, etanol, diesel)"),
        ("**4**", "**Sólidos inflamáveis** (4.1); sujeitos à **combustão espontânea** (4.2); que, em contato com **água**, emitem gases inflamáveis (4.3)"),
        ("**5**", "**Oxidantes** (5.1) e **peróxidos orgânicos** (5.2)"),
        ("**6**", "**Tóxicos** (6.1) e **infectantes** (6.2)"),
        ("**7**", "**Radioativos**"),
        ("**8**", "**Corrosivos**"),
        ("**9**", "**Substâncias e artigos perigosos diversos** (inclusive perigosos ao meio ambiente)"),
    ]),

    h2("3. Identificação no transporte"),
    bl("**Painel de segurança**: placa **laranja** retangular nos veículos. Em **cima**, o **número de risco**; **embaixo**, o **número ONU** (identifica o produto).",
       "**Número de risco**: o 1º algarismo indica o **risco principal** e os seguintes, os **subsidiários**: **2** gás; **3** líquido inflamável; **4** sólido "
       "inflamável; **5** oxidante; **6** tóxico; **7** radioativo; **8** corrosivo; **9** risco de reação violenta. **Algarismo repetido** indica "
       "**intensificação** do risco; **0** indica que não há risco subsidiário; a letra **X** antes do número indica que o produto **reage perigosamente com "
       "água**.",
       "Exemplos: **33 / 1203** = gasolina (líquido **muito** inflamável); **30 / 1202** = óleo diesel; **23 / 1075** = GLP (gás inflamável); **268 / 1005** = "
       "amônia anidra (gás tóxico e corrosivo).",
       "**Rótulo de risco**: losango com **símbolo**, cor e **número da classe** (chama para inflamáveis; caveira para tóxicos; trevo para radioativos).",
       "Fontes de consulta na emergência: o **Manual para Atendimento a Emergências com Produtos Perigosos** (ABIQUIM), que orienta pelo número ONU, e a "
       "**FDS** do produto."),
    trap("Pegadinha: o X do painel",
         "Um painel **X423** indica produto que **reage perigosamente com a água** (no caso, emitindo gás inflamável). **Não** se aplica água nesses produtos. "
         "O X não significa “explosivo”."),

    h2("4. Incompatibilidades químicas"),
    tb(["Mistura", "Consequência"], [0.45, 0.55], [
        ("**Oxidante + combustível** (ou redutor)", "Incêndio ou **explosão** (nitrato de amônio com óleo, permanganato com glicerina)"),
        ("**Água sanitária (hipoclorito) + ácido**", "Libera **cloro gasoso** (Cl2), tóxico"),
        ("**Água sanitária + amônia**", "Forma **cloraminas**, gases tóxicos"),
        ("**Ácido + cianeto ou sulfeto**", "Libera **HCN** ou **H2S**, extremamente tóxicos"),
        ("**Ácido forte + base forte** (concentrados)", "Reação muito **exotérmica**, com respingos"),
        ("**Metais alcalinos ou carbureto + água**", "Liberam **H2** ou **acetileno** (inflamáveis) com calor"),
        ("**Água adicionada ao ácido sulfúrico concentrado**", "Fervura violenta e projeção: sempre **ácido na água**"),
    ]),
    bl("No armazenamento, separam-se os produtos **incompatíveis** (oxidantes longe de inflamáveis; ácidos longe de bases e de cianetos)."),

    h2("5. FDS e GHS"),
    bl("A **Ficha com Dados de Segurança (FDS)**, antes chamada **FISPQ**, segue a **ABNT NBR 14725** e o **GHS** (Sistema Globalmente Harmonizado). Deve "
       "acompanhar o produto e ter **16 seções**.",
       "Seções: 1 identificação; **2 identificação de perigos**; 3 composição; **4 primeiros socorros**; **5 medidas de combate a incêndio**; **6 medidas de "
       "controle para derramamento ou vazamento**; 7 manuseio e armazenamento; **8 controle de exposição e EPI**; 9 propriedades físico-químicas (inclui ponto "
       "de fulgor e limites de inflamabilidade); **10 estabilidade e reatividade** (inclui incompatibilidades); 11 toxicologia; 12 ecologia; 13 descarte; 14 "
       "transporte; 15 regulamentação; 16 outras informações.",
       "**Pictogramas GHS** (losango de borda vermelha): **chama** (inflamável), **chama sobre círculo** (oxidante), **bomba explodindo** (explosivo), "
       "**cilindro de gás** (gás sob pressão), **corrosão**, **caveira** (toxicidade aguda), **ponto de exclamação** (irritante, nocivo), **perigo à saúde** "
       "(silhueta humana: cancerígeno, mutagênico) e **meio ambiente** (árvore e peixe)."),
    key("Na primeira resposta",
        "Identifique o produto à **distância** (painel, rótulo, documentos), aproxime-se **com o vento pelas costas** e de local **mais alto**, isole a área e "
        "consulte o manual de emergência e a FDS antes de agir."),

    h2("6. Como o Cebraspe cobra"),
    bl("Painel: **risco em cima**, **ONU embaixo**.",
       "Algarismo dobrado: risco **intensificado**; **X**: reage com **água**.",
       "Classe 3: **líquidos inflamáveis**; 8: **corrosivos**; 5: **oxidantes**.",
       "Hipoclorito + ácido: **cloro**; + amônia: **cloraminas**.",
       "FDS: **16 seções** (antiga FISPQ).",
       "Chama sobre círculo: **oxidante**."),
]

QUIZ = quiz([
    ("C", "Substâncias oxidantes podem intensificar a combustão de outros materiais.", "Fornecem oxigênio."),
    ("E", "Os corrosivos atacam apenas metais, sem efeito sobre tecidos vivos.", "Destroem tecidos e materiais."),
    ("C", "Na classificação da ONU, a classe 3 corresponde aos líquidos inflamáveis.", "Gasolina, etanol."),
    ("E", "A classe 8 corresponde aos materiais radioativos.", "Classe 7; a 8 é dos corrosivos."),
    ("C", "A subclasse 2.1 corresponde aos gases inflamáveis, como o GLP.", "Gases."),
    ("C", "No painel de segurança, o número de risco fica na parte superior e o número ONU, na inferior.", "Disposição."),
    ("E", "O número ONU indica o grau de risco do produto.", "Identifica o produto; o risco está em cima."),
    ("C", "No número de risco, a repetição de um algarismo indica a intensificação do risco.", "Ex.: 33."),
    ("C", "A letra X antes do número de risco indica que o produto reage perigosamente com a água.", "Não usar água."),
    ("E", "O painel 33/1203 identifica um gás tóxico.", "Gasolina: líquido muito inflamável."),
    ("C", "Misturar água sanitária com ácido pode liberar cloro gasoso.", "Cl2 tóxico."),
    ("C", "A mistura de água sanitária com amônia pode formar cloraminas tóxicas.", "Incompatibilidade."),
    ("E", "A mistura de ácidos com cianetos é segura, pois não gera gases.", "Libera HCN."),
    ("C", "Oxidantes devem ser armazenados separados de combustíveis e inflamáveis.", "Risco de incêndio e explosão."),
    ("E", "Para diluir ácido sulfúrico concentrado, deve-se despejar a água sobre o ácido.", "O ácido é que vai na água."),
    ("C", "A FDS, antiga FISPQ, é organizada em 16 seções.", "NBR 14725."),
    ("C", "As medidas de combate a incêndio constam de seção própria da FDS.", "Seção 5."),
    ("E", "A FDS não informa os equipamentos de proteção individual recomendados.", "Seção 8."),
    ("C", "O pictograma GHS de chama sobre um círculo identifica substâncias oxidantes.", "Comburentes."),
    ("E", "Na aproximação a um vazamento de produto perigoso, recomenda-se chegar com o vento soprando em direção ao rosto.", "Com o vento pelas costas."),
], 20)

SOURCES = ["ANTT. Resolução nº 5.998/2022 (Regulamento para o Transporte Rodoviário de Produtos Perigosos).",
           "ABNT NBR 14725 (Ficha com Dados de Segurança).", "ABIQUIM. Manual para Atendimento a Emergências com Produtos Perigosos.", SRC_A]
