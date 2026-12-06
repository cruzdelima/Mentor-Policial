# -*- coding: utf-8 -*-
"""Versões dos materiais por banca.

O texto dos módulos é escrito na versão base (Cebraspe). Este arquivo gera as outras:

* **neutro**: para carreiras cuja banca varia por estado (PC, PM, BM, PP, GCM no ciclo básico). Não cita banca
  específica; as questões continuam certo/errado, sem desconto por erro.
* **aocp**: para concursos do Instituto AOCP (CFO CBMPE e CFO PMPE 2026). O texto vem da versão neutra, com as
  seções "como cobra" dirigidas ao AOCP e um quadro da banca no início; nas questões, o Bloco A continua certo/errado
  (treino do conteúdo) e o Bloco B é de múltipla escolha com 5 alternativas, no padrão do AOCP.

Para uma banca nova: crie o perfil em PROFILES, as regras de texto e o arquivo de questões (me_<perfil>_<matéria>.py).
"""
import copy
import importlib
import re
from types import SimpleNamespace

PROFILES = {
    'cebraspe': {'nome': 'Cebraspe', 'quiz': 'estilo Cebraspe'},
    'neutro': {'nome': '', 'quiz': 'questões comentadas'},
    'aocp': {'nome': 'Instituto AOCP', 'quiz': 'certo/errado + padrão Instituto AOCP'},
}

# ------------------------------------------------------------------ regras de texto (ordem importa)
# Cada regra: (regex, substituição na versão neutra, substituição na versão AOCP)
RULES = [
    # quantidades de questões na capa e nas fontes
    (r'20 questões no estilo Cebraspe e gabarito comentado', '20 questões com gabarito comentado',
     '20 questões (10 de certo ou errado e 10 no padrão AOCP) com gabarito comentado'),
    (r'10 questões no estilo Cebraspe com gabarito comentado', '10 questões com gabarito comentado',
     '10 questões (5 de certo ou errado e 5 no padrão AOCP) com gabarito comentado'),
    (r'20 questões no estilo Cebraspe', '20 questões comentadas', '20 questões (10 de certo ou errado e 10 no padrão AOCP)'),
    (r'10 questões no estilo Cebraspe', '10 questões comentadas', '10 questões (5 de certo ou errado e 5 no padrão AOCP)'),
    (r'itens inéditos no estilo Cebraspe', 'itens inéditos', 'itens inéditos; o Bloco B segue o padrão do Instituto AOCP'),
    (r'padrão de cobrança do Cebraspe', 'padrão de cobrança das bancas', 'padrão de cobrança das bancas, em especial o do Instituto AOCP'),
    (r'10 itens certo/errado \+ gabarito comentado', '10 itens + gabarito comentado', '5 itens certo/errado + 5 de múltipla escolha AOCP'),
    (r'20 itens certo/errado \+ gabarito comentado', '20 itens + gabarito comentado', '10 itens certo/errado + 10 de múltipla escolha AOCP'),
    # títulos de seção
    (r'Como o Cebraspe cobra', 'Como as bancas cobram', 'Como o Instituto AOCP cobra'),
    (r'Como as bancas cobram', 'Como as bancas cobram', 'Como o Instituto AOCP cobra'),
    (r'Como o Cebraspe formula os itens', 'Como as bancas formulam as questões', 'Como as bancas formulam as questões'),
    (r'Substituições que o Cebraspe testa', 'Substituições que as bancas testam', 'Substituições que as bancas testam'),
    (r'Método de resolução \(Cebraspe\)', 'Método de resolução', 'Método de resolução'),
    (r'como ler o texto e julgar cada item do Cebraspe', 'como ler o texto e resolver cada questão', 'como ler o texto e resolver cada questão'),
    # regra geral: o Cebraspe → a banca / as provas
    (r'nas provas de interpretação do Cebraspe', 'nas provas de interpretação', 'nas provas de interpretação'),
    (r'nas provas do Cebraspe', 'nas provas', 'nas provas'),
    (r'itens do Cebraspe', 'itens de prova', 'questões de prova'),
    (r'formato preferido do Cebraspe', 'formato preferido das bancas', 'formato preferido das bancas'),
    (r'\bno Cebraspe\b', 'nas provas', 'nas provas'),
    (r'\bpelo Cebraspe\b', 'pelas bancas', 'pelas bancas'),
    (r'\bO Cebraspe\b', 'A banca', 'A banca'),
    (r'\bo Cebraspe\b', 'a banca', 'a banca'),
    (r'\bdo Cebraspe\b', 'das bancas', 'das bancas'),
    (r'\bao Cebraspe\b', 'à banca', 'à banca'),
]

# Trechos que a regra geral não resolve bem (frases sobre o formato certo/errado). Aplicados antes das regras.
OVERRIDES = [
    ('Na dúvida real, **deixe em branco**: no Cebraspe, cada erro anula um acerto.',
     'Na dúvida real, confira a regra da sua banca: no Cebraspe, cada erro anula um acerto (deixe em branco); na múltipla escolha, '
     'o erro não desconta (não deixe em branco).',
     'Na dúvida real, **não deixe em branco**: no Instituto AOCP o erro não desconta. Elimine as alternativas erradas e marque a mais provável.'),
    ('Bancas como AOCP, FGV e Vunesp cobram a identificação da figura num trecho do texto; o Cebraspe costuma cobrar o **efeito**',
     'Bancas de múltipla escolha (AOCP, FGV, Vunesp) cobram a identificação da figura num trecho do texto; o Cebraspe costuma cobrar o **efeito**',
     'O Instituto AOCP cobra a **identificação da figura** num trecho do texto (“no trecho, há…”); outras bancas também cobram o **efeito**'),
]


def _sub_text(s, prof):
    if not isinstance(s, str) or ('Cebraspe' not in s and 'certo/errado' not in s and 'Como as bancas cobram' not in s):
        return s
    for old, neu, aocp in OVERRIDES:
        s = s.replace(old, (neu if prof == 'neutro' else aocp).replace('Cebraspe', '\x00'))
    for rx, neu, aocp in RULES:
        s = re.sub(rx, neu if prof == 'neutro' else aocp, s)
    return s.replace('\x00', 'Cebraspe')


def _walk(x, prof):
    if isinstance(x, str):
        return _sub_text(x, prof)
    if isinstance(x, list):
        return [_walk(i, prof) for i in x]
    if isinstance(x, tuple):
        return tuple(_walk(i, prof) for i in x)
    if isinstance(x, dict):
        return {k: _walk(v, prof) for k, v in x.items()}
    return x


# ------------------------------------------------------------------ quadros do Instituto AOCP por matéria
AOCP_INTRO = {
    'LP': ("Sua banca: Instituto AOCP",
           "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Português, "
           "quase tudo parte de um **texto-base**: “de acordo com o texto”, “o termo destacado refere-se a”, “assinale a alternativa em que a "
           "reescrita mantém o sentido e a correção”. São comuns os enunciados “assinale a alternativa **incorreta**” e os de assertivas "
           "(“analise as assertivas I, II e III e assinale a alternativa correta”). Leia o comando duas vezes antes de olhar as alternativas."),
    'DC': ("Sua banca: Instituto AOCP",
           "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Direito "
           "Constitucional, o AOCP cobra sobretudo a **letra da Constituição**: as alternativas reproduzem artigos com **uma palavra trocada** "
           "(prazo, quórum, competência, “salvo”/“inclusive”). É frequente o comando “**de acordo com a Constituição Federal**, assinale a "
           "alternativa correta” e também “assinale a alternativa **incorreta**”. Jurisprudência aparece menos que no Cebraspe, mas súmulas "
           "vinculantes conhecidas caem."),
    'INFO': ("Sua banca: Instituto AOCP",
             "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Informática, "
             "o AOCP cobra **conceitos e definições** (“assinale a alternativa que apresenta o conceito de…”) e situações práticas curtas. "
             "Associe cada termo à sua definição exata: as alternativas erradas costumam trazer a definição de um termo vizinho."),
    'RLM': ("Sua banca: Instituto AOCP",
            "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Raciocínio "
            "Lógico e Matemática, o AOCP cobra sobretudo **problemas com contas** (porcentagem, proporção, combinatória, probabilidade, "
            "funções e geometria) e, na lógica, **equivalências e negações** (“assinale a alternativa que apresenta a negação de...”). "
            "As alternativas erradas costumam trazer o resultado de um **erro comum** de cálculo."),
    'CONT': ("Sua banca: Instituto AOCP",
             "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Contabilidade, "
             "o AOCP alterna conceitos e pequenos cálculos; confira cada alternativa contra a definição da norma."),
    'DA': ("Sua banca: Instituto AOCP",
           "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Direito "
           "Administrativo, o AOCP cobra **conceitos da doutrina** (atributos do ato, espécies de descentralização, poderes) e a **letra da "
           "lei** (Lei 14.133/2021, Lei de Improbidade, Lei de Processo Administrativo), com comandos como “assinale a alternativa correta "
           "acerca de...” e “assinale a alternativa **incorreta**”. Súmulas do STF e do STJ conhecidas também aparecem."),
    'INST': ("Sua banca: Instituto AOCP",
             "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Legislação "
             "Institucional, o AOCP cobra a **letra da lei**: prazos, quem é competente, a quem cada órgão se subordina, listas de penas, "
             "requisitos e garantias. As alternativas erradas trocam **um número** (dias, anos), **uma autoridade** ou **um órgão** por outro "
             "vizinho. São comuns os comandos “de acordo com a Lei nº…, assinale a alternativa correta” e “assinale a alternativa **incorreta**”."),
    'DH': ("Sua banca: Instituto AOCP",
           "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Direitos Humanos, "
           "o AOCP cobra sobretudo o **texto dos tratados e das leis** (DUDH, Pacto de San José, convenções, Estatutos) e as **características** "
           "dos direitos humanos. Atenção a **números** (idades, prazos, quóruns), a **quem cabe** cada competência (Comissão x Corte) e a "
           "termos trocados por vizinhos (“derrogável” x “inderrogável”, “progressivo” x “imediato”)."),
    'DPM': ("Sua banca: Instituto AOCP",
            "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Direito Penal "
            "Militar, o AOCP cobra a **letra do CPM** com a redação da **Lei 14.688/2023**: hipóteses do **art. 9º**, penas e seus limites, "
            "prazos de prescrição, idades e as **diferenças em relação ao CP comum**. As alternativas erradas trocam **um número** (8 x 30 dias, "
            "1/3 x metade) ou **a justiça competente**. Súmulas de competência do STJ também aparecem."),
    'DPPM': ("Sua banca: Instituto AOCP",
             "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Direito "
             "Processual Penal Militar, o AOCP cobra a **letra do CPPM**: **prazos** (IPM em 20 e 40 dias, denúncia em 5 e 15, recursos em 3 e "
             "5), **quem pode** praticar cada ato (encarregado, juiz, Conselho, MP), os requisitos da **menagem** e da **preventiva** e a "
             "**competência** da Justiça Militar estadual (CF, art. 125). As alternativas erradas trocam **um número** ou **uma autoridade**."),
    'FIS': ("Sua banca: Instituto AOCP",
            "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Física, o AOCP "
            "cobra **problemas com contas** (MU, MUV, leis de Newton, energia, colisões), quase sempre com **g = 10 m/s²** e valores redondos, "
            "e itens **conceituais** (inércia, ação e reação, conservação). As alternativas erradas trazem o resultado de **erros comuns**: "
            "esquecer de converter km/h em m/s, usar v no lugar de v², somar velocidades no lugar de subtrair."),
    'DP': ("Sua banca: Instituto AOCP",
           "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Direito Penal, o AOCP "
           "cobra a **letra do Código Penal** e as **súmulas** do STF e do STJ: **penas** (o CP mudou muito entre 2024 e 2026: feminicídio, furto, roubo, "
           "estelionato, crimes sexuais contra vulnerável), **frações** (tentativa, concurso de crimes, livramento) e a diferença entre institutos "
           "parecidos (concussão x corrupção, erro de tipo x erro de proibição)."),
    'DPP': ("Sua banca: Instituto AOCP",
            "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Processo Penal, o AOCP "
            "cobra a **letra do CPP**: **prazos** (inquérito, denúncia, prisão temporária), **requisitos** das prisões e das cautelares, hipóteses de "
            "**flagrante** e regras da **ação penal**. O CPP mudou em 2025 e 2026 (Leis 15.272/2025, 15.280/2025, 15.358/2026 e 15.438/2026): "
            "audiência de custódia por videoconferência, critérios de periculosidade e prazo de 12 meses para a representação na violência doméstica."),
    'QUI': ("Sua banca: Instituto AOCP",
            "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Química, o AOCP "
            "combina **conceitos** (classificar ligações, funções, reações e misturas) com **cálculos curtos** (mol, concentração, diluição, pH, "
            "meia-vida) e, para o bombeiro, a **química do fogo** e dos **produtos perigosos**. As alternativas erradas trazem o resultado de erros "
            "comuns: esquecer de balancear, não converter mL em L, trocar oxidante por redutor."),
    'BIO': ("Sua banca: Instituto AOCP",
            "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Biologia, o AOCP "
            "cobra **conceitos e associações**: organela e função, tecido e característica, órgão e sistema, doença e forma de transmissão, bioma e "
            "vegetação. As alternativas erradas trocam **uma palavra-chave** (mitocôndria por cloroplasto, artéria por veia, vírus por bactéria)."),
    'EST': ("Sua banca: Instituto AOCP",
            "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Estatística, o AOCP "
            "mistura **conceitos** (classificar variáveis, reconhecer a técnica de amostragem, interpretar erros tipo I e II) com **contas curtas**: "
            "média, mediana, variância, probabilidade de eventos e a reta de regressão. As alternativas erradas trazem o resultado de **erros comuns**: "
            "dividir por n em vez de n − 1, esquecer de subtrair a interseção, não ordenar os dados antes da mediana."),
    'LE': ("Sua banca: Instituto AOCP",
           "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Em Língua Estrangeira, o "
           "AOCP parte de um **texto** em inglês ou espanhol e pergunta a **ideia principal**, o **sentido de uma palavra no contexto**, a que termo um "
           "**pronome** se refere e a **função gramatical** de expressões do texto (tempos verbais, modais, conectivos). Os enunciados vêm em português."),
    'LPE': ("Sua banca: Instituto AOCP",
            "Questões de **múltipla escolha com 5 alternativas (A a E)**, sem desconto por erro: **nunca deixe em branco**. Na legislação especial, "
            "o AOCP cobra a **letra da lei**: **penas**, **verbos** dos tipos, **vedações** (fiança, graça, anistia, indulto) e as **causas de aumento**. "
            "Várias leis mudaram em 2024, 2025 e 2026: confira sempre a redação atual."),
}

AOCP_HOW = {
}

AOCP_HOW = {
    'DPP': ["Monte uma tabela de **prazos**: inquérito (10 preso, 30 solto; federal 15 + 15 e 30), denúncia (5 preso, 15 solto), temporária "
            "(5 + 5; hediondos 30 + 30), decadência (6 meses; 12 na violência doméstica contra a mulher).",
            "Nas prisões, a alternativa errada troca **um requisito**: a preventiva **não** pode ser decretada de ofício; a temporária só cabe no "
            "**inquérito**; o flagrante **presumido** exige ser encontrado logo depois com objetos.",
            "Na ação penal, ache a **regra**: pública incondicionada (regra), condicionada (representação ou requisição) ou privada (queixa).",
            "Sem desconto por erro: elimine o que souber e marque a mais provável."],
    'QUI': ["Nos cálculos, siga sempre o mesmo roteiro: **balancear**, ler a proporção **em mol**, converter (massa molar, 22,4 L, 6,02 × 10²³) e "
            "só então olhar as alternativas.",
            "Monte pares que a banca troca: **oxidação/redução**, **ânodo/cátodo** (pilha x eletrólise), **fulgor/combustão/ignição**, **exotérmica/"
            "endotérmica**, **ácido/base** de Arrhenius e de Brønsted.",
            "Nas questões de bombeiro, associe **classe de incêndio** ao **agente extintor** e **painel de segurança** ao produto.",
            "Sem desconto por erro: elimine o que souber e marque a mais provável."],
    'BIO': ["Faça **tabelas de associação** e revise-as: organela × função, hormônio × glândula × efeito, doença × agente × transmissão.",
            "Desconfie de alternativas com **generalizações** (“todos os seres vivos”, “sempre”, “apenas”): em Biologia há muitas exceções.",
            "Nas questões de ecologia e saúde, leia o enunciado procurando o **conceito** pedido (nicho x habitat, endemia x epidemia, vacina x soro).",
            "Sem desconto por erro: elimine o que souber e marque a mais provável."],
    'EST': ["Antes de calcular, **identifique o que se pede**: população ou amostra (N ou n − 1)? Eventos exclusivos ou não (subtrair a interseção)?",
            "Decore as **propriedades**: somar constante não muda a variância; multiplicar por k multiplica a variância por k²; a reta de regressão "
            "passa por (x̄, ȳ); na regressão simples, R² = r².",
            "Use as alternativas a seu favor: estime a ordem de grandeza e elimine as **impossíveis** (probabilidade maior que 1, variância negativa, "
            "correlação fora de −1 a 1).",
            "Sem desconto por erro: elimine o que souber e marque a mais provável."],
    'LE': ["Leia **primeiro as perguntas** e depois o texto: assim você sabe o que procurar.",
           "Use os **cognatos** e o **contexto** para deduzir o sentido das palavras, mas cuidado com os **falsos cognatos** (*actually*, *pretend*; "
           "*exquisito*, *embarazada*).",
           "Nas questões de gramática, identifique a **função** da palavra no trecho: um *since* pode indicar tempo ou causa; um *should*, conselho ou "
           "obrigação.",
           "Sem desconto por erro: elimine o que souber e marque a mais provável."],
    'LPE': ["Associe cada lei ao seu **número** e aos **pontos-chave**: Drogas (11.343/2006), Desarmamento (10.826/2003), Hediondos (8.072/1990), "
            "Tortura (9.455/1997), Abuso de Autoridade (13.869/2019), Organização Criminosa (12.850/2013), Maria da Penha (11.340/2006).",
            "As alternativas erradas trocam **um número** (penas, quantidade de integrantes, prazos) ou **uma vedação** (hediondo admite fiança? não).",
            "Atenção às mudanças recentes: Lei Antifacção (15.358/2026), pacote antifeminicídio (14.994/2024) e as novas medidas protetivas.",
            "Sem desconto por erro: elimine o que souber e marque a mais provável."],
    'DPM': ["Compare cada número com o CPM **atual**: a Lei 14.688/2023 revogou penas (reforma, suspensão do posto) e mudou regras (menoridade, "
            "concurso formal, sistema trifásico).",
            "Nas questões de **competência**, pergunte: o réu é **civil** ou **militar estadual**? A vítima de crime doloso contra a vida é "
            "**civil**? Isso resolve a maioria das alternativas.",
            "Desconfie de alternativas que aplicam ao CPM institutos do CP comum que ele **não tem**: ação privada exclusiva, perdão do "
            "ofendido, Lei 9.099/1995 e insignificância para drogas.",
            "Sem desconto por erro: elimine o que souber e marque a mais provável."],
    'DP': ["Questões de pena trocam **um número**: estude as penas **atualizadas** (furto 1 a 6, roubo 6 a 10, latrocínio 24 a 30, feminicídio 20 a "
           "40, estupro de vulnerável 10 a 18) e desconfie de alternativas com as penas antigas.",
           "Nos crimes contra a administração, ache o **verbo**: exigir (concussão), solicitar ou receber (corrupção passiva), oferecer (corrupção "
           "ativa), sentimento pessoal (prevaricação).",
           "Nas frações, decore os pares: tentativa e arrependimento posterior **1/3 a 2/3**; formal **1/6 a 1/2**; continuado **1/6 a 2/3**; erro de "
           "proibição evitável **1/6 a 1/3**.",
           "Sem desconto por erro: elimine o que souber e marque a mais provável."],
    'DPPM': ["Monte uma tabela de **prazos** e revise antes da prova: IPM (20 preso, 40 + 20 solto), detenção (30 + 20), denúncia (5 e 15), "
             "nota de culpa (24 h), instrução (50 e 90), alegações (8), RESE (3), apelação e embargos (5).",
             "Nas questões de **competência**, pergunte: o réu é **civil** (justiça comum) ou **militar estadual**? A vítima é **civil**? O crime é "
             "**doloso contra a vida** (júri)? Isso resolve a maioria das alternativas.",
             "Desconfie de alternativas que trazem para o CPPM institutos do CPP comum que ele **não tem**: **fiança**, ação **privada**, exceção de "
             "**ilegitimidade de parte**, Lei 9.099/1995.",
             "Sem desconto por erro: elimine o que souber e marque a mais provável."],
    'INST': ["As alternativas erradas trocam **um número** (2 x 5 dias úteis, 30 x 60 dias, 3 x 10 anos) ou **uma autoridade** (Comandante x "
             "Subcomandante, Governador x Secretário). Confira o detalhe numérico antes de marcar.",
             "Em listas (penas, princípios, requisitos, órgãos), procure o **intruso**: um item de outra lei ou de outro órgão.",
             "No comando “assinale a alternativa **incorreta**”, marque C ou E em cada alternativa: a resposta é a única E.",
             "Sem desconto por erro: elimine o que souber e marque a mais provável."],
    'DH': ["Nos tratados, a troca costuma estar em **quem faz o quê**: a **Comissão** recebe petições; a **Corte** julga; só **Estados e a "
           "Comissão** levam casos à Corte Interamericana.",
           "Desconfie de alternativas que tornam **absolutos** direitos que admitem restrição, ou que dizem que um direito inderrogável pode ser "
           "suspenso no estado de emergência.",
           "Nos Estatutos (Pessoa Idosa, Pessoa com Deficiência, ECA), decore as **idades** e os **números** (60 e 80 anos, 12 e 18 anos, "
           "prioridades e percentuais).",
           "Sem desconto por erro: elimine o que souber e marque a mais provável."],
    'LP': ["Cada questão tem **5 alternativas** e só uma resposta. Desconfie de alternativas com palavras absolutas (“sempre”, “nunca”, “apenas”).",
           "Nas questões de **reescrita**, teste as cinco: a correta mantém **sentido e correção**; as erradas mudam o sentido ou criam erro gramatical.",
           "No comando “assinale a alternativa **incorreta**”, marque cada alternativa com C ou E na margem: a resposta é a única E.",
           "Com assertivas I, II e III, julgue uma por uma e só então procure a alternativa que corresponde ao resultado."],
    'DC': ["As alternativas copiam o texto da Constituição com **uma palavra trocada**: prazo (dia × noite, 2 × 3 anos), quórum (maioria absoluta × 2/3), "
           "competência (Câmara × Senado) ou expressão de exceção (“salvo” × “inclusive”).",
           "No comando “assinale a alternativa **incorreta**”, marque C ou E em cada alternativa: a resposta é a única errada.",
           "Quando duas alternativas parecem certas, uma delas extrapola o texto (“sempre”, “em qualquer hipótese”). Fique com a mais fiel à letra da lei.",
           "Sem desconto por erro: elimine o que souber e marque a mais provável."],
    'INFO': ["Cada alternativa costuma trazer a definição de um termo diferente: identifique o termo pedido e procure a definição exata.",
             "Sem desconto por erro: elimine as alternativas absurdas e marque a mais provável."],
    'RLM': ["Faça a conta antes de olhar as alternativas: as erradas trazem o resultado de erros comuns (somar porcentagens, usar arranjo "
            "no lugar de combinação, esquecer o C(n, k) da probabilidade).",
            "Em lógica, simbolize a frase do enunciado e cada alternativa; a pegadinha preferida é a **recíproca** no lugar da contrapositiva.",
            "Quando a conta é longa, **teste as alternativas** no enunciado: muitas vezes é mais rápido.",
            "Sem desconto por erro: elimine o que souber e marque a mais provável."],
    'CONT': ["Refaça os cálculos com calma: as alternativas erradas trazem os resultados de erros comuns.",
             "Sem desconto por erro: nunca deixe em branco."],
    'DA': ["As alternativas erradas trocam **um conceito por outro vizinho**: descentralização × desconcentração, autorização × permissão, "
           "anulação × revogação, poder hierárquico × disciplinar. Defina o conceito pedido antes de ler as opções.",
           "Na letra da lei, a troca costuma estar em **prazos** (5 anos, 120 dias), **quem decide** (autoridade × chefe imediato) e "
           "expressões como “sempre”, “em qualquer caso” ou “exclusivamente”.",
           "No comando “assinale a alternativa **incorreta**”, julgue cada alternativa com C ou E: a resposta é a única E.",
           "Sem desconto por erro: elimine o que souber e marque a mais provável."],
    'FIS': ["Converta as unidades **antes** da conta (km/h ÷ 3,6; gramas em kg; cm em m) e escreva a fórmula; só então olhe as alternativas.",
            "Confira a **ordem de grandeza** do resultado: um carro não freia em 2 m a 100 km/h, nem um passageiro de 70 kg pesa 70 N.",
            "Nos itens conceituais, procure a palavra que estraga a alternativa: “sempre”, “nunca”, “depende da massa”, “se anulam”.",
            "Sem desconto por erro: elimine as alternativas absurdas e marque a mais provável."],
}


def _add_aocp_blocks(theory, subject, has_how):
    """Insere o quadro do AOCP no início e as dicas na seção 'Como o Instituto AOCP cobra' (ou ao final)."""
    out = list(theory)
    intro = AOCP_INTRO.get(subject)
    if intro:
        pos = 1 if out and out[0].get('t') == 'callout' else 0
        out.insert(pos, {'t': 'callout', 'style': 'key', 'title': intro[0], 'text': intro[1]})
    how = AOCP_HOW.get(subject)
    if how:
        for i, b in enumerate(out):
            if b.get('t') == 'h2' and 'Instituto AOCP' in b.get('text', ''):
                out.insert(i + 1, {'t': 'bullets', 'items': how})
                break
        else:
            if has_how:
                out += [{'t': 'h2', 'text': 'Como o Instituto AOCP cobra'}, {'t': 'bullets', 'items': how}]
    return out


# ------------------------------------------------------------------ questões
INSTR_NEUTRO_20 = ("Julgue os itens a seguir como certos ou errados. São 20 itens: o Bloco A treina o conteúdo; o Bloco B segue o estilo "
                   "de prova. Se a sua banca for o Cebraspe, lembre que lá cada erro anula um acerto.")
INSTR_NEUTRO_10 = "Julgue os itens a seguir como certos ou errados. Se a sua banca for o Cebraspe, lembre que lá cada erro anula um acerto."
INSTR_AOCP = ("O Bloco A treina o conteúdo com itens de certo ou errado. O Bloco B segue o padrão do Instituto AOCP: múltipla escolha "
              "com 5 alternativas e uma única resposta. Não há desconto por erro: não deixe questões em branco.")
GA_AOCP = "Bloco A · treino do conteúdo (certo ou errado)"
GB_AOCP = "Bloco B · padrão Instituto AOCP (múltipla escolha)"


def me_items(items, start, group):
    """items: lista de (letra, enunciado, [5 alternativas], comentário[, texto de apoio])."""
    qs = []
    for i, it in enumerate(items, start=start):
        ans, text, opts, comment = it[0], it[1], it[2], it[3]
        assert ans in 'ABCDE' and len(opts) == 5, f'questão {i}: gabarito {ans} / {len(opts)} alternativas'
        q = {'id': f'm{i}', 'answer': ans, 'text': text, 'options': list(opts), 'comment': f'**Gabarito: {ans}.** ' + comment, 'group': group}
        if len(it) > 4:
            q['context'] = it[4]
        qs.append(q)
    return qs


def _quiz_neutro(quiz):
    q = copy.deepcopy(quiz)
    n = len(q['questions'])
    q['banca'] = PROFILES['neutro']['quiz']
    q['instructions'] = INSTR_NEUTRO_20 if n == 20 else INSTR_NEUTRO_10
    q['penalty'] = False
    for x in q['questions']:
        if x.get('group', '').startswith('Bloco B'):
            x['group'] = 'Bloco B · estilo de prova'
    return q


def _quiz_aocp(quiz, me):
    base = copy.deepcopy(quiz['questions'])
    n = len(base)
    keep = 10 if n == 20 else 5
    a = []
    for x in base[:keep]:
        x['group'] = GA_AOCP
        a.append(x)
    b = me_items(me, keep + 1, GB_AOCP)
    assert len(b) == keep, f'Bloco B do AOCP precisa de {keep} questões (tem {len(b)})'
    return {'style': 'MISTO', 'banca': PROFILES['aocp']['quiz'], 'instructions': INSTR_AOCP, 'penalty': False, 'questions': a + b}


def _me_for(module_name, subject):
    try:
        mod = importlib.import_module(f'me_aocp_{subject.lower()}')
    except ModuleNotFoundError:
        return None
    return getattr(mod, 'ME', {}).get(module_name)


def variant(C, prof):
    """Gera a versão `prof` ('neutro' ou 'aocp') do módulo C. Retorna None se a versão não puder ser gerada."""
    name = C.__name__
    subject = C.MATERIAL['subjectId']
    me = None
    if prof == 'aocp':
        me = _me_for(name, subject)
        if me is None:
            return None
    M = _walk(copy.deepcopy(C.MATERIAL), prof)
    folder = M['folder']
    M['pdf'] = f'{folder}.{prof}.pdf'
    M['outName'] = M['outName'].replace('.pdf', f'_{prof.upper()}.pdf')
    theory = _walk(copy.deepcopy(C.THEORY), prof)
    summary = _walk(copy.deepcopy(getattr(C, 'SUMMARY', None)), prof)
    if prof == 'aocp':
        has_how = any(b.get('t') == 'h2' and 'cobra' in b.get('text', '').lower() for b in C.THEORY)
        theory = _add_aocp_blocks(theory, subject, has_how=False)
        if not has_how and C.MATERIAL['kind'] == 'aprofundado':
            theory += [{'t': 'h2', 'text': 'Como o Instituto AOCP cobra'}, {'t': 'bullets', 'items': AOCP_HOW.get(subject, [])}]
        quiz = _quiz_aocp(C.QUIZ, me)
    else:
        quiz = _quiz_neutro(C.QUIZ)
    return SimpleNamespace(__name__=f'{name}[{prof}]', MATERIAL=M, THEORY=theory, SUMMARY=summary,
                           MINDMAP=_walk(copy.deepcopy(getattr(C, 'MINDMAP', None)), prof), QUIZ=quiz,
                           SOURCES=_walk(copy.deepcopy(C.SOURCES), prof))
