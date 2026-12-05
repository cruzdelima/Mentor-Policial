# -- coding: utf-8 --
"""Legislação Penal Especial · Crimes hediondos (Lei 8.072/1990) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LPE-03"

MATERIAL = material(
    "lpe-hediondos-02", "LPE", TOPIC, "aprofundado",
    "Crimes hediondos (Lei 8.072/1990)", "Legislação Penal Especial · Hediondos",
    "lpe_hediondos_aprofundado", "LPE_Crimes_Hediondos_APROFUNDADO.pdf",
    "Legislação Penal Especial  ·  Lei 8.072/1990",
    ["Crimes", "hediondos"],
    ["Sistema legal, rol atualizado até 2026 (feminicídio, vicaricídio, domínio social estruturado), equiparados,",
     "vedações, regime, progressão após a Lei 15.358/2026 e súmulas, com 20 questões no estilo Cebraspe."],
    [("01", "Conceito e sistema", "critério legal e os equiparados (TTT)"),
     ("02", "Rol do art. 1º", "incisos I a XII, com as leis de 2024 a 2026"),
     ("03", "Parágrafo único", "genocídio, armas, orcrim, ECA, CPM e Lei Antifacção"),
     ("04", "Consequências", "anistia, graça, indulto, fiança, regime e temporária"),
     ("05", "Progressão e livramento", "art. 112 da LEP (70% a 85%) e súmulas"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Lei 8.072/1990 (Crimes hediondos) — Legislação Penal Especial",
    "Base: CF, art. 5º, XLIII; Lei 8.072/1990 (até as Leis 15.358/2026, 15.384/2026 e 15.487/2026); LEP, art. 112; súmulas do STF e do STJ.", 110)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra **se o crime está ou não no rol** (furto qualificado por explosivo sim; associação para o tráfico não; roubo simples não) e as "
         "**consequências** (vedações, progressão). O rol mudou muito entre 2024 e 2026: feminicídio, crimes contra crianças pela internet, vicaricídio e "
         "os crimes da Lei Antifacção. E a progressão do hediondo **subiu para 70%** em 2026."),

    h2("1. Conceito e sistema"),
    bl("O Brasil adota o **sistema legal**: é hediondo o crime que a **lei** diz que é (rol **taxativo**). O juiz não pode considerar hediondo um crime "
       "fora do rol, por mais grave que seja.",
       "Os crimes são hediondos **consumados ou tentados**.",
       "**Equiparados** (assemelhados) a hediondos pela CF (art. 5º, XLIII): **tortura, tráfico de drogas e terrorismo** (“TTT”). Não estão no rol do "
       "art. 1º, mas recebem o mesmo tratamento do art. 2º.",
       "**Não** são hediondos: **tráfico privilegiado** (SV 63), **associação para o tráfico**, **homicídio simples** (salvo grupo de extermínio), "
       "**roubo simples** e com outras majorantes não listadas, **lesão corporal grave** comum, **associação criminosa** do art. 288 do CP."),

    h2("2. Rol do art. 1º (Código Penal)"),
    tb(["Inciso", "Crime"], [0.12, 0.88], [
        ("**I**", "**Homicídio** praticado em atividade típica de **grupo de extermínio**, ainda que por um só agente, e **homicídio qualificado**"),
        ("**I-A**", "**Lesão corporal gravíssima** e **lesão seguida de morte** contra agentes de segurança pública e do sistema prisional, Forças Armadas e "
         "Força Nacional (e seus familiares, em razão dessa condição), contra membros do Judiciário, MP, Defensoria, Advocacia Pública e oficiais de "
         "justiça, ou praticadas **em instituição de ensino** (Leis 15.134/2025 e 15.159/2025)"),
        ("**I-B**", "**Feminicídio** (art. 121-A, crime autônomo desde a Lei 14.994/2024)"),
        ("**I-C**", "**Vicaricídio** (art. 121-B, Lei 15.384/2026): matar familiar, dependente ou pessoa da rede de apoio da mulher para atingi-la"),
        ("**II**", "**Roubo**: com **restrição da liberdade** da vítima; com emprego de **arma de fogo** ou de arma de **uso proibido ou restrito**; "
         "qualificado por **lesão grave ou morte** (inclui o **latrocínio**)"),
        ("**III**", "**Extorsão** qualificada pela restrição da liberdade, lesão grave ou morte (art. 158, § 3º)"),
        ("**IV**", "**Extorsão mediante sequestro**, simples e qualificada"),
        ("**V** e **VI**", "**Estupro** e **estupro de vulnerável**"),
        ("**VII**", "**Epidemia** com resultado morte"),
        ("**VII-B**", "Falsificação, corrupção ou adulteração de **produto terapêutico ou medicinal** (art. 273)"),
        ("**VIII**", "**Favorecimento da prostituição** ou exploração sexual de criança, adolescente ou vulnerável (art. 218-B)"),
        ("**IX**", "**Furto qualificado** pelo emprego de **explosivo** ou artefato análogo que cause perigo comum (art. 155, § 4º-A)"),
        ("**X**", "**Induzimento, instigação ou auxílio a suicídio ou automutilação** pela **internet** ou transmissão em tempo real (Lei 14.811/2024)"),
        ("**XI**", "**Sequestro e cárcere privado** contra **menor de 18 anos** (Lei 14.811/2024)"),
        ("**XII**", "**Tráfico de pessoas** contra criança ou adolescente (Lei 14.811/2024)"),
    ]),

    h2("3. Parágrafo único: também são hediondos"),
    bl("**Genocídio** (Lei 2.889/1956).",
       "**Posse ou porte ilegal de arma de fogo de uso proibido** (Estatuto do Desarmamento, art. 16, § 2º).",
       "**Comércio ilegal** de armas (art. 17) e **tráfico internacional** de armas (art. 18).",
       "**Organização criminosa** voltada à prática de crime hediondo ou equiparado.",
       "Crimes do **Código Penal Militar** que tenham identidade com os do art. 1º (Lei 14.688/2023).",
       "Crimes do **ECA** ligados à **pornografia e exploração sexual infantil** (arts. 240, 241, 241-A, 241-B, 241-D e 244-A, conforme a redação "
       "atual, Leis 14.811/2024 e 15.487/2026).",
       "Crimes de **domínio social estruturado** e de **favorecimento** ao domínio social estruturado (**Lei 15.358/2026**, Lei Antifacção): reclusão de "
       "**20 a 40 anos** para o integrante de facção, grupo paramilitar ou milícia que pratica as condutas de controle territorial e social da lei."),

    h2("4. Consequências (art. 2º)"),
    tb(["Regra", "Situação atual"], [0.3, 0.7], [
        ("**Anistia, graça e indulto**", "**Vedados** (CF e art. 2º, I). O STF admite indulto para o **tráfico privilegiado**, que não é hediondo"),
        ("**Fiança**", "**Vedada** (inafiançáveis). Mas cabe **liberdade provisória sem fiança** se ausentes os requisitos da preventiva"),
        ("**Regime inicial fechado obrigatório**", "Previsto no § 1º, mas declarado **inconstitucional** pelo STF (HC 111.840): o juiz fixa o regime pelas "
         "regras do CP"),
        ("**Apelar em liberdade**", "O juiz decide **fundamentadamente** (§ 3º)"),
        ("**Prisão temporária**", "**30 dias**, prorrogáveis por **igual período** (§ 4º)"),
        ("**Livramento condicional**", "Após mais de **2/3** da pena, se **não** for **reincidente específico** em hediondo ou equiparado (CP, art. 83, V); "
         "vedado nos casos com resultado morte (LEP, art. 112, VI e VIII)"),
    ]),

    h2("5. Progressão de regime (LEP, art. 112)"),
    p("A **Lei 15.358/2026** elevou os percentuais para **crimes hediondos ou equiparados** cometidos a partir de sua vigência (25/3/2026). Por ser norma "
      "**mais gravosa**, não retroage: aos fatos anteriores aplicam-se os percentuais antigos (40%, 50%, 60% e 70%)."),
    tb(["Inciso", "Situação", "Percentual"], [0.14, 0.66, 0.2], [
        ("**V**", "Primário, crime hediondo ou equiparado", "**70%**"),
        ("**VI**", "Primário, hediondo com **resultado morte**; **comando** de organização criminosa ultraviolenta; **milícia** privada; **feminicídio** "
         "(vedado o livramento condicional)", "**75%**"),
        ("**VII**", "**Reincidente** em crime hediondo ou equiparado", "**80%**"),
        ("**VIII**", "Reincidente em hediondo ou equiparado **com resultado morte** (vedado o livramento)", "**85%**"),
    ]),
    bl("**Súmula Vinculante 26**: o juiz da execução pode determinar **exame criminológico**, de modo fundamentado, para avaliar a progressão.",
       "**Súmula 471 do STJ**: os condenados por hediondos **antes** da Lei 11.464/2007 progridem pelo **1/6** do art. 112 em sua redação anterior.",
       "**Súmula 512 do STJ** foi **cancelada**: o tráfico privilegiado não é hediondo (hoje, SV 63).",
       "**Latrocínio** é hediondo, mesmo **tentado**, e é julgado pelo **juiz singular** (Súmula 603 do STF)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Rol taxativo; consumados ou tentados; TTT equiparados.",
       "Feminicídio, vicaricídio, furto com explosivo, crimes contra crianças pela internet: hediondos.",
       "Tráfico privilegiado, associação para o tráfico, roubo simples: não hediondos.",
       "Sem anistia, graça, indulto e fiança; regime fechado obrigatório: inconstitucional.",
       "Temporária 30 + 30; progressão 70% a 85% para fatos desde 2026."),
]

QUIZ = quiz([
    ("C", "O Brasil adota o sistema legal para a definição dos crimes hediondos, cujo rol é taxativo.", "Critério legal."),
    ("E", "Somente os crimes hediondos consumados recebem o tratamento da Lei 8.072/1990.", "Consumados ou tentados."),
    ("C", "O feminicídio, previsto como crime autônomo no art. 121-A do CP, é crime hediondo.", "Inciso I-B."),
    ("E", "O roubo simples, praticado com grave ameaça, é crime hediondo.", "Só as formas listadas no inciso II."),
    ("C", "O roubo com emprego de arma de fogo é crime hediondo.", "Art. 1º, II, b."),
    ("E", "O furto qualificado pelo rompimento de obstáculo é crime hediondo.", "Só o furto com explosivo (inciso IX)."),
    ("C", "O vicaricídio, incluído no CP pela Lei 15.384/2026, integra o rol dos crimes hediondos.", "Inciso I-C."),
    ("E", "A associação para o tráfico de drogas é crime equiparado a hediondo.", "Não é."),
    ("C", "A posse ou o porte ilegal de arma de fogo de uso proibido é crime hediondo.", "Parágrafo único, II."),
    ("E", "O tráfico privilegiado é crime equiparado a hediondo, segundo o STF.", "SV 63: não é."),
    ("C", "Os crimes de domínio social estruturado, criados pela Lei 15.358/2026, são hediondos.", "Parágrafo único, VIII."),
    ("E", "A tortura, o tráfico de drogas e o terrorismo constam do rol do art. 1º da Lei 8.072/1990.", "São equiparados pela CF e pelo art. 2º."),
    ("C", "Os crimes hediondos são insuscetíveis de anistia, graça, indulto e fiança.", "Art. 2º."),
    ("E", "Por serem inafiançáveis, os crimes hediondos não admitem liberdade provisória.", "Cabe sem fiança."),
    ("C", "O STF declarou inconstitucional a obrigatoriedade do regime inicial fechado para os crimes hediondos.", "HC 111.840."),
    ("E", "Nos crimes hediondos, a prisão temporária tem prazo de 10 dias, prorrogável por igual período.", "30 + 30."),
    ("C", "Após a Lei 15.358/2026, o condenado primário por crime hediondo, sem resultado morte, progride após cumprir 70% da pena.", "Art. 112, V."),
    ("E", "Os novos percentuais de progressão da Lei 15.358/2026 aplicam-se aos crimes praticados antes de sua vigência.", "Lei mais gravosa não retroage."),
    ("C", "O reincidente em crime hediondo com resultado morte progride após 85% da pena, vedado o livramento condicional.", "Art. 112, VIII."),
    ("E", "O homicídio simples é sempre crime hediondo.", "Só em atividade típica de grupo de extermínio."),
], 20)

SOURCES = ["CF, art. 5º, XLIII; Lei 8.072/1990, arts. 1º e 2º (com as Leis 13.964/2019, 14.688/2023, 14.811/2024, 14.994/2024, 15.134/2025, 15.159/2025, "
           "15.358/2026, 15.384/2026 e 15.487/2026); LEP, art. 112; STF: HC 111.840, Súmulas Vinculantes 26 e 63, Súmula 603; STJ, Súmula 471.", SRC_A]
