# -- coding: utf-8 --
"""Química · Estrutura atômica e tabela periódica — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "QUI-01"

MATERIAL = material(
    "qui-atomo-02", "QUI", TOPIC, "aprofundado",
    "Estrutura atômica e tabela periódica", "Química · Estrutura da matéria",
    "quimica_atomo_aprofundado", "Quimica_Estrutura_Atomica_Tabela_Periodica_APROFUNDADO.pdf",
    "Química  ·  Estrutura da matéria",
    ["Estrutura atômica e", "tabela periódica"],
    ["Substâncias, misturas e separação, modelos atômicos, partículas e semelhanças atômicas, distribuição eletrônica,",
     "tabela periódica, propriedades periódicas e radioatividade, com 20 questões no estilo Cebraspe."],
    [("01", "Matéria", "substâncias, misturas e métodos de separação"),
     ("02", "Átomo", "modelos, prótons, nêutrons, elétrons, isótopos e íons"),
     ("03", "Distribuição eletrônica", "diagrama de Pauling e camada de valência"),
     ("04", "Tabela periódica", "grupos, períodos e propriedades periódicas"),
     ("05", "Radioatividade", "alfa, beta, gama, meia-vida, fissão e fusão"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Estrutura atômica e tabela periódica — Química",
    "Base: química geral do ensino médio (Feltre; Usberco e Salvador); IUPAC.", 90)

THEORY = [
    exam("Como estudar este material",
         "Os itens mais frequentes: calcular **prótons, nêutrons e elétrons** (A = Z + N), reconhecer **isótopos, isóbaros e isótonos**, fazer a **distribuição "
         "eletrônica**, localizar o elemento na **tabela** e comparar **raio** e **eletronegatividade**. Em radioatividade, as contas de **meia-vida** e o efeito "
         "de cada emissão sobre **A** e **Z**. Para o bombeiro, vale lembrar o acidente com **césio-137** em Goiânia (1987)."),

    h2("1. Matéria: substâncias, misturas e separação"),
    bl("**Substância simples**: um só elemento (O2, O3, Fe). **Composta**: dois ou mais elementos (H2O, NaCl, CO2).",
       "**Alotropia**: o mesmo elemento forma substâncias simples diferentes: oxigênio (O2) e ozônio (O3); carbono grafite, diamante e fulereno.",
       "**Mistura homogênea** (solução): **uma fase** (água com sal dissolvido, ar filtrado, ligas metálicas). **Heterogênea**: **duas ou mais fases** (água e óleo, "
       "granito).",
       "**Substância pura** tem temperaturas de fusão e ebulição **constantes**; nas misturas comuns, elas variam durante a mudança de estado."),
    tb(["Mistura", "Método de separação"], [0.4, 0.6], [
        ("Sólido + líquido (heterogênea)", "**Filtração**, **decantação**, **centrifugação**"),
        ("Líquidos imiscíveis (água e óleo)", "**Funil de decantação** (de separação)"),
        ("Sólido + sólido", "Catação, peneiração, **separação magnética**, dissolução fracionada"),
        ("Sólido dissolvido em líquido (homogênea)", "**Evaporação** ou **destilação simples**"),
        ("Líquidos miscíveis (homogênea)", "**Destilação fracionada** (petróleo, álcool)"),
        ("Gases (ar)", "**Liquefação** seguida de destilação fracionada"),
    ]),

    h2("2. O átomo"),
    tb(["Modelo", "Ideia central"], [0.25, 0.75], [
        ("**Dalton**", "Esfera maciça e indivisível (“bola de bilhar”)"),
        ("**Thomson**", "Esfera positiva com elétrons incrustados (“pudim de passas”); descoberta do elétron"),
        ("**Rutherford**", "Núcleo pequeno, denso e positivo; elétrons na eletrosfera; átomo **quase todo vazio** (lâmina de ouro)"),
        ("**Bohr**", "Elétrons em **níveis de energia**; ao voltar a um nível inferior, emitem **luz** (teste de chama, fogos de artifício)"),
    ]),
    bl("**Número atômico (Z)** = número de **prótons** (identifica o elemento). **Número de massa (A)** = prótons + nêutrons: **A = Z + N**.",
       "No átomo neutro, elétrons = prótons. Ex.: sódio (Z = 11, A = 23): **11 prótons, 12 nêutrons e 11 elétrons**.",
       "**Íons**: **cátion** perdeu elétrons (Na⁺ tem 10 elétrons); **ânion** ganhou elétrons (Cl⁻, de Z = 17, tem 18 elétrons).",
       "**Isótopos**: mesmo **Z** (mesmo elemento), A diferente: ¹²C, ¹³C e ¹⁴C; hidrogênio, deutério e trítio. **Isóbaros**: mesmo **A**. **Isótonos**: mesmo "
       "número de **nêutrons**.",
       "**Massa atômica** em unidades de massa atômica (u); **mol** = 6,02 × 10²³ entidades (constante de Avogadro); a **massa molar** em g/mol tem o mesmo "
       "valor numérico da massa atômica ou molecular."),

    h2("3. Distribuição eletrônica"),
    bl("Ordem de preenchimento (diagrama de **Linus Pauling**): **1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p 6s 4f 5d 6p 7s 5f 6d 7p**.",
       "Capacidade dos subníveis: **s = 2**, **p = 6**, **d = 10**, **f = 14**. Camadas K, L, M, N... comportam até 2, 8, 18, 32 elétrons.",
       "Ex.: ferro (Z = 26): 1s² 2s² 2p⁶ 3s² 3p⁶ **4s² 3d⁶**. Camada de valência (mais externa): 4s², com **2 elétrons**.",
       "Ex.: cloro (Z = 17): 1s² 2s² 2p⁶ 3s² 3p⁵ → **7 elétrons** na valência (família dos halogênios)."),

    h2("4. Tabela periódica e propriedades periódicas"),
    bl("Elementos em ordem crescente de **número atômico**, em **18 grupos** (colunas, ou famílias) e **7 períodos** (linhas).",
       "**Período** = número de **camadas** ocupadas. Nos elementos representativos, o **grupo** indica os **elétrons de valência**.",
       "**Metais** (a maioria): brilho, conduzem calor e eletricidade, maleáveis, tendem a **perder** elétrons. **Ametais**: tendem a **ganhar** elétrons. **Gases "
       "nobres** (grupo 18): estáveis, octeto completo. O **hidrogênio** não pertence a nenhuma família."),
    tb(["Grupo", "Família", "Grupo", "Família"], [0.12, 0.38, 0.12, 0.38], [
        ("1", "Metais **alcalinos** (Li, Na, K)", "15", "Família do nitrogênio"),
        ("2", "Metais **alcalinoterrosos** (Mg, Ca)", "16", "**Calcogênios** (O, S)"),
        ("3 a 12", "Metais de **transição** (Fe, Cu, Zn)", "17", "**Halogênios** (F, Cl, Br, I)"),
        ("13 e 14", "Famílias do boro e do carbono", "18", "**Gases nobres** (He, Ne, Ar)"),
    ]),
    tb(["Propriedade", "Na tabela, aumenta"], [0.4, 0.6], [
        ("**Raio atômico**", "Para **baixo** no grupo e para a **esquerda** no período (o césio é dos maiores)"),
        ("**Energia de ionização**", "Para **cima** e para a **direita** (maior nos gases nobres; o hélio tem a maior)"),
        ("**Eletronegatividade**", "Para **cima** e para a **direita**, sem os gases nobres (**flúor** é o mais eletronegativo)"),
        ("**Caráter metálico**", "Para **baixo** e para a **esquerda**"),
    ]),
    bl("Cátion é **menor** que o átomo de origem; ânion é **maior**."),

    h2("5. Radioatividade"),
    tb(["Emissão", "Natureza", "Efeito no núcleo", "Penetração"], [0.14, 0.3, 0.28, 0.28], [
        ("**Alfa (α)**", "2 prótons + 2 nêutrons (núcleo de hélio)", "**A − 4**; **Z − 2**", "**Baixa**: barrada por papel ou pela pele"),
        ("**Beta (β)**", "Elétron emitido pelo núcleo (nêutron → próton)", "A igual; **Z + 1**", "Média: barrada por alumínio ou madeira"),
        ("**Gama (γ)**", "Onda eletromagnética", "Não altera A nem Z", "**Alta**: exige chumbo ou concreto espesso"),
    ]),
    bl("**Meia-vida**: tempo para **metade** dos núcleos decair. Após n meias-vidas, resta m0/2ⁿ. Ex.: 80 g com meia-vida de 5 anos → em 20 anos (4 meias-vidas) "
       "restam **5 g**.",
       "**Fissão**: núcleo pesado (urânio-235) se divide, liberando muita energia e nêutrons (reação em cadeia): usinas nucleares e bomba atômica.",
       "**Fusão**: núcleos leves (hidrogênio) se unem; fonte de energia do **Sol** e das estrelas.",
       "**Proteção radiológica**: reduzir o **tempo** de exposição, aumentar a **distância** e usar **blindagem**. A radiação ionizante pode danificar o DNA "
       "(efeitos agudos e câncer). O acidente de **Goiânia (1987)** envolveu uma cápsula de **césio-137** de um aparelho de radioterapia abandonado."),

    h2("6. Como o Cebraspe cobra"),
    bl("A = Z + N; Z define o elemento.",
       "Isótopos: mesmo **Z**; isóbaros: mesmo **A**; isótonos: mesmo **N**.",
       "Cátion **perdeu** elétrons; ânion **ganhou**.",
       "Raio cresce para **baixo** e para a **esquerda**; eletronegatividade, para **cima** e para a **direita**.",
       "Alfa: A − 4, Z − 2; beta: Z + 1; gama: não muda.",
       "n meias-vidas: m0/2ⁿ."),
]

QUIZ = quiz([
    ("C", "O ozônio (O3) e o gás oxigênio (O2) são formas alotrópicas do elemento oxigênio.", "Alotropia."),
    ("E", "A água com sal totalmente dissolvido é uma mistura heterogênea.", "Uma fase: homogênea."),
    ("C", "A destilação fracionada é usada para separar líquidos miscíveis, como os componentes do petróleo.", "Diferentes pontos de ebulição."),
    ("E", "A filtração é o método adequado para separar o sal dissolvido na água.", "Evaporação ou destilação simples."),
    ("C", "No modelo de Rutherford, o átomo tem núcleo pequeno, denso e positivo, com grande espaço vazio na eletrosfera.", "Lâmina de ouro."),
    ("E", "O modelo de Thomson explicou a emissão de luz pelos elétrons ao saltarem entre níveis de energia.", "Isso é o modelo de Bohr."),
    ("C", "O átomo de sódio com Z = 11 e A = 23 tem 12 nêutrons.", "N = A − Z."),
    ("C", "O íon Na⁺ possui 10 elétrons.", "Perdeu um elétron."),
    ("E", "O íon cloreto (Cl⁻), do cloro com Z = 17, possui 16 elétrons.", "Ganhou um: 18 elétrons."),
    ("C", "Isótopos são átomos do mesmo elemento com números de massa diferentes.", "Mesmo Z."),
    ("E", "Isóbaros são átomos com o mesmo número de nêutrons.", "Mesmo número de massa; mesmo N são isótonos."),
    ("C", "A distribuição eletrônica do ferro (Z = 26) termina em 4s² 3d⁶.", "Pauling."),
    ("C", "O cloro possui 7 elétrons na camada de valência.", "3s² 3p⁵."),
    ("E", "Elementos de um mesmo período possuem o mesmo número de elétrons na camada de valência.", "Isso vale para o grupo; o período indica o número de camadas."),
    ("C", "Os halogênios pertencem ao grupo 17 da tabela periódica.", "F, Cl, Br, I."),
    ("E", "Na tabela periódica, o raio atômico aumenta de baixo para cima em um mesmo grupo.", "Aumenta de cima para baixo."),
    ("C", "O flúor é o elemento mais eletronegativo da tabela periódica.", "Topo direito."),
    ("C", "Na emissão de uma partícula alfa, o número de massa diminui 4 unidades e o número atômico diminui 2.", "Núcleo de hélio."),
    ("E", "A radiação gama é a de menor poder de penetração, sendo barrada por uma folha de papel.", "É a mais penetrante; o papel barra a alfa."),
    ("C", "Uma amostra de 80 g de um radioisótopo com meia-vida de 5 anos terá 5 g após 20 anos.", "80/2⁴."),
], 20)

SOURCES = ["FELTRE, R. Química, vol. 1. Moderna.", "USBERCO, J.; SALVADOR, E. Química. Saraiva.", "IUPAC. Tabela periódica dos elementos.", SRC_A]
