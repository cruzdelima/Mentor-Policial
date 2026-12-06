# -- coding: utf-8 --
"""Física · Ondas, óptica e radiação — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:ondas-optica-e-radiacao"

MATERIAL = material(
    "fis-ondas-02", "FIS", TOPIC, "aprofundado",
    "Ondas, óptica e radiação", "Física · Ondas e óptica",
    "fisica_ondas_optica_aprofundado", "Fisica_Ondas_Optica_Radiacao_APROFUNDADO.pdf",
    "Física  ·  Ondas e óptica",
    ["Ondas, óptica", "e radiação"],
    ["Classificação das ondas, equação fundamental, som e efeito Doppler, reflexão e espelhos, refração e lei de Snell,",
     "reflexão total, lentes e visão, instrumentos ópticos e espectro eletromagnético, com 20 questões no estilo Cebraspe."],
    [("01", "Ondas", "mecânicas x eletromagnéticas; equação fundamental"),
     ("02", "Som", "velocidade, qualidades e efeito Doppler"),
     ("03", "Reflexão e espelhos", "plano e esféricos"),
     ("04", "Refração", "índice de refração, Snell e reflexão total"),
     ("05", "Lentes e instrumentos", "convergentes, divergentes e correção da visão"),
     ("06", "Radiação", "espectro eletromagnético; ionizante x não ionizante"),
     ("07", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Ondas, óptica e radiação — Física",
    "Base: física do ensino médio; luz no vácuo a 300.000 km/s; som no ar a cerca de 340 m/s.", 90)

THEORY = [
    exam("Como estudar este material",
         "Fixe a equação **v = λ·f** e a regra de ouro: na **refração**, a **frequência não muda** (mudam velocidade e comprimento de onda). Em óptica, saiba as "
         "características da imagem no **espelho plano** e no **convexo**, a **equação de Gauss** e qual lente corrige **miopia** (divergente) e **hipermetropia** "
         "(convergente). Em radiação, a ordem do **espectro** e o que é **ionizante**."),

    h2("1. Ondas"),
    bl("**Onda** transporta **energia** sem transportar **matéria**.",
       "**Mecânicas** precisam de um **meio material** (som, ondas na água, na corda); **não** se propagam no vácuo. **Eletromagnéticas** (luz, rádio, raios X) "
       "propagam-se **também no vácuo**, a **c = 3 × 10⁸ m/s**.",
       "**Transversais**: vibração **perpendicular** à propagação (luz, corda). **Longitudinais**: vibração **na mesma direção** (som no ar).",
       "**Equação fundamental**: **v = λ·f**; período T = 1/f. Ex.: som de 440 Hz no ar (340 m/s) → λ ≈ **0,77 m**. Rádio FM de 100 MHz → λ = 3 × 10⁸/10⁸ = "
       "**3 m**.",
       "A **frequência** depende só da **fonte**: ao mudar de meio (refração), f **permanece**; v e λ mudam na mesma proporção.",
       "Outros fenômenos: **difração** (contornar obstáculos), **interferência** (superposição construtiva ou destrutiva), **ressonância** (vibração forçada na "
       "frequência natural) e **polarização** (só ondas **transversais**)."),

    h2("2. Som"),
    bl("Velocidade aproximada: **340 m/s no ar**, ≈ 1.500 m/s na água, maior ainda nos sólidos (vsólido > vlíquido > vgás).",
       "**Audível**: de **20 Hz a 20.000 Hz**. Abaixo: **infrassom**; acima: **ultrassom** (ecografia, sonar).",
       "**Altura**: depende da **frequência** (agudo = alta f; grave = baixa f). **Intensidade**: “volume”, ligada à **amplitude**, medida em **decibéis**. "
       "**Timbre**: distingue fontes diferentes com a mesma nota (forma da onda).",
       "**Eco**: reflexão do som percebida separada do som original (intervalo mínimo ≈ 0,1 s → obstáculo a pelo menos 17 m).",
       "**Efeito Doppler**: quando a fonte e o observador se **aproximam**, a frequência percebida **aumenta** (mais aguda); ao se **afastarem**, **diminui**. "
       "Ex.: sirene da viatura que passa."),

    h2("3. Reflexão e espelhos"),
    bl("**Leis da reflexão**: o raio incidente, o refletido e a normal são **coplanares**, e o **ângulo de incidência é igual ao de reflexão**.",
       "**Espelho plano**: imagem **virtual**, **direita**, do **mesmo tamanho**, **simétrica** (troca direita e esquerda) e à **mesma distância** do espelho que "
       "o objeto.",
       "**Espelhos esféricos**: **côncavo** (convergente; pode formar imagem real ou virtual; usado em lanternas, faróis e espelhos de maquiagem) e **convexo** "
       "(divergente; imagem sempre **virtual, direita e menor**; amplia o campo visual: retrovisores, saídas de garagem).",
       "**Equação de Gauss**: 1/f = 1/p + 1/p'; **aumento** A = −p'/p; **f = R/2**. Ex.: côncavo com f = 10 cm e objeto a 30 cm → p' = **15 cm** (imagem real, "
       "invertida, A = −0,5)."),

    h2("4. Refração"),
    bl("**Refração** é a mudança de meio, com mudança de velocidade (e, se a incidência for oblíqua, de direção).",
       "**Índice de refração absoluto**: **n = c/v** (n ≥ 1; ar ≈ 1; água ≈ 1,33; vidro ≈ 1,5). Quanto maior n, **menor** a velocidade da luz no meio.",
       "**Lei de Snell**: n1·sen θ1 = n2·sen θ2. Ao passar para um meio **mais refringente** (n maior), o raio **aproxima-se da normal**.",
       "**Reflexão total**: ocorre quando a luz vai do meio **mais refringente** para o **menos refringente** com ângulo de incidência **maior que o ângulo "
       "limite**. Aplicações: **fibra óptica**, brilho do diamante, miragens.",
       "**Dispersão**: o índice depende da cor; o prisma separa a luz branca (arco-íris). A luz **violeta** desvia **mais**; a **vermelha**, menos."),

    h2("5. Lentes, visão e instrumentos"),
    bl("No ar, lentes de **bordas finas** são **convergentes**; de **bordas grossas**, **divergentes**.",
       "**Vergência**: V = 1/f (f em metros), unidade **dioptria** (“grau”). Convergente: V > 0; divergente: V < 0. Ex.: f = 0,5 m → **2 di**.",
       "**Miopia**: imagem forma-se **antes** da retina; vê mal **de longe**; corrige-se com lente **divergente**.",
       "**Hipermetropia**: imagem **depois** da retina; vê mal **de perto**; lente **convergente**. **Presbiopia** (“vista cansada”): convergente. "
       "**Astigmatismo**: lente **cilíndrica**.",
       "**Instrumentos**: **lupa** (convergente, imagem virtual e ampliada), **microscópio** e **luneta/telescópio** (associação de lentes), **câmera** e o próprio "
       "**olho** (imagem real e invertida na retina)."),

    h2("6. Radiação: o espectro eletromagnético"),
    tb(["Em ordem crescente de frequência (e energia)", "Usos e efeitos"], [0.45, 0.55], [
        ("**Ondas de rádio** e TV", "Comunicações; menor energia"),
        ("**Micro-ondas**", "Forno, radar, celular, wi-fi"),
        ("**Infravermelho**", "Calor radiante; **câmeras térmicas** (busca de vítimas em fumaça), controles remotos"),
        ("**Luz visível**", "Do vermelho (menor f) ao violeta (maior f)"),
        ("**Ultravioleta**", "Bronzeamento, queimaduras, esterilização"),
        ("**Raios X**", "Radiografias"),
        ("**Raios gama**", "Origem nuclear; radioterapia; **maior energia**"),
    ]),
    bl("Todas as ondas eletromagnéticas têm a **mesma velocidade no vácuo** (c). Maior frequência → **menor comprimento de onda** e **maior energia** do fóton "
       "(E = h·f).",
       "**Radiação ionizante** (UV de alta energia, raios X, gama) tem energia para arrancar elétrons de átomos e danificar o DNA; exige **proteção radiológica** "
       "(tempo, distância e blindagem). Rádio, micro-ondas, infravermelho e luz visível são **não ionizantes**."),

    h2("7. Como o Cebraspe cobra"),
    bl("Som **não** se propaga no vácuo; luz sim.",
       "v = λ·f; na refração, **f constante**.",
       "Doppler: aproximação → som **mais agudo**.",
       "Espelho plano: virtual, direita, mesmo tamanho.",
       "Convexo: virtual, direita, **menor** (retrovisor).",
       "Miopia: **divergente**; hipermetropia: **convergente**.",
       "Raios gama: **maior** frequência e energia."),
]

QUIZ = quiz([
    ("C", "Ondas transportam energia sem transportar matéria.", "Definição."),
    ("E", "O som propaga-se no vácuo com velocidade de 340 m/s.", "Onda mecânica não se propaga no vácuo."),
    ("C", "A luz é uma onda eletromagnética e transversal.", "Propaga-se no vácuo."),
    ("E", "No ar, o som é uma onda transversal.", "É longitudinal."),
    ("C", "Uma estação de rádio de 100 MHz emite ondas de comprimento igual a 3 m.", "λ = c/f."),
    ("C", "Quando uma onda passa de um meio para outro, sua frequência permanece constante.", "Depende só da fonte."),
    ("E", "A altura de um som está relacionada à sua amplitude.", "Altura: frequência; intensidade: amplitude."),
    ("C", "Pelo efeito Doppler, o som da sirene de uma viatura que se aproxima é percebido mais agudo.", "Frequência aparente maior."),
    ("E", "Sons com frequência acima de 20.000 Hz são chamados de infrassons.", "São ultrassons."),
    ("C", "No espelho plano, a imagem é virtual, direita e do mesmo tamanho do objeto.", "Características."),
    ("E", "Os espelhos retrovisores convexos formam imagens reais e ampliadas.", "Virtuais, direitas e menores."),
    ("C", "Em um espelho côncavo de distância focal 10 cm, um objeto a 30 cm forma imagem real a 15 cm do espelho.", "1/10 = 1/30 + 1/p'."),
    ("C", "Quanto maior o índice de refração de um meio, menor a velocidade da luz nesse meio.", "n = c/v."),
    ("E", "Ao passar do ar para a água com incidência oblíqua, a luz afasta-se da normal.", "Aproxima-se (meio mais refringente)."),
    ("C", "A reflexão total pode ocorrer quando a luz passa de um meio mais refringente para um menos refringente.", "Acima do ângulo limite."),
    ("E", "A miopia é corrigida com lentes convergentes.", "Com divergentes."),
    ("C", "Uma lente de distância focal 0,5 m tem vergência de 2 dioptrias.", "V = 1/f."),
    ("C", "Os raios gama têm frequência maior que a da luz visível.", "Extremo do espectro."),
    ("E", "No vácuo, os raios X são mais rápidos que as ondas de rádio.", "Todas as eletromagnéticas: c."),
    ("C", "Raios X e raios gama são radiações ionizantes.", "Podem arrancar elétrons."),
], 20)

SOURCES = ["Física do ensino médio (ondulatória e óptica geométrica).", SRC_A]
