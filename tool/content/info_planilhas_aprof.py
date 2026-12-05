# -- coding: utf-8 --
"""Informática · Planilhas (Excel/Calc) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "INFO-05"

TAB = ("**Planilha de apoio**\n"
       "A1: Placa · B1: Infração · C1: Valor (R$)\n"
       "A2: ABC1D23 · B2: Velocidade · C2: 130,16\n"
       "A3: XYZ9K87 · B3: Celular · C3: 293,47\n"
       "A4: JKL4M56 · B4: Velocidade · C4: 195,23\n"
       "A5: QRS7T89 · B5: Cinto · C5: 195,23")

MATERIAL = material(
    "info-planilhas-02", "INFO", TOPIC, "aprofundado",
    "Planilhas eletrônicas (Excel e Calc)", "Informática · Pacotes de escritório",
    "informatica_planilhas_aprofundado", "Informatica_Planilhas_APROFUNDADO.pdf",
    "Informática  ·  Pacotes de escritório",
    ["Planilhas:", "Excel e Calc"],
    ["Células e referências, operadores, funções mais cobradas, erros, alça de preenchimento,",
     "recursos de dados e atalhos, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Estrutura", "pasta de trabalho, planilha, célula e intervalo"),
     ("02", "Fórmulas e referências", "operadores, precedência, relativa, absoluta e mista"),
     ("03", "Funções", "SOMA, MÉDIA, SE, CONT.SE, SOMASE, PROCV, PROCX e outras"),
     ("04", "Erros e preenchimento", "#DIV/0!, #REF!, #N/D; alça de preenchimento"),
     ("05", "Dados e gráficos", "classificar, filtrar, formatação condicional, validação, tabela dinâmica"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Planilhas eletrônicas (Microsoft Excel e LibreOffice Calc) — Informática",
    "Base: Suporte do Microsoft 365 (Excel) e Ajuda do LibreOffice Calc.", 150)

THEORY = [
    exam("Como estudar este material",
         "Planilhas são o assunto **mais cobrado** de pacote de escritório. O Cebraspe apresenta uma planilha pequena e pergunta o **resultado de uma "
         "fórmula** ou o que acontece ao **copiar** uma fórmula para outra célula. Faça as contas no papel e, se puder, confira no Excel ou no Calc."),

    h2("1. Estrutura"),
    bl("**Pasta de trabalho** (Excel, .xlsx) ou **documento de planilha** (Calc, .ods) é o arquivo; cada arquivo tem uma ou mais **planilhas** (abas).",
       "**Célula**: cruzamento de **coluna** (letras: A, B... Z, AA...) e **linha** (números). Endereço: **B3**.",
       "Limites atuais do Excel: **1.048.576 linhas** e **16.384 colunas** (até **XFD**). O Calc adotou os mesmos limites nas versões recentes.",
       "**Intervalo**: **A1:B5** (dois-pontos, “até”) abrange 10 células. **União**: **A1;B5** (ponto e vírgula, “e”) abrange só as duas células.",
       "No Excel e no Calc em português, os argumentos das funções são separados por **ponto e vírgula** (;) e o decimal é a **vírgula**.",
       "Toda fórmula começa com **=** (também aceitos + e - no início). Texto em fórmula fica entre **aspas**."),

    h2("2. Operadores e precedência"),
    tb(["Operador", "Função", "Exemplo"], [0.2, 0.42, 0.38], [
        ("**+ - * /**", "Soma, subtração, multiplicação, divisão", "=A1*2"),
        ("**^**", "Potenciação", "=2^3 → 8"),
        ("**%**", "Porcentagem", "=200*10% → 20"),
        ("**&**", "**Concatena** textos", "=\"PRF\"&\"-\"&\"2027\" → PRF-2027"),
        ("**= <> > < >= <=**", "Comparação (resultado VERDADEIRO ou FALSO)", "=A1<>B1"),
    ]),
    p("**Ordem de cálculo**: (1) parênteses; (2) negação (sinal de menos unário); (3) **porcentagem**; (4) **potenciação**; (5) multiplicação e divisão; "
      "(6) adição e subtração; (7) concatenação; (8) comparações. Operadores de mesmo nível, da esquerda para a direita."),
    trap("Pegadinha do sinal negativo",
         "No Excel, **=-2^2** resulta em **4**, porque a negação vem **antes** da potenciação: (-2)² = 4. Já **=0-2^2** resulta em -4. "
         "E **=2+3*4** resulta em 14, não em 20."),

    h2("3. Referências"),
    tb(["Tipo", "Forma", "Ao copiar a fórmula"], [0.18, 0.2, 0.62], [
        ("**Relativa**", "A1", "Linha e coluna se **ajustam** ao deslocamento"),
        ("**Absoluta**", "**$A$1**", "Nada muda: a referência fica **fixa**"),
        ("**Mista**", "**$A1** ou **A$1**", "Fixa só o que tem o **$** (coluna ou linha)"),
    ]),
    p("Exemplo: em **C1** está **=A1+$B$1**. Copiada para **D3** (uma coluna à direita e duas linhas abaixo), vira **=B3+$B$1**. A parte relativa andou; "
      "a absoluta, não. A tecla **F4** (Excel) alterna entre os tipos de referência; no Calc, **Shift + F4**."),
    bl("**Recortar e colar** (Ctrl + X) uma fórmula **não** ajusta suas referências: ela é movida intacta.",
       "Referência a **outra planilha**: Excel **=Plan2!A1** (ponto de exclamação); Calc **=Planilha2.A1** ou **=$Planilha2.A1** (ponto).",
       "Referência a **outro arquivo**: Excel **=[Vendas.xlsx]Plan1!A1**."),

    h2("4. Funções mais cobradas"),
    tb(["Função", "O que retorna"], [0.3, 0.7], [
        ("**SOMA**(A1:A5)", "Soma dos valores"),
        ("**MÉDIA**(A1:A5)", "Média aritmética dos **números** (ignora células vazias e textos)"),
        ("**MÁXIMO** / **MÍNIMO**", "Maior / menor valor"),
        ("**MAIOR**(int; k) / **MENOR**(int; k)", "O **k-ésimo** maior / menor valor"),
        ("**MED** / **MODO**", "Mediana / valor mais frequente"),
        ("**CONT.NÚM**", "Quantas células contêm **números**"),
        ("**CONT.VALORES**", "Quantas células **não estão vazias** (números, textos, erros)"),
        ("**CONTAR.VAZIO**", "Quantas células estão vazias"),
        ("**CONT.SE**(int; critério)", "Quantas células atendem ao critério: =CONT.SE(B2:B5;\"Velocidade\")"),
        ("**SOMASE**(int; critério; [int_soma])", "Soma os valores que atendem ao critério"),
        ("**CONT.SES**, **SOMASES**, **MÉDIASE**", "Versões com um ou mais critérios / média condicional"),
        ("**SE**(teste; se_verdadeiro; se_falso)", "Retorna um valor conforme o teste: =SE(C2>150;\"Alta\";\"Baixa\")"),
        ("**E** / **OU** / **NÃO**", "Testes lógicos combinados (E exige todos; OU basta um)"),
        ("**SEERRO**(valor; se_erro)", "Substitui um erro por outro resultado"),
        ("**PROCV**(valor; tabela; coluna; [0 ou FALSO])", "Busca o valor na **primeira coluna** da tabela e retorna a coluna indicada; com 0/FALSO, "
         "busca **exata**"),
        ("**PROCH**", "Igual ao PROCV, mas busca na **primeira linha**"),
        ("**PROCX**", "Busca em qualquer direção e por padrão exata (Excel 2021 e 365; Calc 24.8 ou superior)"),
        ("**ÍNDICE** e **CORRESP**", "Combinação clássica de busca: CORRESP acha a posição; ÍNDICE retorna o valor da posição"),
        ("**ARRED**(núm; casas)", "Arredonda: =ARRED(2,567;1) → 2,6. **TRUNCAR** corta sem arredondar; **INT** arredonda para baixo"),
        ("**HOJE**() / **AGORA**()", "Data atual / data e hora atuais"),
        ("**CONCAT** / **CONCATENAR**", "Junta textos (como o &)"),
        ("**ESQUERDA**, **DIREITA**, **EXT.TEXTO**, **NÚM.CARACT**", "Extraem partes do texto / contam caracteres"),
        ("**MAIÚSCULA**, **MINÚSCULA**, **ARRUMAR**", "Alteram caixa / removem espaços extras"),
    ]),
    nt("No LibreOffice Calc em português, as funções têm, em geral, os mesmos nomes e a mesma sintaxe do Excel (SOMA, MÉDIA, SE, CONT.SE, PROCV). "
       "As bancas costumam usar a nomenclatura do Excel."),

    h2("5. Erros"),
    tb(["Erro", "Causa"], [0.18, 0.82], [
        ("**#DIV/0!**", "Divisão por **zero** ou por célula vazia"),
        ("**#N/D**", "Valor **não disponível**: o PROCV não encontrou o valor buscado"),
        ("**#NOME?**", "Nome de função ou de intervalo **não reconhecido** (função digitada errada, texto sem aspas)"),
        ("**#REF!**", "Referência **inválida**: a célula referida foi excluída"),
        ("**#VALOR!**", "Tipo de dado errado: somar texto com número usando o operador +"),
        ("**#NÚM!**", "Número inválido (raiz de negativo, resultado grande demais)"),
        ("**#NULO!**", "Interseção vazia entre intervalos"),
        ("**######**", "Não é erro de fórmula: a **coluna é estreita** demais para o número (ou a data é negativa)"),
    ]),
    p("Referência **circular**: a fórmula depende do próprio resultado (em A1, =A1+1). O programa avisa e, em regra, não calcula."),

    h2("6. Alça de preenchimento e formatos"),
    bl("A **alça de preenchimento** (canto inferior direito da célula) copia o conteúdo ou **continua sequências**: 1 e 2 selecionados viram 3, 4, 5; "
       "**Jan** vira Fev, Mar; **segunda** vira terça; **Item 1** vira Item 2.",
       "Um **único número** arrastado é **copiado** no Excel (1, 1, 1); com **Ctrl**, vira sequência. No Calc, um número arrastado sozinho já vira "
       "sequência (1, 2, 3), e o Ctrl faz copiar.",
       "Arrastar uma **fórmula** ajusta as referências relativas em cada célula.",
       "**Formato** não muda o valor: 0,256 formatado como porcentagem com zero casas aparece **26%**, mas o valor guardado continua 0,256.",
       "Datas são **números de série** (dias contados a partir de 1900, no Excel): por isso dá para subtrair datas."),

    h2("7. Dados, gráficos e atalhos"),
    bl("**Classificar** (ordem crescente ou decrescente, por um ou mais níveis) e **Filtro** (AutoFiltro: oculta as linhas que não atendem ao critério, "
       "**sem apagá-las**).",
       "**Formatação condicional**: muda a aparência da célula conforme o valor (cores, barras de dados, ícones).",
       "**Validação de dados**: restringe o que pode ser digitado (lista suspensa, intervalo de números, datas).",
       "**Congelar painéis**: mantém linhas ou colunas visíveis ao rolar.",
       "**Tabela dinâmica**: resume grandes volumes de dados (somas, contagens, médias) por categorias, sem fórmulas.",
       "**Gráficos**: coluna, barra, linha (tendência no tempo), pizza (partes de um todo), dispersão.",
       "**Mesclar e centralizar** células une várias células em uma; só o conteúdo da **superior esquerda** é mantido.",
       "Atalhos: **F2** edita a célula; **Ctrl + ;** insere a data atual (Excel); **Ctrl + Home** vai para A1; **Ctrl + setas** saltam até o fim dos "
       "dados; **Alt + =** insere AutoSoma (Excel); **Ctrl + Page Down** troca de planilha."),

    h2("8. Como o Cebraspe cobra"),
    bl("Resultado de fórmulas com precedência e funções sobre uma planilha dada.",
       "Cópia de fórmula com referências relativas, absolutas e mistas.",
       "Diferença entre CONT.NÚM e CONT.VALORES; entre MÉDIA e MED.",
       "Significado de cada erro (#DIV/0!, #REF!, #N/D, ######).",
       "Separadores: dois-pontos (intervalo) e ponto e vírgula (argumentos e união)."),
]

QUIZ = quiz([
    ("C", "No Excel, a fórmula =2+3*4 retorna 14.", "Multiplicação antes da soma."),
    ("E", "O intervalo A1:B3 abrange apenas as células A1 e B3.", "Abrange 6 células; A1;B3 seria só as duas."),
    ("C", "Se a célula C1 contém =A1+$B$1 e for copiada para C2, a fórmula em C2 será =A2+$B$1.", "Só a parte relativa se ajusta."),
    ("E", "Na referência mista A$1, a coluna permanece fixa quando a fórmula é copiada.", "Fixa a linha; a coluna é relativa."),
    ("C", "O erro #DIV/0! indica divisão por zero ou por célula vazia.", "Clássico."),
    ("E", "O erro #REF! ocorre quando o nome de uma função é digitado incorretamente.", "Isso é #NOME?; #REF! é referência inválida."),
    ("C", "A função CONT.VALORES conta as células não vazias de um intervalo, inclusive as que contêm texto.", "CONT.NÚM conta só números."),
    ("E", "A exibição de ###### em uma célula indica erro de sintaxe na fórmula.", "Coluna estreita demais."),
    ("C", "O operador & concatena textos no Excel e no Calc.", "Equivale a CONCAT."),
    ("E", "O AutoFiltro exclui definitivamente as linhas que não atendem ao critério escolhido.", "Apenas as oculta."),
    ("C", "Considerando a planilha de apoio, a fórmula =SOMASE(B2:B5;\"Velocidade\";C2:C5) retorna 325,39.", "130,16 + 195,23 = 325,39.", TAB),
    ("E", "Considerando a planilha de apoio, a fórmula =CONT.SE(C2:C5;195,23) retorna 1.", "Há dois valores 195,23 (C4 e C5): retorna 2."),
    ("C", "Considerando a planilha de apoio, a fórmula =SE(C3>200;\"Alta\";\"Baixa\") retorna Alta.", "293,47 > 200."),
    ("E", "Considerando a planilha de apoio, a fórmula =MÁXIMO(C2:C5)-MÍNIMO(C2:C5) retorna 65,07.", "293,47 - 130,16 = 163,31."),
    ("C", "Considerando a planilha de apoio, =PROCV(\"XYZ9K87\";A2:C5;3;0) retorna 293,47.", "Busca exata na 1ª coluna; 3ª coluna."),
    ("C", "Considerando a planilha de apoio, a fórmula =CONT.NÚM(A1:C5) retorna 4.", "Só C2 a C5 são números."),
    ("E", "Considerando a planilha de apoio, se a fórmula =PROCV(\"AAA0000\";A2:C5;2;0) for digitada, o resultado será 0.",
     "O valor não existe: retorna #N/D."),
    ("C", "Considerando a planilha de apoio, a fórmula =MAIOR(C2:C5;2) retorna 195,23.", "Ordem: 293,47; 195,23; 195,23; 130,16."),
    ("E", "Considerando a planilha de apoio, =MÉDIA(C2:C5) resulta em valor superior a 220.", "Soma 814,09 ÷ 4 = 203,52."),
    ("E", "Considerando a planilha de apoio, a fórmula =MED(C2:C5) retorna 162,70.", "Ordenados, os centrais são 195,23 e 195,23: mediana 195,23."),
], 20)

SOURCES = ["Suporte do Microsoft 365: operadores de cálculo e precedência, referências, funções e mensagens de erro do Excel; Ajuda do LibreOffice Calc.",
           SRC_A]
