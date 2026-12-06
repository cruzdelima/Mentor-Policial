# -- coding: utf-8 --
"""Química · Aspectos químicos do fogo e da combustão — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:aspectos-quimicos-do-fogo-e-da-combustao"

MATERIAL = material(
    "qui-fogo-02", "QUI", TOPIC, "aprofundado",
    "Aspectos químicos do fogo e da combustão", "Química · Química do fogo",
    "quimica_fogo_aprofundado", "Quimica_Fogo_Combustao_APROFUNDADO.pdf",
    "Química  ·  Química do fogo",
    ["Química do fogo", "e da combustão"],
    ["Combustão como oxirredução, tetraedro do fogo, pontos de fulgor, combustão e ignição, limites de inflamabilidade,",
     "combustão completa e incompleta, gases tóxicos, classes de incêndio, agentes extintores e fenômenos do incêndio, com 20 questões."],
    [("01", "A reação de combustão", "oxirredução exotérmica e tetraedro do fogo"),
     ("02", "Combustíveis", "pontos de fulgor, combustão e ignição; limites de inflamabilidade"),
     ("03", "Produtos da combustão", "completa, incompleta, CO, HCN e HCl"),
     ("04", "Extinção", "resfriamento, abafamento, isolamento e quebra da reação em cadeia"),
     ("05", "Classes e agentes", "A, B, C, D e K; água, espuma, CO2 e pós"),
     ("06", "Fenômenos", "flashover, backdraft, BLEVE e explosão de poeira"),
     ("07", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Aspectos químicos do fogo e da combustão — Química",
    "Base: química do ensino médio e manuais de combate a incêndio dos corpos de bombeiros; ABNT NBR 12693.", 90)

THEORY = [
    exam("Como estudar este material",
         "Este é o assunto de Química mais ligado à profissão. Fixe as definições de **ponto de fulgor**, **ponto de combustão** e **ponto de ignição**, os quatro "
         "elementos do **tetraedro do fogo** e o **método de extinção** que cada agente usa. Entenda também **por que** o CO mata (liga-se à hemoglobina) e **por "
         "que** água não vai em metal combustível nem em óleo de cozinha em chamas."),

    h2("1. A reação de combustão"),
    bl("**Combustão** é uma reação química de **oxirredução**, **exotérmica**, entre um **combustível** (agente redutor) e um **comburente** (oxidante, em geral "
       "o **oxigênio** do ar), que libera **calor** e, normalmente, **luz** (chama).",
       "**Triângulo do fogo**: **combustível + comburente + calor** (energia de ativação). **Tetraedro do fogo**: acrescenta a **reação em cadeia**, em que "
       "**radicais livres** formados na queima mantêm e propagam a reação.",
       "O ar tem cerca de **21% de O2**. Quando a concentração cai para algo em torno de **16%**, a queima com chamas fica comprometida; em atmosferas "
       "**enriquecidas** de oxigênio, a combustão é muito mais violenta.",
       "Na maioria dos casos, **queimam gases e vapores**: líquidos inflamáveis queimam os **vapores** que liberam; sólidos sofrem **pirólise** (decomposição pelo "
       "calor) e liberam gases que queimam. Já as **brasas** são combustão **sem chama**, na superfície do sólido."),

    h2("2. Combustíveis: temperaturas e limites"),
    tb(["Ponto", "Definição"], [0.25, 0.75], [
        ("**Fulgor**", "Menor temperatura em que o combustível libera vapores que se **inflamam** em contato com uma **fonte externa**, mas a chama **não se "
         "mantém** ao retirá-la (vapores insuficientes)"),
        ("**Combustão**", "Temperatura (pouco acima do fulgor) em que os vapores se inflamam com fonte externa e a chama **se mantém**"),
        ("**Ignição** (autoignição)", "Temperatura em que os vapores se inflamam **sem fonte externa** de calor, apenas pelo contato com o ar aquecido"),
    ]),
    bl("Quanto **menor** o ponto de fulgor, **mais perigoso** o líquido: a **gasolina** tem fulgor **abaixo de zero**, ou seja, libera vapores inflamáveis em "
       "qualquer temperatura ambiente; o **óleo diesel** tem fulgor bem acima da temperatura ambiente.",
       "**Limites de inflamabilidade** (ou de explosividade): a mistura vapor + ar só queima entre o **limite inferior (LII)** e o **superior (LSI)**. Abaixo do "
       "LII, a mistura é **pobre**; acima do LSI, **rica** demais. Ex.: o **metano** queima entre cerca de **5% e 15%** no ar.",
       "**Densidade dos vapores**: GLP e vapores de gasolina são **mais densos que o ar** (acumulam-se em locais baixos); metano e hidrogênio são **mais leves**.",
       "**Superfície de contato**: materiais fragmentados (pó, serragem) queimam mais rápido; poeiras combustíveis em suspensão podem **explodir**."),

    h2("3. Produtos da combustão"),
    bl("**Completa** (oxigênio suficiente): hidrocarboneto + O2 → **CO2 + H2O**; chama **azulada**, pouca fuligem. Ex.: CH4 + 2 O2 → CO2 + 2 H2O.",
       "**Incompleta** (pouco oxigênio): forma **monóxido de carbono (CO)** e/ou **fuligem (carbono)**; chama **amarelada** e **fumaça escura**.",
       "O **CO** é incolor, inodoro e se liga à **hemoglobina** com afinidade **mais de 200 vezes** maior que a do O2, formando **carboxiemoglobina** e impedindo o "
       "transporte de oxigênio. É a principal causa de mortes em incêndios.",
       "A queima de plásticos e tecidos libera outros gases tóxicos: **HCN** (cianeto de hidrogênio, de lã, espumas de poliuretano e náilon), **HCl** (do **PVC**, "
       "corrosivo), óxidos de nitrogênio e de enxofre. A **fumaça** é ao mesmo tempo **tóxica**, **quente** e **inflamável**."),

    h2("4. Métodos de extinção"),
    tb(["Método", "Elemento retirado", "Exemplos"], [0.22, 0.3, 0.48], [
        ("**Resfriamento**", "**Calor**", "Água (o mais usado)"),
        ("**Abafamento**", "**Comburente** (O2)", "Espuma, CO2, tampa sobre a panela, cobertor"),
        ("**Isolamento** (retirada do material)", "**Combustível**", "Fechar a válvula do gás, aceiro em incêndio florestal"),
        ("**Extinção química**", "**Reação em cadeia**", "Pós químicos e agentes halogenados capturam os radicais livres"),
    ]),

    h2("5. Classes de incêndio e agentes extintores"),
    tb(["Classe", "Materiais", "Agentes adequados"], [0.1, 0.42, 0.48], [
        ("**A**", "Sólidos comuns que queimam em **superfície e profundidade** e deixam **resíduos** (madeira, papel, tecido)", "**Água** (resfriamento), espuma, pó ABC"),
        ("**B**", "**Líquidos e gases inflamáveis** (queimam só na superfície; sem resíduos)", "**Espuma**, **pó BC/ABC**, **CO2** (abafamento); jato d’água espalha o líquido"),
        ("**C**", "**Equipamentos elétricos energizados**", "**CO2** e **pó** (não condutores); **nunca água** enquanto houver energia"),
        ("**D**", "**Metais combustíveis** (magnésio, sódio, potássio, titânio)", "**Pó especial** (classe D); **água é proibida**"),
        ("**K**", "**Óleos e gorduras** de cozinha", "Agente de **classe K** (saponificante); **nunca água**"),
    ]),
    bl("**Água**: alto **calor específico** e altíssimo **calor latente de vaporização** (≈ 540 cal/g): absorve muito calor; ao virar vapor, **expande-se cerca "
       "de 1.700 vezes**, ajudando a deslocar o oxigênio.",
       "**CO2**: gás inerte, **mais denso que o ar**; age por **abafamento** e, ao sair do cilindro, também **resfria** (expansão). Em ambiente fechado, pode "
       "causar **asfixia**.",
       "**Pó químico BC**: à base de **bicarbonato de sódio** (2 NaHCO3 → Na2CO3 + H2O + CO2: a decomposição absorve calor e os produtos interrompem a reação "
       "em cadeia). **Pó ABC**: à base de **fosfato de monoamônio**, que forma camada que isola o sólido.",
       "**Espuma** (incluindo AFFF): forma película sobre o líquido inflamável, **abafando** e impedindo a saída de vapores; também resfria.",
       "**Metais alcalinos + água**: 2 Na + 2 H2O → 2 NaOH + **H2** (gás inflamável) com muito calor: por isso **não** se usa água na classe D.",
       "**Óleo quente + água**: a água afunda, vaporiza instantaneamente e projeta o óleo em chamas (bola de fogo)."),
    trap("Pegadinha: classe C",
         "A classe C existe enquanto o equipamento está **energizado**. **Desligada a energia**, o incêndio passa a ser tratado conforme o material que queima "
         "(em geral, classe A)."),

    h2("6. Fenômenos do incêndio"),
    bl("**Combustão espontânea**: oxidação lenta que acumula calor até a ignição, sem fonte externa: panos com **óleo de linhaça**, pilhas de **carvão**, **feno** "
       "úmido.",
       "**Flashover** (inflamação generalizada): no ambiente confinado, o calor irradiado pela camada de fumaça leva **todos** os materiais ao ponto de ignição "
       "quase ao mesmo tempo.",
       "**Backdraft** (explosão ambiental): ambiente fechado, **pobre em oxigênio** e cheio de gases quentes e combustíveis; ao se abrir uma passagem, a entrada "
       "de **ar** provoca uma combustão explosiva.",
       "**BLEVE**: ruptura de um recipiente com **gás liquefeito** pressurizado (como GLP) aquecido pelo fogo, com vaporização súbita e, se inflamável, bola de "
       "fogo.",
       "**Explosão de poeira**: poeira combustível em suspensão (farinha, açúcar, carvão, serragem) com fonte de ignição, em silos e indústrias."),

    h2("7. Como o Cebraspe cobra"),
    bl("Combustão: oxirredução **exotérmica**; O2 é o **oxidante**.",
       "Tetraedro: combustível, comburente, calor e **reação em cadeia**.",
       "Fulgor: chama **não** se mantém; combustão: **se mantém**; ignição: **sem fonte externa**.",
       "Incompleta: **CO** e fuligem; CO forma **carboxiemoglobina**.",
       "Resfriamento tira **calor**; abafamento, **O2**; isolamento, **combustível**; pó químico, **reação em cadeia**.",
       "Classe C: **sem água**; classe D: **pó especial**; classe K: agente **saponificante**."),
]

QUIZ = quiz([
    ("C", "A combustão é uma reação de oxirredução exotérmica em que o comburente atua como agente oxidante.", "O2 recebe elétrons."),
    ("C", "O tetraedro do fogo acrescenta ao triângulo do fogo a reação em cadeia.", "Radicais livres."),
    ("E", "Na combustão de líquidos inflamáveis, quem queima é o próprio líquido, e não os seus vapores.", "Queimam os vapores."),
    ("C", "No ponto de fulgor, os vapores inflamam-se em contato com uma fonte externa, mas a chama não se mantém.", "Vapores insuficientes."),
    ("E", "O ponto de ignição é a temperatura em que o combustível só queima com uma chama piloto.", "Na ignição, não há fonte externa."),
    ("C", "Quanto menor o ponto de fulgor de um líquido, maior o risco de incêndio que ele oferece.", "Libera vapores com facilidade."),
    ("C", "Uma mistura de metano e ar abaixo do limite inferior de inflamabilidade não queima por ser pobre em combustível.", "Mistura pobre."),
    ("E", "Os vapores de gasolina são mais leves que o ar e tendem a subir.", "São mais densos e se acumulam embaixo."),
    ("C", "A combustão incompleta de hidrocarbonetos produz monóxido de carbono e fuligem.", "Pouco O2."),
    ("C", "O monóxido de carbono é tóxico porque se combina com a hemoglobina, impedindo o transporte de oxigênio.", "Carboxiemoglobina."),
    ("E", "A queima do PVC libera principalmente vapor de água e oxigênio.", "Libera HCl, entre outros."),
    ("C", "O resfriamento atua retirando o calor do fogo, e a água é o agente mais utilizado para isso.", "Calor latente alto."),
    ("C", "O abafamento consiste em impedir o contato do combustível com o comburente.", "Retira o O2."),
    ("E", "Os pós químicos atuam exclusivamente por resfriamento.", "Atuam também quebrando a reação em cadeia."),
    ("C", "Incêndios de classe B envolvem líquidos e gases inflamáveis.", "Queimam na superfície."),
    ("E", "A água é o agente adequado para incêndios em equipamentos elétricos energizados.", "Classe C: CO2 ou pó."),
    ("C", "Em incêndios de classe D, envolvendo metais como sódio e magnésio, não se deve usar água.", "Pode gerar H2 e reação violenta."),
    ("E", "O CO2 usado em extintores é menos denso que o ar e atua apenas por resfriamento.", "É mais denso e age por abafamento."),
    ("C", "Ao se vaporizar, a água aumenta muito de volume, o que contribui para deslocar o oxigênio.", "Cerca de 1.700 vezes."),
    ("C", "O backdraft ocorre quando ar entra subitamente em ambiente com deficiência de oxigênio e gases combustíveis aquecidos.", "Explosão ambiental."),
], 20)

SOURCES = ["Manuais de combate a incêndio dos corpos de bombeiros militares (fenômenos do fogo e agentes extintores).",
           "ABNT NBR 12693 (sistemas de proteção por extintores de incêndio).", "FELTRE, R. Química. Moderna.", SRC_A]
