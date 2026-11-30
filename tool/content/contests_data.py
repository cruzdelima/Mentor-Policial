# -*- coding: utf-8 -*-
"""Concursos com edital publicado (modo pós-edital) que já vêm embutidos no app.

Formato igual ao do editor do app (catálogo extra): cada matéria tem peso (1 a 3),
número de questões e a lista de assuntos NA ORDEM DO EDITAL. Um assunto pode ser
'LP-05' (reaproveita o assunto do ciclo básico, com PDFs e progresso) ou
(nome, tamanho P/M/G) para um assunto exclusivo do edital.

Fonte do CFO CBMPE 2026: Edital nº 002/2026 (Portaria Conjunta SAD/SDS nº 300,
DOE-PE de 29/09/2026), Instituto AOCP — Anexo II, cargo 401.
Fonte do CFO PMPE 2026: Edital nº 001/2026 (Portaria Conjunta SAD/SDS nº 299,
DOE-PE de 29/09/2026), Instituto AOCP — Tabela 10.2 e Anexo II, cargo 401 (2º Tenente QOPM).
"""

CBMPE26_TEN = {
    'id': 'CBMPE26_TEN',
    'career': 'BM',
    'base': 'BM_CFO',
    'name': 'CFO CBMPE 2026 — 2º Tenente (QOC)',
    'orgao': 'Corpo de Bombeiros Militar de Pernambuco',
    'uf': 'PE',
    'banca': 'Instituto AOCP',
    'examDate': '2027-02-28',
    'editalUrl': 'https://www.institutoaocp.org.br/',
    'vagas': '60',
    'status': 'aberto',
    'notes': ('Prova objetiva com 70 questões de 5 alternativas (Bloco I: 20, Bloco II: 20, Bloco III: 30) e redação '
              'de 15 a 20 linhas (30 pontos, mínimo 9). Exige 30% de cada bloco e do total, sem zerar disciplina. '
              'Requisitos: nível superior em qualquer área, CNH B, 18 a 30 anos. Confira sempre o edital e as retificações.'),
    'subjects': [
        {'id': 'LP', 'weight': 3, 'questions': 5, 'topics': [
            'LP-05', 'LP-15', 'LP-21', 'LP-22',
            'LP-01', 'LP-02', 'LP-03', 'LP-06', 'LP-07', 'LP-13', 'LP-08', 'LP-09', 'LP-10',
            'LP-23', 'LP-16', 'LP-14', 'LP-11', 'LP-12', 'LP-04', 'LP-18', 'LP-19',
            'LP-24']},
        {'id': 'LE', 'weight': 2, 'questions': 5, 'topics': ['LE-01', 'LE-02', 'LE-03', 'LE-04', 'LE-05', 'LE-06', 'LE-07']},
        {'id': 'INFO', 'weight': 2, 'questions': 5, 'topics': [
            'INFO-06', 'INFO-07', 'INFO-10', 'INFO-11', 'INFO-12', 'INFO-13', 'INFO-02',
            ('Windows 11: Prompt de Comando', 'P'), 'INFO-04', 'INFO-05', ('Apresentações (PowerPoint e Impress)', 'P')]},
        {'id': 'EST', 'weight': 2, 'questions': 5, 'topics': [
            'EST-01', 'EST-08', 'EST-06', 'EST-02', 'EST-03', 'EST-04', ('Testes de hipóteses e análise de variância', 'M'), 'EST-07']},
        {'id': 'RLM', 'weight': 2, 'questions': 5, 'topics': [
            'RLM-08', 'RLM-09', 'RLM-10', 'RLM-14', 'RLM-11', 'RLM-12', 'RLM-13',
            ('Equações, inequações e trigonometria', 'M'), ('Geometria analítica: plano cartesiano, retas e circunferências', 'M')]},
        {'id': 'FIS', 'weight': 2, 'questions': 5, 'topics': [
            ('Grandezas físicas, ordem de grandeza e vetores', 'P'), 'FIS-01', 'FIS-03', 'FIS-04', 'FIS-05',
            ('Gravitação e mecânica celeste', 'M'), 'FIS-08', ('Magnetismo e eletromagnetismo', 'M'),
            ('Ondas, óptica e radiação', 'M'), 'FIS-07', ('Termodinâmica', 'M')]},
        {'id': 'QUI', 'weight': 2, 'questions': 5, 'topics': [
            'QUI-01', 'QUI-02', 'QUI-03', 'QUI-04', 'QUI-05', ('Cinética e equilíbrio químico', 'M'),
            ('Oxirredução e eletroquímica', 'M'), 'QUI-06', ('Química aplicada: petróleo, polímeros e siderurgia', 'P'),
            ('Aspectos químicos do fogo e da combustão', 'M'), ('Produtos químicos perigosos', 'P'), ('Química da água', 'P')]},
        {'id': 'BIO', 'weight': 2, 'questions': 5, 'topics': [
            'BIO-02', 'BIO-01', 'BIO-04', ('Biotecnologia', 'P'), ('Evolução e classificação dos seres vivos', 'M'),
            'BIO-06', ('Ecologia e ciências ambientais', 'G'), ('Saúde e qualidade de vida das populações humanas', 'M')]},
        {'id': 'DC', 'weight': 3, 'questions': 8, 'topics': [
            ('Teoria da Constituição: conceito, classificação e estrutura', 'P'), ('Poder constituinte e mutação constitucional', 'P'),
            ('Eficácia e aplicabilidade das normas constitucionais', 'P'), ('Controle de constitucionalidade', 'G'),
            'DC-01', 'DC-02', 'DC-03', 'DC-04', 'DC-05', 'DC-06', 'DC-07', 'DC-08', 'DC-09', 'DC-10', 'DC-11',
            'DC-12', 'DC-13', ('Ordem social', 'M'), ('Constituição do Estado de Pernambuco', 'M'),
            ('ECA, Estatuto da Juventude e Lei Maria da Penha', 'M')]},
        {'id': 'DA', 'weight': 2, 'questions': 7, 'topics': [
            'DA-01', 'DA-02', 'DA-03', 'DA-04', 'DA-06', 'DA-07', 'DA-08', 'DA-09', 'DA-10']},
        {'id': 'INST', 'weight': 3, 'questions': 10, 'topics': [
            ('Código Disciplinar dos Militares de PE (Lei 11.817/00) e regulamento (Decreto 50.014/20)', 'G'),
            ('Estatuto dos Militares de PE (Lei 6.783/74)', 'G'), ('Organização Básica do CBMPE (Lei 15.187/13)', 'M'), 'INST-02']},
        {'id': 'DPM', 'weight': 2, 'questions': 5, 'topics': [
            'DPM-01', 'DPM-02', 'DPM-03', 'DPM-04', 'DPM-05', 'DPM-06', 'DPM-07', 'DPM-08', 'DPM-09', 'DPM-10',
            'DPM-11', 'DPM-12', 'DPM-13']},
    ],
}

PMPE26_TEN = {
    'id': 'PMPE26_TEN',
    'career': 'PM',
    'base': 'PM_CFO',
    'name': 'CFO PMPE 2026 — 2º Tenente (QOPM)',
    'orgao': 'Polícia Militar de Pernambuco',
    'uf': 'PE',
    'banca': 'Instituto AOCP',
    'examDate': '2027-02-21',
    'editalUrl': 'https://www.institutoaocp.org.br/',
    'vagas': '40',
    'status': 'aberto',
    'notes': ('Prova objetiva com 70 questões de 5 alternativas (Bloco I: 30, Bloco II: 20, Bloco III: 20) e redação '
              '(30 pontos). Exige 30% de cada bloco e do total, sem zerar disciplina. A legislação penal especial (abuso de '
              'autoridade, drogas, Maria da Penha, crime organizado etc.) é cobrada dentro de Direito Penal e Processual Penal. '
              'Requisitos: curso superior em Direito (na matrícula do CFO), CNH B, 18 a 30 anos, altura mínima de 1,65 m (homens) '
              'e 1,60 m (mulheres). Confira sempre o edital e as retificações.'),
    'subjects': [
        # Bloco I
        {'id': 'LP', 'weight': 3, 'questions': 10, 'topics': [
            'LP-05', 'LP-15', 'LP-21', 'LP-22', 'LP-01', 'LP-02', 'LP-03', 'LP-06', 'LP-07', 'LP-13',
            'LP-08', 'LP-09', 'LP-10', 'LP-23', 'LP-16', 'LP-14', 'LP-11', 'LP-12', 'LP-04', 'LP-18', 'LP-19', 'LP-24']},
        {'id': 'LE', 'weight': 2, 'questions': 5, 'topics': ['LE-01', 'LE-02', 'LE-03', 'LE-04', 'LE-05', 'LE-06', 'LE-07']},
        {'id': 'RLM', 'weight': 2, 'questions': 5, 'topics': [
            'RLM-01', 'RLM-02', 'RLM-06', 'RLM-05', 'RLM-03', 'RLM-04', 'RLM-07', 'RLM-11', 'RLM-12']},
        {'id': 'EST', 'weight': 2, 'questions': 5, 'topics': [
            'EST-01', 'EST-02', 'EST-06', 'EST-03', 'EST-04', ('Testes de hipóteses: teste t, teste F e análise da variância', 'M'), 'EST-07']},
        {'id': 'INFO', 'weight': 2, 'questions': 5, 'topics': [
            'INFO-06', 'INFO-07', 'INFO-10', 'INFO-11', 'INFO-12', 'INFO-14', 'INFO-13', 'INFO-01', 'INFO-02',
            ('Windows 11: Prompt de Comando', 'P'), 'INFO-04', 'INFO-05', ('Apresentações (PowerPoint e Impress)', 'P')]},
        # Bloco II
        {'id': 'DC', 'weight': 2, 'questions': 5, 'topics': [
            ('Teoria da Constituição: conceito, classificação e estrutura', 'P'), ('Poder constituinte e mutação constitucional', 'P'),
            ('Eficácia e aplicabilidade das normas constitucionais', 'P'), ('Controle de constitucionalidade', 'G'),
            'DC-02', 'DC-03', 'DC-04', 'DC-05', 'DC-06', 'DC-01', 'DC-07', 'DC-08', 'DC-09', 'DC-10', 'DC-11', 'DC-12', 'DC-13',
            ('Ordem social', 'M'), ('Constituição do Estado de Pernambuco', 'M')]},
        {'id': 'DA', 'weight': 2, 'questions': 5, 'topics': [
            'DA-01', 'DA-02', 'DA-06', 'DA-03', 'DA-07', 'DA-10', 'DA-09', 'DA-13',
            ('Processo administrativo estadual (Lei 11.781/2000)', 'M'), 'DA-11', 'DA-04',
            ('Estatuto dos Servidores Públicos de Pernambuco (Lei 6.123/1968)', 'G'),
            ('Estatuto dos Policiais Militares de Pernambuco (Lei 6.783/1974)', 'G'),
            ('Lei de Acesso à Informação e LGPD', 'M'), 'DA-08', ('Intervenção do Estado na propriedade', 'M')]},
        {'id': 'DP', 'weight': 2, 'questions': 5, 'topics': [
            'DP-02', 'DP-03', 'DP-06', 'DP-04', 'DP-05', 'DP-07', 'DP-08', 'DP-09',
            'DP-10', 'DP-11', 'DP-12', 'DP-13', 'DP-14', 'DP-01']},
        {'id': 'DPP', 'weight': 2, 'questions': 5, 'topics': [
            'DPP-01', 'DPP-02', 'DPP-09', 'DPP-03', 'DPP-10', 'DPP-04', 'DPP-05', 'DPP-06', 'DPP-07', 'DPP-08',
            ('Questões e processos incidentes', 'P'), ('Medidas assecuratórias', 'P'), ('Sujeitos do processo e comunicação dos atos', 'P'),
            ('Procedimentos ordinário, sumário e sumaríssimo', 'M'), ('Nulidades', 'M'),
            ('Sentença, recursos e ações autônomas de impugnação', 'G')]},
        # Legislação especial do programa de Direito Penal e Processual Penal (sem questões próprias)
        {'id': 'LPE', 'weight': 1, 'questions': 0, 'topics': [
            'LPE-05', ('Racismo e injúria racial (Lei 7.716/1989)', 'P'), 'LPE-03', ('Crimes de trânsito (Lei 9.503/1997)', 'M'),
            'LPE-04', 'LPE-12', 'LPE-02', 'LPE-07', 'LPE-01', ('Lei Henry Borel (Lei 14.344/2022)', 'P'),
            ('Marco Legal do Combate ao Crime Organizado (Lei 15.358/2026)', 'M'), 'LPE-06', 'LPE-09', 'LPE-08']},
        # Bloco III
        {'id': 'DH', 'weight': 3, 'questions': 10, 'topics': [
            'DH-03', ('Declaração sobre a eliminação da intolerância religiosa (ONU, 1981)', 'P'), 'DH-07',
            ('Convenção sobre os Direitos da Criança (Decreto 99.710/1990)', 'P'),
            ('ECA, Estatuto da Juventude e Lei Maria da Penha', 'G'), 'DH-04',
            ('Estatuto da Pessoa Idosa (Lei 10.741/2003)', 'M'), 'DH-06',
            ('Pessoa com deficiência: convenções e Estatuto (Lei 13.146/2015)', 'M'),
            ('Pacto Internacional sobre Direitos Civis e Políticos', 'P'), 'DH-02',
            ('Lei Orgânica Nacional das PMs e CBMs (Lei 14.751/2023)', 'M'), 'DH-08']},
        {'id': 'DPM', 'weight': 2, 'questions': 5, 'topics': [
            'DPM-01', 'DPM-02', 'DPM-03', 'DPM-04', 'DPM-05', 'DPM-06', 'DPM-07',
            'DPM-08', 'DPM-09', 'DPM-10', 'DPM-11', 'DPM-12', 'DPM-13']},
        {'id': 'DPPM', 'weight': 2, 'questions': 5, 'topics': [
            'DPPM-03', 'DPPM-01', 'DPPM-02', ('Questões prejudiciais e incidentes no CPPM', 'P'), 'DPPM-04',
            ('Citação, intimação e atos probatórios no CPPM', 'M'), ('Processo ordinário no CPPM', 'M'), 'DPPM-05']},
    ],
}

CONTESTS = [CBMPE26_TEN, PMPE26_TEN]


def to_json(c):
    out = dict(c)
    out['subjects'] = []
    for s in c['subjects']:
        topics = [{'ref': t} if isinstance(t, str) else {'name': t[0], 'size': t[1]} for t in s['topics']]
        out['subjects'].append({'id': s['id'], 'weight': s['weight'], 'questions': s['questions'], 'topics': topics})
    return out
