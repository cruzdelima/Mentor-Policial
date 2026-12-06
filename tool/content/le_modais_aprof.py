# -- coding: utf-8 --
"""Língua Estrangeira · Verbos modais, voz passiva e question tags (inglês) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LE-05"

MATERIAL = material(
    "le-modais-02", "LE", TOPIC, "aprofundado",
    "Verbos modais, voz passiva e question tags (inglês)", "Língua Estrangeira · Inglês",
    "lingua_estrangeira_modais_aprofundado", "Lingua_Estrangeira_Modais_Voz_Passiva_APROFUNDADO.pdf",
    "Língua Estrangeira  ·  Inglês",
    ["Modais, voz passiva", "e question tags"],
    ["Can, could, may, might, must, should, would e semimodais; modais no passado (must have done); voz passiva em todos",
     "os tempos e com modais; causativo (have something done); question tags, com 20 questões no estilo Cebraspe."],
    [("01", "Modais: características", "sem -s, sem do, seguidos da forma base"),
     ("02", "Modais: sentidos", "habilidade, permissão, obrigação, conselho, dedução"),
     ("03", "Modais no passado", "must have, should have, could have"),
     ("04", "Voz passiva", "be + particípio em todos os tempos"),
     ("05", "Question tags", "frase afirmativa, tag negativa, e vice-versa"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Verbos modais, voz passiva e question tags (inglês) — Língua Estrangeira",
    "Base: MURPHY, R. English Grammar in Use. Cambridge; SWAN, M. Practical English Usage. Oxford.", 80)

THEORY = [
    exam("Como estudar este material",
         "A banca pergunta **o sentido do modal no contexto** (o *must* da frase indica obrigação ou dedução?), a diferença entre **mustn't** (proibição) e "
         "**don't have to** (não é necessário) e a **transformação para a voz passiva** (o tempo do *be* acompanha o tempo da ativa). Nas **question tags**, "
         "basta aplicar a regra do auxiliar e da polaridade invertida."),

    h2("1. Características dos modais"),
    bl("**Não** recebem **-s** na 3ª pessoa: *She **can** drive* (e não *cans*).",
       "São seguidos do **infinitivo sem to** (forma base): *You **must stop***, e não *must to stop*. Exceções: *ought **to***, *have **to***.",
       "**Não** usam *do/does/did*: negativa com *not* (*cannot / can't, mustn't, shouldn't*); pergunta com inversão (*Can I go?*).",
       "Não têm infinitivo nem particípio: para outros tempos usam-se equivalentes (*be able to, have to*): *She **will be able to** come*."),

    h2("2. Sentidos dos modais"),
    tb(["Modal", "Sentidos principais", "Exemplo"], [0.18, 0.4, 0.42], [
        ("**can**", "habilidade; permissão informal; possibilidade", "*He can speak Spanish.* / *You can park here.*"),
        ("**could**", "habilidade no passado; pedido educado; possibilidade", "*Could you show me your ID?*"),
        ("**may**", "permissão formal; possibilidade", "*May I come in?* / *It may rain.*"),
        ("**might**", "possibilidade **menor**", "*The suspect might be armed.*"),
        ("**must**", "**obrigação** (do falante, normas); **dedução** certa", "*You must wear a seat belt.* / *He must be tired.*"),
        ("**mustn't**", "**proibição**", "*You mustn't smoke here.*"),
        ("**don't have to**", "**ausência de obrigação** (não precisa)", "*You don't have to come tomorrow.*"),
        ("**should / ought to**", "**conselho**, recomendação", "*You should call a lawyer.*"),
        ("**would**", "pedido educado; hipótese; hábito passado", "*Would you open the door?*"),
        ("**had better**", "advertência forte (melhor fazer, senão...)", "*You'd better leave now.*"),
    ]),
    trap("Pegadinha: mustn't x don't have to",
         "*You **mustn't** enter* = é **proibido** entrar. *You **don't have to** enter* = você **não precisa** entrar (mas pode). Na negativa, os sentidos se "
         "separam, embora *must* e *have to* sejam próximos na afirmativa."),

    h2("3. Modais no passado (modal + have + particípio)"),
    tb(["Forma", "Sentido", "Exemplo"], [0.24, 0.36, 0.4], [
        ("**must have** + part.", "**dedução** quase certa sobre o passado", "*The door is broken; someone must have forced it.*"),
        ("**can't have** + part.", "dedução **negativa** (impossível que tenha)", "*He can't have done it; he was in jail.*"),
        ("**should have** + part.", "**crítica** ou arrependimento (devia ter feito, mas não fez)", "*You should have called me.*"),
        ("**could / might have** + part.", "**possibilidade** no passado", "*The thief might have used the back door.*"),
    ]),

    h2("4. Voz passiva"),
    bl("Forma: verbo *be* no **mesmo tempo** do verbo da ativa + **particípio passado** do verbo principal. O **objeto** da ativa vira **sujeito** da passiva; "
       "o agente, se necessário, vem com *by*.",
       "Usa-se quando o **agente é desconhecido, óbvio ou irrelevante**, ou quando o foco está na **ação**: *The car **was stolen** last night*."),
    tb(["Tempo", "Ativa", "Passiva"], [0.24, 0.38, 0.38], [
        ("Simple present", "*They arrest many people.*", "*Many people **are arrested**.*"),
        ("Present continuous", "*They are questioning him.*", "*He **is being questioned**.*"),
        ("Simple past", "*The police caught the thief.*", "*The thief **was caught** by the police.*"),
        ("Present perfect", "*Someone has stolen my car.*", "*My car **has been stolen**.*"),
        ("Future (will)", "*They will open an inquiry.*", "*An inquiry **will be opened**.*"),
        ("Modal", "*You must report the incident.*", "*The incident **must be reported**.*"),
    ]),
    bl("**Passiva impessoal**: *It is said that he is dangerous* = *He **is said to be** dangerous*.",
       "**Causativo**: ***have/get something done*** (mandar fazer): *I **had my car repaired*** (mandei consertar meu carro; outra pessoa consertou)."),

    h2("5. Question tags"),
    bl("Regra: frase **afirmativa** → tag **negativa**; frase **negativa** → tag **afirmativa**, com o **mesmo auxiliar** e o **pronome** do sujeito.",
       "Sem auxiliar na frase, usa-se ***do/does/did***: *She works here, **doesn't she**?*; *He called you, **didn't he**?*",
       "Casos especiais: *I am* → ***aren't I***; *Let's* → ***shall we***; imperativo → ***will you***; *There is* → ***isn't there***; *Nobody/nothing* "
       "(sentido negativo) → tag **afirmativa** (*Nobody called, **did they**?*)."),
    tb(["Frase", "Tag"], [0.6, 0.4], [
        ("*You are a police officer,*", "*aren't you?*"),
        ("*They can't stay,*", "*can they?*"),
        ("*She has finished the report,*", "*hasn't she?*"),
        ("*He never lies,*", "*does he?* (never é negativo)"),
        ("*I'm right,*", "*aren't I?*"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("Modal: sem -s, sem *do*, + forma **base**.",
       "*Must* = obrigação **ou** dedução, conforme o contexto.",
       "*Mustn't* = **proibição**; *don't have to* = **não precisa**.",
       "*Should have done* = devia ter feito (**não fez**).",
       "Passiva: *be* no tempo da ativa + **particípio**.",
       "Tag: polaridade **invertida**, mesmo auxiliar."),
]

QUIZ = quiz([
    ("C", "A frase “She can drive a truck” está correta, pois os verbos modais não recebem -s na terceira pessoa do singular.", "Sem -s."),
    ("E", "A frase “You must to wear a seat belt” está gramaticalmente correta.", "Must + forma base: must wear."),
    ("C", "Na frase “He must be tired after the night shift”, o modal “must” expressa uma dedução.", "Conclusão lógica."),
    ("C", "Na frase “You mustn't park here”, há ideia de proibição.", "Mustn't."),
    ("E", "As frases “You mustn't come” e “You don't have to come” têm o mesmo sentido.", "Proibição x ausência de obrigação."),
    ("C", "Na frase “You should call a lawyer”, o modal expressa conselho.", "Should."),
    ("E", "Na frase “The suspect might be armed”, o modal indica certeza absoluta.", "Indica possibilidade."),
    ("C", "Em “May I come in?”, o modal é usado para pedir permissão de forma polida.", "May."),
    ("C", "Na frase “Someone must have forced the door”, expressa-se uma dedução sobre o passado.", "Must have + particípio."),
    ("E", "Na frase “You should have called me”, entende-se que a pessoa telefonou, como era recomendado.", "Indica que não telefonou."),
    ("C", "A voz passiva de “The police caught the thief” é “The thief was caught by the police”.", "Simple past: was + particípio."),
    ("E", "A voz passiva de “Someone has stolen my car” é “My car was been stolen”.", "Has been stolen."),
    ("C", "A frase “The incident must be reported” está na voz passiva com verbo modal.", "Modal + be + particípio."),
    ("E", "Na frase “He is being questioned”, a voz é ativa.", "Passiva no present continuous."),
    ("C", "Na frase “I had my car repaired”, entende-se que outra pessoa consertou o carro.", "Causativo."),
    ("C", "A question tag adequada para “She works here” é “doesn't she?”.", "Do/does quando não há auxiliar."),
    ("E", "A question tag adequada para “They can't stay” é “can't they?”.", "Frase negativa → tag afirmativa: can they?"),
    ("C", "A question tag adequada para “I'm right” é “aren't I?”.", "Caso especial."),
    ("E", "A question tag adequada para “Let's go” é “don't we?”.", "Shall we?"),
    ("C", "A question tag adequada para “He never lies” é “does he?”, pois “never” tem sentido negativo.", "Tag afirmativa."),
], 20)

SOURCES = ["MURPHY, R. English Grammar in Use. Cambridge.", "SWAN, M. Practical English Usage. Oxford.", SRC_A]
