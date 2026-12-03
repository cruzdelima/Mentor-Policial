# -- coding: utf-8 --
"""Direito Penal Militar · Crimes contra a pessoa e o patrimônio no CPM — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPM-10"

MATERIAL = material(
    "dpm-pessoa-patrimonio-02", "DPM", TOPIC, "aprofundado",
    "Crimes contra a pessoa e o patrimônio no CPM", "Direito Penal Militar · Parte Especial",
    "penal_militar_pessoa_patrimonio_aprofundado", "Penal_Militar_Pessoa_Patrimonio_APROFUNDADO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 205 a 267 e 290",
    ["Crimes contra a pessoa", "e o patrimônio no CPM"],
    ["Homicídio, lesão, honra, liberdade, crimes sexuais, furto, roubo, estelionato e",
     "entorpecentes, com 20 questões no estilo Cebraspe."],
    [("01", "Vida", "homicídio, qualificadoras da Lei 14.688/2023 e perdão judicial"),
     ("02", "Lesão e maus-tratos", "lesão levíssima, lesão seguida de morte e maus-tratos"),
     ("03", "Honra e liberdade", "calúnia, difamação, injúria, ameaça e sequestro"),
     ("04", "Patrimônio", "furto atenuado, furto de uso, roubo, extorsão e estelionato"),
     ("05", "Entorpecentes", "art. 290, uso próprio e insignificância"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Crimes contra a pessoa e o patrimônio no CPM — Direito Penal Militar",
    "Base: CPM, arts. 205 a 267 e 290, com a redação da Lei 14.688/2023.", 110)

THEORY = [
    exam("Como estudar este material",
         "Estes crimes têm correspondentes no CP comum, então a banca cobra as **diferenças do CPM**: a **lesão levíssima** e o **furto atenuado** "
         "podem virar **infração disciplinar**; existe **furto de uso**; o **art. 290** pune até o porte **para uso próprio**, sem as medidas da Lei "
         "de Drogas; e a **Lei 14.688/2023** criou novas qualificadoras e o **perdão judicial** nos crimes culposos."),

    h2("1. Crimes contra a vida"),
    tb(["Crime", "Regra", "Pena"], [0.22, 0.52, 0.26], [
        ("**Homicídio simples** (art. 205)", "Matar alguém", "Reclusão de **6 a 20 anos**"),
        ("**Privilegiado** (§ 1º)", "Relevante valor **social ou moral**, ou **violenta emoção** logo após injusta provocação da vítima", "Redução de **1/6 a "
         "1/3**"),
        ("**Qualificado** (§ 2º)", "Motivo **fútil**; paga, promessa ou motivo **torpe**; veneno, asfixia, **tortura**, fogo, explosivo; **traição, emboscada** ou "
         "surpresa; para assegurar outro crime; **prevalecendo-se da situação de serviço**; e (Lei 14.688/2023) contra **autoridade ou agente** dos arts. 142 e "
         "144 da CF, do sistema prisional ou da Força Nacional, no exercício da função ou em razão dela, ou contra seu cônjuge, companheiro ou parente até o "
         "**3º grau**, em razão dessa condição", "Reclusão de **12 a 30 anos**"),
        ("**Culposo** (art. 206)", "Pena agravada se há inobservância de **regra técnica**; **1/6 até metade** se morrem várias pessoas ou há lesões em "
         "outras; **perdão judicial** se as consequências atingirem o agente de forma grave (Lei 14.688/2023)",
         "Detenção de **1 a 4 anos**"),
        ("**Induzimento ao suicídio** (art. 207)", "Induzir, instigar ou auxiliar o suicídio, que se consuma", "Reclusão de **2 a 6 anos**"),
        ("**Genocídio** (art. 208)", "Matar membros de grupo nacional, étnico, religioso ou pertencente a determinada raça, com o fim de destruí-lo",
         "Reclusão de **15 a 30 anos**"),
    ]),
    nt("O CPM **não** tem tipo específico de **feminicídio**. O homicídio doloso de **civil** praticado por militar estadual é julgado pelo **Tribunal do "
       "Júri**, embora continue sendo crime militar."),

    h2("2. Lesão corporal e maus-tratos"),
    bl("**Lesão leve** (art. 209): detenção de **3 meses a 1 ano**. **Grave**: reclusão **até 5 anos**. **Gravíssima**: reclusão de **2 a 8 anos**. "
       "**Seguida de morte** (§ 3º-A, Lei 14.688/2023): reclusão de **4 a 12 anos**.",
       "**Lesão levíssima** (art. 209, § 6º): no caso de lesões **levíssimas**, o juiz pode **considerar a infração como disciplinar**. Não existe regra "
       "igual no CP comum.",
       "Se o agente age por motivo de relevante valor ou sob violenta emoção, a pena pode ser **reduzida de 1/6 a 1/3**; nas **lesões recíprocas** leves, "
       "de **1/3 a 2/3**.",
       "**Lesão culposa** (art. 210): detenção de **2 meses a 1 ano**.",
       "**Maus-tratos** (art. 213): expor a perigo a vida ou a saúde de pessoa sob sua **autoridade, guarda ou vigilância**, para fim de educação, "
       "instrução, tratamento ou custódia, privando-a de alimentação ou cuidados, sujeitando-a a trabalho excessivo ou abusando de meios de "
       "correção ou disciplina: detenção de **2 meses a 1 ano**; aumento de **1/3** se a vítima é **menor de 14**, **maior de 60** ou pessoa com "
       "**deficiência**."),

    h2("3. Honra e liberdade"),
    tb(["Crime", "Pena"], [0.5, 0.5], [
        ("**Calúnia** (art. 214): imputar falsamente fato definido como crime", "Detenção de **6 meses a 2 anos**"),
        ("**Difamação** (art. 215): imputar fato ofensivo à reputação", "Detenção de **3 meses a 1 ano**; a **exceção da verdade** só se admite se o ofendido "
         "é **funcionário público** ou militar e a ofensa é relativa ao exercício das funções"),
        ("**Injúria** (art. 216): ofender a dignidade ou o decoro", "Detenção **até 6 meses**; com elementos de **raça, cor, etnia, religião, origem, "
         "orientação sexual** ou condição de **pessoa idosa ou com deficiência**, reclusão de **1 a 3 anos**"),
        ("**Constrangimento ilegal** (art. 222)", "Detenção de **3 meses a 1 ano**; o dobro se há mais de 3 pessoas, arma ou abuso de autoridade para obter "
         "confissão ou depoimento"),
        ("**Ameaça** (art. 223)", "Detenção **até 6 meses**; **+ 1/3** se motivada por fato ligado ao **serviço militar**"),
        ("**Sequestro ou cárcere privado** (art. 225)", "Reclusão **até 3 anos**; qualificado (vítima parente, idosa, menor ou com deficiência, mais de 15 "
         "dias, fins libidinosos) **2 a 5 anos**; grave sofrimento **2 a 8**; morte **12 a 30**"),
    ]),
    bl("As penas dos crimes contra a honra aumentam **1/3** se o crime é contra **superior**, contra militar ou funcionário público **em razão das "
       "funções**, na presença de **duas ou mais pessoas** ou de **inferior** do ofendido (art. 218).",
       "**Crimes sexuais**: **estupro** (art. 232) com reclusão de **6 a 10 anos**; **8 a 12** se há lesão grave ou a vítima tem entre **14 e 18 anos**; "
       "**12 a 30** com morte; **8 a 15** se a vítima é **menor de 14** ou não pode resistir. **Ato libidinoso** em lugar sujeito à administração "
       "militar ou no exercício de função militar (art. 235): **detenção de 6 meses a 1 ano**."),

    h2("4. Crimes contra o patrimônio"),
    key("Furto (art. 240) e furto atenuado",
        "Subtrair, para si ou para outrem, coisa alheia móvel: **reclusão até 6 anos**. **Furto atenuado** (§§ 1º e 2º): se o agente é **primário** e "
        "a coisa é de **pequeno valor** (até **1/10 do salário mínimo**), o juiz pode **substituir a reclusão por detenção**, **diminuí-la de 1/3 a 2/3** "
        "ou **considerar a infração como disciplinar**; o mesmo vale se o agente **restitui** a coisa ou **repara o dano** antes de instaurada a ação "
        "penal. **Furto noturno**: reclusão de **2 a 8 anos**. Coisa da **Fazenda Pública**: **2 a 6 anos**. **Qualificado** (rompimento de obstáculo, "
        "abuso de confiança, fraude, escalada, destreza, chave falsa, concurso de pessoas): reclusão de **3 a 10 anos**, a mesma pena de quem subtrai "
        "**arma, munição, explosivo** ou material de uso restrito militar."),
    tb(["Crime", "Regra", "Pena"], [0.22, 0.52, 0.26], [
        ("**Furto de uso** (art. 241)", "Subtrair coisa alheia **para uso momentâneo** e, a seguir, **restituí-la** ou repô-la no lugar onde se achava",
         "Detenção **até 6 meses**; **+ metade** se veículo motorizado, embarcação, aeronave ou arma; **+ 1/3** se animal de sela ou de tiro"),
        ("**Roubo** (art. 242)", "Subtrair com **violência ou grave ameaça**; **+ 1/3 até metade** com arma, concurso, vítima em **serviço militar**, "
         "subtração de **armamento militar** etc.", "Reclusão de **4 a 15 anos**"),
        ("**Latrocínio** (§ 3º)", "Se, para praticar o roubo ou assegurar a impunidade, o agente **ocasiona dolosamente a morte**", "Reclusão de **15 a 30 anos**"),
        ("**Extorsão mediante sequestro** (art. 244)", "Sequestrar para obter vantagem como **preço do resgate**", "Reclusão de **6 a 15 anos**"),
        ("**Apropriação indébita** (art. 248)", "Apropriar-se de coisa alheia móvel de que tem a posse ou detenção", "Reclusão **até 6 anos**"),
        ("**Estelionato** (art. 251)", "Obter vantagem ilícita induzindo ou mantendo alguém em **erro**; pena **agravada** se contra a **administração militar**",
         "Reclusão de **2 a 7 anos**"),
        ("**Receptação** (art. 254)", "Adquirir, receber ou ocultar coisa que sabe ser **produto de crime**; com armamento militar, **3 a 10 anos**",
         "Reclusão **até 5 anos**"),
        ("**Dano** (art. 259)", "Destruir, inutilizar, deteriorar ou fazer desaparecer coisa alheia; bem **público**: detenção de **6 meses a 3 anos**",
         "Detenção **até 6 meses**"),
    ]),
    trap("Pegadinha: furto de uso",
         "No **CP comum**, o furto de uso é **atípico**. No **CPM**, é **crime** (art. 241), punido com detenção e mais grave se a coisa é **veículo, "
         "embarcação, aeronave ou arma**."),

    h2("5. Entorpecentes (art. 290)"),
    key("Tráfico, posse ou uso",
        "Receber, preparar, produzir, vender, fornecer, **trazer consigo**, guardar, ministrar ou entregar, de qualquer forma, a consumo substância "
        "entorpecente ou que determine dependência, **ainda que para uso próprio**, em **lugar sujeito à administração militar**, sem autorização: "
        "**reclusão até 5 anos**. Pela Lei 14.688/2023, a pena é **aumentada da metade** se o agente é **militar em serviço**, e o **tráfico** tem pena de "
        "**reclusão de 5 a 15 anos**."),
    bl("O CPM **não** distingue o usuário com as medidas brandas do art. 28 da **Lei 11.343/2006**: pelo **princípio da especialidade**, aplica-se o art. "
       "290 em local sob administração militar.",
       "Também respondem: o militar que fornece droga a **outro militar**, mesmo fora de local militar; o militar que pratica a conduta **em serviço**; e o "
       "militar que se **apresenta para o serviço sob efeito** de entorpecente (§ 3º).",
       "O **STF** (Plenário, HC 103.684) **não admite** o princípio da **insignificância** na posse de pequena quantidade de droga em local militar, pela "
       "gravidade para a **hierarquia, a disciplina e a segurança** da tropa."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Homicídio qualificado**: inclui matar **agente de segurança** ou seus parentes, em razão da função (Lei 14.688/2023).",
       "**Perdão judicial**: no **homicídio culposo**.",
       "**Infração disciplinar** no lugar do crime: **lesão levíssima** e **furto atenuado** (primário, até **1/10 do salário mínimo**).",
       "**Furto de uso**: é **crime** no CPM.",
       "**Latrocínio**: **15 a 30 anos**.",
       "**Art. 290**: até para **uso próprio**; sem **insignificância** (STF)."),
]

QUIZ = quiz([
    ("C", "O homicídio simples no CPM é punido com reclusão de seis a vinte anos.", "Art. 205."),
    ("E", "A Lei 14.688/2023 criou o tipo autônomo de feminicídio no CPM.", "O CPM não tem tipo específico de feminicídio."),
    ("C", "É qualificado o homicídio praticado contra agente de segurança pública, no exercício da função ou em razão dela.", "Art. 205, § 2º, com a Lei 14.688/2023."),
    ("E", "O perdão judicial não é admitido no homicídio culposo do CPM.", "Foi previsto pela Lei 14.688/2023 (art. 206, § 3º)."),
    ("C", "No caso de lesões levíssimas, o juiz pode considerar a infração como disciplinar.", "Art. 209, § 6º."),
    ("E", "A lesão corporal seguida de morte não tem previsão no CPM.", "Art. 209, § 3º-A (Lei 14.688/2023)."),
    ("C", "O crime de maus-tratos no CPM tem a pena aumentada se a vítima é maior de sessenta anos.", "Art. 213, § 3º."),
    ("E", "Na difamação, o CPM admite a exceção da verdade em qualquer caso.", "Só se o ofendido é funcionário público ou militar e a ofensa se refere às funções (art. 215)."),
    ("C", "A injúria com elementos referentes a raça ou religião tem pena de reclusão no CPM.", "Art. 216, § 2º."),
    ("E", "A ameaça motivada por fato relativo ao serviço militar tem a pena reduzida.", "Tem a pena aumentada de 1/3 (art. 223)."),
    ("C", "No furto de coisa de pequeno valor por agente primário, o juiz pode considerar a infração como disciplinar.", "Art. 240, § 1º."),
    ("E", "Para o furto atenuado do CPM, considera-se de pequeno valor a coisa que não exceda um salário mínimo.", "Até um décimo do salário mínimo (art. 240, § 1º)."),
    ("C", "O furto de uso é crime previsto no CPM.", "Art. 241."),
    ("E", "No CPM, a pena do furto de uso é a mesma, qualquer que seja a coisa subtraída.", "Aumenta da metade se veículo motorizado, embarcação, aeronave ou arma."),
    ("C", "O furto praticado durante o repouso noturno tem pena mais grave no CPM.", "Art. 240, § 4º."),
    ("E", "No CPM, o latrocínio é punido com reclusão de oito a vinte anos.", "Reclusão de 15 a 30 anos (art. 242, § 3º)."),
    ("C", "No CPM, o estelionato tem a pena agravada quando praticado contra a administração militar.", "Art. 251, § 3º."),
    ("E", "O CPM não pune quem traz consigo substância entorpecente para uso próprio em local sujeito à administração militar.", "O art. 290 pune ainda que para uso próprio."),
    ("C", "Pelo princípio da especialidade, a posse de droga em local militar é regida pelo art. 290 do CPM, e não pelo art. 28 da Lei 11.343/2006.", "Especialidade."),
    ("E", "O STF admite o princípio da insignificância na posse de pequena quantidade de droga em quartel.", "Não admite (HC 103.684)."),
], 20)

SOURCES = ["Código Penal Militar, arts. 205 a 267 e 290, com a redação da Lei 14.688/2023; STF, HC 103.684.", SRC_A]
