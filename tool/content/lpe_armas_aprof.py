# -- coding: utf-8 --
"""Legislação Penal Especial · Estatuto do Desarmamento (Lei 10.826/2003) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LPE-02"

MATERIAL = material(
    "lpe-armas-02", "LPE", TOPIC, "aprofundado",
    "Estatuto do Desarmamento (Lei 10.826/2003)", "Legislação Penal Especial · Armas",
    "lpe_estatuto_desarmamento_aprofundado", "LPE_Estatuto_Desarmamento_APROFUNDADO.pdf",
    "Legislação Penal Especial  ·  Lei 10.826/2003",
    ["Estatuto do", "Desarmamento"],
    ["Registro e porte, crimes dos arts. 12 a 18, posse x porte, uso permitido, restrito e proibido, causas de aumento,",
     "hediondos e jurisprudência (arma desmuniciada, munição, laudo), com 20 questões no estilo Cebraspe."],
    [("01", "Registro e porte", "Sinarm, Sigma, requisitos e quem tem porte"),
     ("02", "Posse e omissão de cautela", "arts. 12 e 13"),
     ("03", "Porte e disparo", "arts. 14 e 15"),
     ("04", "Uso restrito e proibido", "art. 16 e equiparados"),
     ("05", "Comércio, tráfico e aumentos", "arts. 17 a 21-A e hediondos"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Lei 10.826/2003 (Estatuto do Desarmamento) — Legislação Penal Especial",
    "Base: Lei 10.826/2003 (com as Leis 13.964/2019 e 15.358/2026); Decreto 11.615/2023; STF, ADI 3112; jurisprudência do STF e do STJ.", 130)

THEORY = [
    exam("Como estudar este material",
         "A pergunta que resolve a maioria dos itens: **onde** estava a arma (dentro de casa ou do trabalho = **posse**; fora = **porte**) e **qual** a "
         "arma (uso **permitido**, **restrito** ou **proibido**). Some as penas e as decisões do STF que derrubaram as vedações de fiança e de liberdade "
         "provisória, e você terá a maior parte do conteúdo cobrado."),

    h2("1. Registro e porte"),
    bl("**Registro**: autoriza manter a arma **no interior da residência** ou no **local de trabalho** (sendo o titular ou responsável legal). Armas de uso "
       "permitido são registradas no **Sinarm** (Polícia Federal); as de uso restrito das Forças Armadas e as dos colecionadores, atiradores e caçadores "
       "(CACs), historicamente, no **Sigma** (Exército), com transição para a PF definida em regulamento.",
       "**Porte**: autoriza **levar a arma consigo** fora de casa. É, em regra, **proibido** em todo o território nacional (art. 6º), salvo para as "
       "categorias previstas em lei: integrantes das **Forças Armadas**, das **polícias** (federal, **rodoviária federal**, ferroviária federal, civis, "
       "militares, penais), guardas municipais (conforme a lei), agentes de inteligência, auditores fiscais, entre outros, e para quem obtém autorização "
       "excepcional da PF (atividade de risco ou ameaça).",
       "Requisitos para **adquirir** arma: idade mínima de **25 anos** (art. 28, com exceções para as categorias do art. 6º), **idoneidade** (certidões "
       "negativas, não responder a inquérito ou processo criminal), **ocupação lícita** e residência certa, **capacidade técnica** e **aptidão "
       "psicológica** atestadas.",
       "A regulamentação atual é o **Decreto 11.615/2023**, que define as armas de uso permitido, restrito e proibido e os limites de quantidade."),
    tb(["Classificação", "Ideia geral"], [0.24, 0.76], [
        ("**Uso permitido**", "Armas de menor potência, autorizadas a pessoas físicas e jurídicas (definidas em regulamento)"),
        ("**Uso restrito**", "Maior potência ou calibres reservados (Forças Armadas, instituições de segurança e pessoas autorizadas)"),
        ("**Uso proibido**", "Armas cujo uso é vedado (dissimuladas como objetos comuns) e as de **tratados** que o Brasil assinou; armas **químicas, "
         "biológicas** etc."),
    ]),

    h2("2. Posse irregular e omissão de cautela"),
    tb(["Artigo", "Crime e pena"], [0.12, 0.88], [
        ("**12**", "**Posse irregular** de arma, acessório ou munição de **uso permitido**, em desacordo com a lei ou o regulamento, **no interior da "
         "residência** ou dependência desta, ou no **local de trabalho**, sendo o titular ou responsável legal: **detenção de 1 a 3 anos** e multa"),
        ("**13**", "**Omissão de cautela**: deixar de observar as cautelas necessárias para impedir que **menor de 18 anos** ou pessoa portadora de "
         "**deficiência mental** se apodere de arma de fogo que esteja sob sua posse ou que seja de sua propriedade: **detenção de 1 a 2 anos** e multa. "
         "Crime **culposo**. Na mesma pena incorre o proprietário ou diretor de **empresa de segurança** e transporte de valores que deixar de registrar "
         "ocorrência e de comunicar à PF a perda, furto, roubo ou extravio de arma, acessório ou munição sob sua guarda, nas **24 horas** seguintes"),
    ]),
    p("**Registro vencido**: segundo o STJ, manter em casa arma de uso permitido com o registro **vencido** (já tendo sido registrada) é **infração "
      "administrativa**, e não o crime do art. 12. O mesmo raciocínio **não** vale para o **porte** fora de casa."),

    h2("3. Porte ilegal e disparo"),
    tb(["Artigo", "Crime e pena"], [0.12, 0.88], [
        ("**14**", "**Porte ilegal** de arma de fogo, acessório ou munição de **uso permitido** (portar, deter, adquirir, fornecer, receber, ter em depósito, "
         "transportar, ceder, emprestar, remeter, empregar, manter sob guarda ou ocultar), sem autorização: **reclusão de 2 a 4 anos** e multa"),
        ("**15**", "**Disparo** de arma de fogo ou acionar munição em **lugar habitado** ou em suas adjacências, em **via pública** ou em direção a ela, desde "
         "que essa conduta **não** tenha como finalidade a prática de **outro crime**: **reclusão de 2 a 4 anos** e multa (crime **subsidiário**)"),
    ]),
    bl("O parágrafo único dos arts. 14 e 15 dizia que esses crimes eram **inafiançáveis**: o STF declarou a regra **inconstitucional** (ADI 3112). "
       "Também caiu o art. 21, que vedava **liberdade provisória** nos arts. 16, 17 e 18.",
       "**Arma desmuniciada**: o porte **é crime**, pois o delito é de **perigo abstrato** (STF e STJ).",
       "**Arma inapta**: se o **laudo** atestar que a arma é **absolutamente ineficaz** para disparar, o fato é **atípico** (crime impossível). Sem laudo, "
       "a apreensão de arma em condições aparentes de uso já basta.",
       "**Munição isolada**: em regra, é crime; o STF e o STJ admitem a **insignificância** para **pequena quantidade** de munição **desacompanhada** de "
       "arma, conforme o caso.",
       "Várias armas no **mesmo contexto**: em regra, crime **único** se do mesmo tipo penal; armas de categorias diferentes (permitida e restrita) "
       "geram **concurso** formal, segundo o STJ.",
       "**Porte de arma com numeração raspada** de uso **permitido** cai no art. 16, § 1º, IV (pena do uso restrito)."),

    h2("4. Uso restrito e proibido (art. 16)"),
    p("**Caput**: posse ou porte ilegal de arma, acessório ou munição de **uso restrito**: **reclusão de 3 a 6 anos** e multa."),
    p("**§ 1º** (mesmas penas): suprimir ou alterar marca, numeração ou sinal de identificação de arma ou artefato; modificar as características da arma "
      "para torná-la equivalente a de uso restrito ou para induzir a erro; possuir, deter, fabricar ou empregar **artefato explosivo** ou incendiário sem "
      "autorização; **portar, possuir, adquirir, transportar ou fornecer** arma com numeração, marca ou sinal **raspado, suprimido ou adulterado**; "
      "vender, entregar ou fornecer, ainda que gratuitamente, arma, acessório, munição ou explosivo a **criança ou adolescente**; produzir, recarregar ou "
      "reciclar, sem autorização, munição ou explosivo."),
    p("**§ 2º** (Lei 13.964/2019): se as condutas envolverem arma de fogo de **uso proibido**, a pena é de **reclusão de 4 a 12 anos**. Esse crime é "
      "**hediondo** (Lei 8.072/1990, art. 1º, parágrafo único, II)."),

    h2("5. Comércio, tráfico internacional e aumentos"),
    tb(["Artigo", "Crime e pena"], [0.12, 0.88], [
        ("**17**", "**Comércio ilegal** de arma de fogo, acessório ou munição, no exercício de atividade comercial ou industrial (inclusive informal ou "
         "residencial): **reclusão de 6 a 12 anos** e multa. Também pune a venda a **agente policial disfarçado**, havendo indícios de conduta "
         "preexistente (§ 2º). **Hediondo**"),
        ("**18**", "**Tráfico internacional**: importar, exportar ou favorecer a entrada ou saída do território nacional, sem autorização, de arma, "
         "acessório ou munição: **reclusão de 8 a 16 anos** e multa. **Hediondo**"),
        ("**19**", "Nos arts. 17 e 18, a pena **aumenta da metade** se a arma, acessório ou munição for de **uso proibido ou restrito**"),
        ("**20**", "Nos arts. 14 a 18, a pena **aumenta da metade** se o crime for praticado por **integrante dos órgãos** e empresas do art. 6º (policiais, "
         "militares, seguranças) ou se o agente for **reincidente específico**"),
        ("**21-A**", "Incluído pela **Lei 15.358/2026**: nos crimes dos arts. **12, 14 e 16**, a pena aumenta de **2/3** se o crime for praticado em "
         "concurso com o **tráfico de drogas**, estiver diretamente ligado ao comércio ilícito de drogas ou se a arma servir para **assegurá-lo**"),
    ]),
    bl("A competência é, em regra, da **Justiça Estadual**; o **tráfico internacional** de armas é da **Justiça Federal**.",
       "O **porte por policial** de folga, com arma da corporação e dentro das regras, não é crime; o PRF tem porte pela própria lei (art. 6º, II).",
       "**Entrega espontânea** (arts. 31 e 32): o possuidor que entregar a arma à PF é **indenizado** e tem extinta a punibilidade da **posse** "
       "irregular, presumida a boa-fé."),

    h2("6. Como o Cebraspe cobra"),
    bl("Posse (casa ou trabalho) x porte (fora): 12 (detenção 1-3) x 14 (reclusão 2-4).",
       "Restrito 3-6; proibido 4-12 (hediondo); comércio 6-12; tráfico internacional 8-16.",
       "Inafiançabilidade e vedação de liberdade provisória: inconstitucionais (ADI 3112).",
       "Desmuniciada é crime; inapta por laudo é atípica.",
       "Omissão de cautela: culposo; empresa comunica em 24 horas."),
]

QUIZ = quiz([
    ("C", "Manter arma de fogo de uso permitido no interior da própria residência, sem registro, configura posse irregular, punida com detenção.", "Art. 12."),
    ("E", "Transportar arma de uso permitido no carro, em rodovia, sem autorização, configura posse irregular de arma de fogo.", "É porte (art. 14)."),
    ("C", "O porte ilegal de arma de fogo de uso permitido é punido com reclusão de 2 a 4 anos e multa.", "Art. 14."),
    ("E", "O porte ilegal de arma de fogo de uso permitido é crime inafiançável, por expressa e válida disposição legal.",
     "STF declarou inconstitucional (ADI 3112)."),
    ("C", "O disparo de arma de fogo em via pública é crime subsidiário, afastado quando a conduta tiver por finalidade a prática de outro crime.", "Art. 15."),
    ("E", "O porte de arma de fogo desmuniciada é fato atípico, por ausência de potencialidade lesiva.", "Perigo abstrato: é crime."),
    ("C", "Atestada por laudo a absoluta ineficácia da arma para disparar, o porte é atípico.", "Crime impossível."),
    ("E", "A omissão de cautela que permite a menor de 18 anos apoderar-se de arma de fogo é crime doloso, punido com reclusão.",
     "É culposo, punido com detenção de 1 a 2 anos."),
    ("C", "O dono de empresa de segurança que não comunica à Polícia Federal o furto de arma sob sua guarda nas 24 horas seguintes comete crime.",
     "Art. 13, parágrafo único."),
    ("E", "A posse ou o porte ilegal de arma de fogo de uso restrito é punido com reclusão de 2 a 4 anos.", "3 a 6 anos (art. 16)."),
    ("C", "Portar arma de uso permitido com numeração raspada sujeita o agente às penas do crime de arma de uso restrito.", "Art. 16, § 1º, IV."),
    ("E", "A posse ou o porte de arma de fogo de uso proibido é punido com as mesmas penas do uso restrito.", "4 a 12 anos (§ 2º)."),
    ("C", "A posse ou o porte ilegal de arma de fogo de uso proibido é crime hediondo.", "Lei 8.072/1990."),
    ("E", "O comércio ilegal de arma de fogo é punido com reclusão de 4 a 8 anos.", "6 a 12 anos (Lei 13.964/2019)."),
    ("C", "O tráfico internacional de arma de fogo é punido com reclusão de 8 a 16 anos e é crime hediondo.", "Art. 18."),
    ("E", "A pena do porte ilegal não sofre aumento quando o agente integra órgão de segurança pública.", "Aumenta da metade (art. 20)."),
    ("C", "Segundo o STJ, manter em casa arma de uso permitido com registro vencido configura infração administrativa, e não o crime de posse irregular.",
     "APn 686."),
    ("E", "O porte de arma de fogo é livre ao cidadão que possua o registro da arma.", "Registro autoriza a posse; porte é exceção."),
    ("C", "Os integrantes da Polícia Rodoviária Federal têm porte de arma de fogo previsto no próprio Estatuto do Desarmamento.", "Art. 6º, II."),
    ("E", "O STF manteve a vedação de liberdade provisória para os crimes de posse ou porte de arma de uso restrito.", "Art. 21: inconstitucional."),
], 20)

SOURCES = ["Lei 10.826/2003, arts. 5º, 6º, 12 a 21-A e 28 a 32 (com as Leis 13.964/2019 e 15.358/2026); Decreto 11.615/2023; Lei 8.072/1990, art. 1º, "
           "parágrafo único; STF, ADI 3112; STJ, APn 686 e jurisprudência sobre arma desmuniciada, inapta e munição.", SRC_A]
