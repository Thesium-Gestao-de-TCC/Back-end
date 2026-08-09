# -*- coding: utf-8 -*-
"""
Gera o TCC completo (rascunho acadêmico longo) do Thesium em DOCX.
Stack real: Angular, .NET 8 C#, SQL Server, MediatR, JWT, OpenAI opcional + heurística.
"""
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


OUT = Path(__file__).resolve().parent / "Thesium_TCC_Completo.docx"


def set_run_font(run, size=12, bold=False, italic=False):
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic


def add_heading_custom(doc, text, level=1):
    p = doc.add_heading(text, level=level)
    for run in p.runs:
        set_run_font(run, size=14 if level == 1 else 12, bold=True)
    return p


def add_para(
    doc,
    text,
    *,
    first_indent=True,
    bold=False,
    italic=False,
    align="justify",
    space_after=8,
    size=12,
):
    p = doc.add_paragraph()
    if align == "justify":
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    elif align == "center":
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "right":
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    elif align == "left":
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(space_after)
    if first_indent:
        pf.first_line_indent = Cm(1.25)
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold, italic=italic)
    return p


def add_bullet(doc, text, *, bold=False, italic=False):
    p = doc.add_paragraph(style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(4)
    run = p.add_run(text)
    set_run_font(run, bold=bold, italic=italic)
    return p


def add_ref(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_after = Pt(8)
    pf.left_indent = Cm(1.25)
    pf.first_line_indent = Cm(-1.25)
    run = p.add_run(text)
    set_run_font(run, size=11)
    return p


def page_break(doc):
    doc.add_page_break()


def add_caption(doc, text):
    return add_para(doc, text, first_indent=False, align="center", italic=True, space_after=10, size=11)


def add_table(doc, headers, rows, col_widths=None):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ""
        p = hdr[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        set_run_font(run, size=10, bold=True)
    for r_idx, row in enumerate(rows):
        cells = table.rows[r_idx + 1].cells
        for c_idx, val in enumerate(row):
            cells[c_idx].text = ""
            p = cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = p.add_run(str(val))
            set_run_font(run, size=10)
    if col_widths:
        for row in table.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = Cm(w)
    return table


def add_toc_line(doc, title, page="..."):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(2)
    tab_stops = pf.tab_stops
    tab_stops.add_tab_stop(Cm(14), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    run = p.add_run(f"{title}\t{page}")
    set_run_font(run, size=12)
    return p


def add_ascii(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_before = Pt(6)
    pf.space_after = Pt(6)
    pf.left_indent = Cm(0.5)
    run = p.add_run(text)
    set_run_font(run, size=9)
    run.font.name = "Courier New"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Courier New")
    return p


def generate():
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Cm(3)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(3)
    section.right_margin = Cm(2)

    # =========================================================================
    # PRÉ-TEXTUAIS
    # =========================================================================

    # ---- CAPA ----
    for _ in range(2):
        doc.add_paragraph()
    add_para(doc, "[NOME DA INSTITUIÇÃO DE ENSINO]", first_indent=False, align="center", bold=True)
    add_para(doc, "[FACULDADE / CENTRO / DEPARTAMENTO]", first_indent=False, align="center")
    add_para(doc, "[CURSO DE GRADUAÇÃO]", first_indent=False, align="center")
    for _ in range(4):
        doc.add_paragraph()
    add_para(doc, "[NOME COMPLETO DO(S) AUTOR(ES)]", first_indent=False, align="center", bold=True)
    for _ in range(4):
        doc.add_paragraph()
    add_para(
        doc,
        "THESIUM: plataforma de gestão acadêmica de Trabalho de Conclusão de Curso "
        "com matching assistido por Inteligência Artificial Generativa entre projetos "
        "acadêmicos e professores orientadores",
        first_indent=False,
        align="center",
        bold=True,
    )
    for _ in range(5):
        doc.add_paragraph()
    add_para(doc, "[CIDADE] – [UF]", first_indent=False, align="center")
    add_para(doc, "2026", first_indent=False, align="center")
    page_break(doc)

    # ---- FOLHA DE ROSTO ----
    add_para(doc, "[NOME COMPLETO DO(S) AUTOR(ES)]", first_indent=False, align="center", bold=True)
    for _ in range(3):
        doc.add_paragraph()
    add_para(
        doc,
        "THESIUM: plataforma de gestão acadêmica de Trabalho de Conclusão de Curso "
        "com matching assistido por Inteligência Artificial Generativa entre projetos "
        "acadêmicos e professores orientadores",
        first_indent=False,
        align="center",
        bold=True,
    )
    for _ in range(2):
        doc.add_paragraph()
    add_para(
        doc,
        "Trabalho de Conclusão de Curso apresentado ao [CURSO] da [INSTITUIÇÃO] "
        "como requisito parcial para obtenção do título de [GRAU / HABILITAÇÃO].",
        first_indent=False,
        align="justify",
    )
    for _ in range(2):
        doc.add_paragraph()
    add_para(doc, "Orientador(a): [NOME DO ORIENTADOR(A)]", first_indent=False, align="left")
    add_para(doc, "Coorientador(a): [NOME DO COORIENTADOR(A) — se houver]", first_indent=False, align="left")
    for _ in range(4):
        doc.add_paragraph()
    add_para(doc, "[CIDADE] – [UF]", first_indent=False, align="center")
    add_para(doc, "2026", first_indent=False, align="center")
    page_break(doc)

    # ---- RESUMO ----
    add_heading_custom(doc, "Resumo", 1)
    add_para(
        doc,
        "A alocação de professores orientadores a Trabalhos de Conclusão de Curso (TCC) "
        "constitui uma etapa crítica e recorrente na gestão acadêmica do ensino superior. "
        "Quando o alinhamento entre a temática do projeto e a expertise docente é frágil, "
        "observam-se impactos negativos sobre a qualidade da supervisão, o tempo de "
        "conclusão e a satisfação de estudantes e professores. Em muitas instituições, "
        "esse processo permanece majoritariamente manual, apoiado na memória institucional "
        "do coordenador e em correspondências superficiais por palavras-chave, com baixa "
        "transparência e limitada capacidade de escala.",
    )
    add_para(
        doc,
        "Este trabalho apresenta o Thesium, uma plataforma web de gestão do ciclo de vida "
        "do TCC que integra cadastro de usuários, formação de grupos, convites, propostas "
        "formais, documentos, notificações e um motor de matching assistido por "
        "Inteligência Artificial Generativa. O sistema produz um ranking ponderado de "
        "professores elegíveis a partir de critérios de temática (40%), tecnologias (25%), "
        "área (15%), experiência (10%), disponibilidade (5%) e balanceamento de carga (5%), "
        "com justificativas textuais geradas por modelo de linguagem ou, na ausência de "
        "chave de API, por heurística local equivalente. A decisão final permanece sob "
        "responsabilidade do coordenador (human-in-the-loop).",
    )
    add_para(
        doc,
        "A arquitetura implementada utiliza Angular no front-end, ASP.NET Core 8 com C# "
        "no back-end (Clean Architecture, MediatR/CQRS, Entity Framework Core), SQL Server "
        "como banco relacional e autenticação JWT. A hipótese de pesquisa afirma que a "
        "combinação de técnicas de IA Generativa e representação semântica de textos "
        "aumenta a aderência entre projetos e orientadores em comparação a métodos "
        "tradicionais. A experimentação comparativa (processo tradicional, matching por "
        "palavras-chave e Thesium) está planejada; os resultados quantitativos serão "
        "preenchidos após a execução dos experimentos.",
    )
    add_para(
        doc,
        "Palavras-chave: Trabalho de Conclusão de Curso; sistemas de recomendação; "
        "matching estudante–orientador; Inteligência Artificial Generativa; embeddings; "
        "Processamento de Linguagem Natural; gestão acadêmica; apoio à decisão.",
        first_indent=False,
        italic=True,
    )
    page_break(doc)

    # ---- ABSTRACT ----
    add_heading_custom(doc, "Abstract", 1)
    add_para(
        doc,
        "Assigning thesis supervisors is a recurring and critical decision in higher "
        "education. Weak alignment between a project topic and faculty expertise tends to "
        "degrade supervision quality, delay completion, and reduce satisfaction among "
        "students and professors. In many institutions the process remains largely manual, "
        "dependent on coordinators’ institutional memory and on shallow keyword matching, "
        "with limited transparency and scalability.",
    )
    add_para(
        doc,
        "This work presents Thesium, a web platform for managing the undergraduate thesis "
        "lifecycle. It integrates user registration, group formation, invites, formal "
        "proposals, documents, notifications, and a Generative AI–assisted matching engine. "
        "The system produces a weighted ranking of eligible supervisors using thematic "
        "fit (40%), technologies (25%), research area (15%), experience (10%), availability "
        "(5%), and load balancing (5%), with textual justifications from a language model "
        "or, without an API key, from an equivalent local heuristic. Final decisions remain "
        "with the coordinator (human-in-the-loop).",
    )
    add_para(
        doc,
        "The implemented architecture uses Angular on the front end, ASP.NET Core 8 with C# "
        "on the back end (Clean Architecture, MediatR/CQRS, Entity Framework Core), SQL Server "
        "as the relational store, and JWT authentication. The research hypothesis states that "
        "combining Generative AI techniques with semantic text representation increases "
        "adherence between projects and supervisors compared with traditional methods. "
        "Comparative experiments (traditional process, keyword matching, and Thesium) are "
        "planned; quantitative results will be filled after execution.",
    )
    add_para(
        doc,
        "Keywords: undergraduate thesis; recommender systems; student–supervisor matching; "
        "Generative Artificial Intelligence; embeddings; Natural Language Processing; "
        "academic management; decision support.",
        first_indent=False,
        italic=True,
    )
    page_break(doc)

    # ---- LISTA DE FIGURAS ----
    add_heading_custom(doc, "Lista de Figuras", 1)
    add_para(doc, "Figura 1 – Arquitetura em camadas do Thesium ................................. [a preencher]", first_indent=False)
    add_para(doc, "Figura 2 – Diagrama conceitual de entidades do banco de dados ................. [a preencher]", first_indent=False)
    add_para(doc, "Figura 3 – Fluxo do estudante (grupo, proposta e acompanhamento) .............. [a preencher]", first_indent=False)
    add_para(doc, "Figura 4 – Fluxo do coordenador (geração de match, ranking e decisão) ......... [a preencher]", first_indent=False)
    add_para(doc, "Figura 5 – Pipeline do modelo de semantic matching do Thesium ................. [a preencher]", first_indent=False)
    add_para(doc, "Figura 6 – Telas principais do front-end Angular .............................. [a preencher]", first_indent=False)
    page_break(doc)

    # ---- LISTA DE TABELAS ----
    add_heading_custom(doc, "Lista de Tabelas", 1)
    add_para(doc, "Tabela 1 – Comparação de trabalhos relacionados .............................. [a preencher]", first_indent=False)
    add_para(doc, "Tabela 2 – Requisitos funcionais principais .................................. [a preencher]", first_indent=False)
    add_para(doc, "Tabela 3 – Requisitos não funcionais ......................................... [a preencher]", first_indent=False)
    add_para(doc, "Tabela 4 – Pesos do score de matching ........................................ [a preencher]", first_indent=False)
    add_para(doc, "Tabela 5 – Comparação experimental (tradicional × palavras-chave × Thesium) .. [a preencher]", first_indent=False)
    add_para(doc, "Tabela 6 – Resultados do Experimento 1 ....................................... [a preencher]", first_indent=False)
    add_para(doc, "Tabela 7 – Resultados do Experimento 2 ....................................... [a preencher]", first_indent=False)
    add_para(doc, "Tabela 8 – Resultados do Experimento 3 ....................................... [a preencher]", first_indent=False)
    page_break(doc)

    # ---- LISTA DE ABREVIATURAS ----
    add_heading_custom(doc, "Lista de Abreviaturas e Siglas", 1)
    abbrevs = [
        ("API", "Application Programming Interface"),
        ("BERT", "Bidirectional Encoder Representations from Transformers"),
        ("CQRS", "Command Query Responsibility Segregation"),
        ("EF Core", "Entity Framework Core"),
        ("GenAI", "Generative Artificial Intelligence / Inteligência Artificial Generativa"),
        ("GPT", "Generative Pre-trained Transformer"),
        ("IA", "Inteligência Artificial"),
        ("JWT", "JSON Web Token"),
        ("LGPD", "Lei Geral de Proteção de Dados Pessoais (Lei nº 13.709/2018)"),
        ("LLM", "Large Language Model / Modelo de Linguagem de Grande Escala"),
        ("ML", "Machine Learning / Aprendizado de Máquina"),
        ("NLP / PLN", "Natural Language Processing / Processamento de Linguagem Natural"),
        ("ORM", "Object-Relational Mapping"),
        ("SPA", "Single-Page Application"),
        ("SQL", "Structured Query Language"),
        ("TCC", "Trabalho de Conclusão de Curso"),
        ("UNESCO", "United Nations Educational, Scientific and Cultural Organization"),
    ]
    for sigla, meaning in abbrevs:
        add_para(doc, f"{sigla} — {meaning}", first_indent=False, space_after=4)
    page_break(doc)

    # ---- SUMÁRIO ----
    add_heading_custom(doc, "Sumário", 1)
    toc_items = [
        "1 INTRODUÇÃO",
        "    1.1 Contextualização",
        "    1.2 Problema de pesquisa",
        "    1.3 Hipótese",
        "    1.4 Justificativa",
        "    1.5 Objetivo geral",
        "    1.6 Objetivos específicos",
        "    1.7 Metodologia (visão breve)",
        "    1.8 Organização do trabalho",
        "2 FUNDAMENTAÇÃO TEÓRICA",
        "    2.1 Inteligência Artificial",
        "    2.2 Aprendizado de Máquina",
        "    2.3 Deep Learning",
        "    2.4 Processamento de Linguagem Natural",
        "    2.5 Transformers",
        "    2.6 Modelos de Linguagem de Grande Escala (LLMs)",
        "    2.7 Inteligência Artificial Generativa",
        "    2.8 GenAI na educação",
        "    2.9 Embeddings",
        "    2.10 Similaridade semântica e similaridade de cosseno",
        "    2.11 Sistemas de recomendação",
        "    2.12 Sistemas de recomendação na educação",
        "    2.13 IA em processos acadêmicos",
        "    2.14 Ética, LGPD, privacidade e governança",
        "    2.15 Trabalhos relacionados",
        "3 METODOLOGIA",
        "    3.1 Caracterização da pesquisa",
        "    3.2 Abordagem mista",
        "    3.3 Procedimentos metodológicos",
        "    3.4 Ambiente de estudo",
        "    3.5 Método de avaliação",
        "4 PROPOSTA DO SISTEMA THESIUM",
        "    4.1 Visão geral",
        "    4.2 Requisitos funcionais e não funcionais",
        "    4.3 Arquitetura",
        "    4.4 Modelo de dados",
        "    4.5 Interface e fluxos de uso",
        "5 MODELO THESIUM DE SEMANTIC MATCHING",
        "    5.1 Entradas do modelo",
        "    5.2 Processamento e representação",
        "    5.3 Similaridade e notas parciais",
        "    5.4 Ranking e filtros",
        "    5.5 Pesos e score final",
        "    5.6 Justificativa por LLM e fallback heurístico",
        "6 IMPLEMENTAÇÃO",
        "    6.1 Visão da stack tecnológica",
        "    6.2 Back-end (.NET 8)",
        "    6.3 Front-end (Angular)",
        "    6.4 Integração com IA",
        "    6.5 Persistência e armazenamento",
        "    6.6 Segurança e tratamento de erros",
        "7 EXPERIMENTAÇÃO",
        "    7.1 Experimento 1",
        "    7.2 Experimento 2",
        "    7.3 Experimento 3",
        "8 DISCUSSÃO",
        "9 CONCLUSÃO",
        "10 TRABALHOS FUTUROS",
        "REFERÊNCIAS",
    ]
    for item in toc_items:
        add_toc_line(doc, item)
    page_break(doc)

    # =========================================================================
    # 1 INTRODUÇÃO
    # =========================================================================
    add_heading_custom(doc, "1 INTRODUÇÃO", 1)

    add_heading_custom(doc, "1.1 Contextualização", 2)
    add_para(
        doc,
        "A transformação digital tem reconfigurado processos administrativos, pedagógicos e "
        "de governança nas instituições de ensino superior. Sistemas acadêmicos, portais de "
        "matrícula, repositórios institucionais e ambientes virtuais de aprendizagem "
        "tornaram-se infraestrutura cotidiana. Contudo, diversas decisões de alto impacto "
        "ainda dependem de fluxos informais e de conhecimento tácito concentrado em poucos "
        "atores — entre elas, a alocação de orientadores a Trabalhos de Conclusão de Curso.",
    )
    add_para(
        doc,
        "Paralelmente, a Inteligência Artificial (IA) deixou de ser apenas objeto de estudo "
        "em disciplinas de computação e passou a integrar produtos e serviços educacionais. "
        "Em especial, a Inteligência Artificial Generativa (GenAI), potencializada por "
        "modelos de linguagem de grande escala (LLMs), ampliou a capacidade de interpretar "
        "textos longos, produzir justificativas em linguagem natural e apoiar recomendações "
        "contextualizadas. Guias internacionais, como o documento da UNESCO sobre GenAI na "
        "educação (Miao & Holmes, 2023), enfatizam oportunidades e riscos, recomendando "
        "abordagens centradas no humano, transparentes e alinhadas a princípios éticos.",
    )
    add_para(
        doc,
        "No âmbito do TCC, a qualidade da orientação depende fortemente da aderência entre "
        "o tema proposto pelo estudante (ou grupo) e as linhas de pesquisa, tecnologias e "
        "experiência do docente. Desencontros geram sobrecarga para o professor, "
        "frustração para o aluno e retrabalho para a coordenação. A literatura de sistemas "
        "de recomendação e de matching estudante–supervisor demonstra interesse crescente "
        "no tema, porém muitas soluções permanecem desconectadas do ciclo completo de "
        "gestão acadêmica (grupos, propostas, documentos, pareceres e decisão formal).",
    )
    add_para(
        doc,
        "É nesse cenário que se insere o Thesium: uma plataforma de gestão de TCC que "
        "combina ERP acadêmico leve com matching assistido por GenAI. O sistema busca "
        "tornar o processo mais eficiente, rastreável e aderente, sem substituir a "
        "autonomia pedagógica do coordenador e do corpo docente.",
    )

    add_heading_custom(doc, "1.2 Problema de pesquisa", 2)
    add_para(
        doc,
        "Instituições de ensino superior frequentemente enfrentam gargalos na distribuição "
        "de orientações. Coordenadores precisam conciliar preferências estudantis, "
        "disponibilidade docente, equilíbrio de carga e afinidade temática sob pressão de "
        "prazos. Métodos tradicionais — planilhas, e-mails e busca por palavras-chave — "
        "tendem a capturar apenas sobreposições lexicais superficiais e a ignorar "
        "sinônimos, contexto semântico e restrições operacionais (vagas, carga, aceite "
        "de orientação).",
    )
    add_para(
        doc,
        "Além disso, a ausência de justificativas explícitas para cada recomendação "
        "dificulta a auditoria e a comunicação com estudantes e professores. Sem "
        "transparência, a percepção de justiça do processo pode ser comprometida, mesmo "
        "quando a decisão final é humanamente razoável. Surge, portanto, a necessidade de "
        "instrumentos que combinem representação semântica de textos acadêmicos, "
        "critérios institucionais e apoio explicável à decisão.",
    )
    add_para(
        doc,
        "Diante desse quadro, formula-se a seguinte questão de pesquisa: "
        "“Como a Inteligência Artificial Generativa pode auxiliar na identificação de "
        "correspondências entre projetos acadêmicos e professores orientadores, tornando "
        "o processo mais eficiente e aderente?”",
    )

    add_heading_custom(doc, "1.3 Hipótese", 2)
    add_para(
        doc,
        "A hipótese norteadora deste trabalho é: “A utilização de técnicas de Inteligência "
        "Artificial Generativa associadas à representação semântica de textos permite "
        "aumentar a aderência entre projetos acadêmicos e professores orientadores quando "
        "comparada aos métodos tradicionais de seleção baseados em análise manual ou "
        "correspondência por palavras-chave.”",
    )
    add_para(
        doc,
        "Essa hipótese será testada empiricamente em etapa experimental subsequente, por "
        "meio de comparação entre (i) processo tradicional de alocação, (ii) matching "
        "baseado em palavras-chave e (iii) matching do Thesium com score ponderado e "
        "justificativas. Até a conclusão dos experimentos, os indicadores quantitativos "
        "permanecem como “[a preencher após experimento]”. O presente documento "
        "estabelece o referencial, a proposta tecnológica e o protocolo de avaliação.",
    )
    add_para(
        doc,
        "Reconhece-se, ainda, que “aderência” é constructo multidimensional: envolve "
        "sobreposição temática, compatibilidade tecnológica, adequação de área, "
        "experiência prévia e viabilidade operacional. Por isso, o Thesium não reduz a "
        "decisão a um único escore opaco; expõe notas parciais e textos de justificativa "
        "para sustentar a deliberação humana.",
    )

    add_heading_custom(doc, "1.4 Justificativa", 2)
    add_para(
        doc,
        "Do ponto de vista acadêmico, a pesquisa contribui para o campo de sistemas de "
        "recomendação em educação e para o estudo aplicado de GenAI em processos "
        "institucionais. Ao articular embeddings/semântica textual, LLMs e regras de "
        "negócio acadêmicas, o trabalho aproxima teorias de PLN e recomendação de um "
        "problema concreto e recorrente nas IES brasileiras.",
    )
    add_para(
        doc,
        "Do ponto de vista prático, coordenadores ganham apoio à decisão com ranking "
        "explicável; estudantes recebem maior previsibilidade e rastreabilidade do fluxo "
        "de TCC; professores têm seus perfis e vagas considerados de forma mais "
        "sistemática. A plataforma também reduz dependência de planilhas e comunicações "
        "dispersas, concentrando grupos, convites, propostas, documentos e decisões em "
        "um único ambiente.",
    )
    add_para(
        doc,
        "Há, ainda, justificativa ética e de governança: ao registrar sugestões, scores, "
        "notas parciais e decisões de aprovação/rejeição, o Thesium favorece "
        "transparência e auditabilidade — princípios alinhados à LGPD e a recomendações "
        "internacionais sobre uso responsável de GenAI na educação. A premissa "
        "“a IA sugere; o coordenador decide” mitiga riscos de automação cega.",
    )

    add_heading_custom(doc, "1.5 Objetivo geral", 2)
    add_para(
        doc,
        "Desenvolver e avaliar o Thesium, plataforma de gestão acadêmica de TCC com "
        "matching assistido por Inteligência Artificial Generativa, capaz de apoiar a "
        "identificação de correspondências aderentes entre projetos acadêmicos e "
        "professores orientadores, preservando a decisão humana e integrando o ciclo "
        "operacional de grupos, propostas, documentos e alocações.",
    )

    add_heading_custom(doc, "1.6 Objetivos específicos", 2)
    add_para(doc, "Para alcançar o objetivo geral, estabelecem-se os seguintes objetivos específicos:", first_indent=True)
    add_bullet(doc, "Investigar fundamentos de GenAI, PLN, embeddings e sistemas de recomendação aplicáveis ao matching acadêmico.")
    add_bullet(doc, "Analisar o processo tradicional de seleção de orientadores e seus limites (manualidade, escala, transparência).")
    add_bullet(doc, "Especificar e implementar a plataforma Thesium (Angular, .NET 8, SQL Server, JWT, MediatR).")
    add_bullet(doc, "Modelar o motor de matching com pesos, filtros de elegibilidade e justificativas (LLM ou heurística).")
    add_bullet(doc, "Produzir rankings de recomendação com notas parciais persistidas e decisão de aprovação/rejeição pelo coordenador.")
    add_bullet(doc, "Definir protocolo experimental comparando processo tradicional, matching por palavras-chave e Thesium.")
    add_bullet(doc, "Avaliar, após experimentos, a aderência e a eficiência relativa das abordagens (métricas a preencher).")
    add_bullet(doc, "Discutir implicações éticas, de privacidade (LGPD) e de governança do uso de GenAI no fluxo de TCC.")

    add_heading_custom(doc, "1.7 Metodologia (visão breve)", 2)
    add_para(
        doc,
        "Trata-se de pesquisa aplicada, de natureza tecnológica, com abordagem mista: "
        "qualitativa na análise do problema, da literatura e do desenho da solução; "
        "quantitativa na etapa experimental de comparação entre métodos de matching. "
        "Os procedimentos incluem revisão bibliográfica, engenharia de requisitos, "
        "implementação iterativa da plataforma, definição de cenários de teste e "
        "coleta de indicadores de aderência e eficiência.",
    )
    add_para(
        doc,
        "O ambiente de estudo considera cursos de graduação com oferta regular de TCC, "
        "perfis de professores com áreas/tecnologias cadastradas e grupos com propostas "
        "descritivas. Detalhes metodológicos são aprofundados no Capítulo 3. Resultados "
        "numéricos dos experimentos constarão como “[a preencher após experimento]” até "
        "a execução completa do protocolo.",
    )

    add_heading_custom(doc, "1.8 Organização do trabalho", 2)
    add_para(
        doc,
        "Além desta introdução, o Capítulo 2 apresenta a fundamentação teórica e os "
        "trabalhos relacionados. O Capítulo 3 descreve a metodologia. O Capítulo 4 "
        "detalha a proposta do sistema Thesium. O Capítulo 5 formaliza o modelo de "
        "semantic matching. O Capítulo 6 discute a implementação. O Capítulo 7 "
        "apresenta o plano de experimentação. O Capítulo 8 estrutura a discussão dos "
        "resultados. O Capítulo 9 conclui o trabalho à luz da hipótese. O Capítulo 10 "
        "indica trabalhos futuros. Por fim, listam-se as referências bibliográficas.",
    )
    page_break(doc)

    # =========================================================================
    # 2 FUNDAMENTAÇÃO
    # =========================================================================
    add_heading_custom(doc, "2 FUNDAMENTAÇÃO TEÓRICA", 1)

    add_heading_custom(doc, "2.1 Inteligência Artificial", 2)
    add_para(
        doc,
        "A Inteligência Artificial pode ser compreendida como o campo dedicado a construir "
        "agentes capazes de perceber o ambiente, raciocinar e agir de modo a alcançar "
        "objetivos (Russell & Norvig). Essa definição ampla abrange desde sistemas "
        "baseados em regras até modelos estatísticos e conexionistas contemporâneos. No "
        "contexto educacional, a IA tem sido empregada em tutoria adaptativa, correção "
        "assistida, recomendação de conteúdos e apoio à gestão acadêmica.",
    )
    add_para(
        doc,
        "Para o problema de matching de orientadores, a IA interessa sobretudo como "
        "capacidade de interpretar descrições textuais de projetos e perfis docentes, "
        "estimar afinidades e produzir recomendações. Diferentemente de um oráculo "
        "autônomo, o Thesium posiciona a IA como componente de um sistema sociotécnico "
        "no qual a responsabilidade decisória permanece humana.",
    )
    add_para(
        doc,
        "Russell e Norvig enfatizam a importância de funções de desempenho, ambientes e "
        "racionalidade limitada. No Thesium, a “função de desempenho” combina aderência "
        "temática e restrições operacionais (vagas, carga), enquanto o ambiente inclui "
        "dados incompletos, preferências subjetivas e políticas institucionais. Essa "
        "complexidade justifica uma abordagem híbrida: escores computacionais + "
        "deliberação do coordenador.",
    )

    add_heading_custom(doc, "2.2 Aprendizado de Máquina", 2)
    add_para(
        doc,
        "O Aprendizado de Máquina (Machine Learning, ML) estuda algoritmos que melhoram "
        "desempenho a partir de dados. Em linhas gerais, distinguem-se aprendizado "
        "supervisionado, não supervisionado e por reforço. Em recomendações educacionais, "
        "é comum o uso de similaridade, filtragem colaborativa, ranqueamento e, mais "
        "recentemente, representações densas aprendidas a partir de texto.",
    )
    add_para(
        doc,
        "No Thesium, o núcleo atual não depende de um classificador supervisionado treinado "
        "com milhares de pares rotulados “projeto–professor”, cenário raramente disponível "
        "em uma IES. Em vez disso, utiliza-se combinação de avaliação semântica/heurística "
        "de critérios e regras institucionais. Ainda assim, o referencial de ML orienta a "
        "leitura de métricas futuras (precisão do ranking, concordância com especialistas) "
        "e a possibilidade de aprendizado a partir de feedback de aceites/rejeições.",
    )
    add_para(
        doc,
        "A literatura alerta para vieses de dados e para o risco de otimizar proxies "
        "equivocados. Por isso, métricas de matching devem ser trianguladas com julgamento "
        "docente e com indicadores de processo (tempo de alocação, equilíbrio de carga), "
        "evitando reduzir qualidade pedagógica a um único número.",
    )

    add_heading_custom(doc, "2.3 Deep Learning", 2)
    add_para(
        doc,
        "Deep Learning designa famílias de modelos com múltiplas camadas de representação, "
        "capazes de aprender hierarquias de features a partir de dados brutos (Goodfellow, "
        "Bengio & Courville). Em linguagem, redes neurais profundas viabilizaram avanços "
        "substanciais em tradução, sumarização, classificação e geração de texto.",
    )
    add_para(
        doc,
        "Para matching acadêmico, deep learning interessa principalmente via modelos "
        "pré-treinados de linguagem e embeddings densos, que capturam relações semânticas "
        "além da sobreposição lexical. Mesmo quando a chamada a um LLM externo é opcional, "
        "o raciocínio de representação distribuída informa o desenho de scores e "
        "justificativas.",
    )
    add_para(
        doc,
        "Goodfellow et al. destacam desafios de generalização, custo computacional e "
        "interpretabilidade. No Thesium, esses desafios são tratados pragmaticamente: "
        "uso sob demanda de API de modelo generativo, fallback heurístico local e "
        "exposição de notas parciais para inspeção humana.",
    )

    add_heading_custom(doc, "2.4 Processamento de Linguagem Natural", 2)
    add_para(
        doc,
        "O Processamento de Linguagem Natural (PLN) abrange técnicas para analisar, "
        "compreender e gerar linguagem humana. Tarefas clássicas incluem tokenização, "
        "lematização, extração de entidades, classificação e similaridade textual. Em "
        "ambientes acadêmicos, propostas de TCC, biografias docentes e palavras-chave "
        "constituem corpora naturais para PLN aplicado.",
    )
    add_para(
        doc,
        "Abordagens baseadas apenas em palavras-chave sofrem com sinônimos (“aprendizado "
        "de máquina” versus “machine learning”), variações ortográficas e contextos "
        "diferentes para o mesmo termo. Métodos semânticos buscam mitigar essas "
        "limitações ao comparar significados aproximados em espaço vetorial.",
    )
    add_para(
        doc,
        "No Thesium, o PLN aparece em duas frentes: (i) interpretação de tema do grupo e "
        "perfil do professor para estimar afinidades; (ii) geração de justificativas em "
        "linguagem natural que explicam por que determinado docente aparece no ranking. "
        "Ambas apoiam eficiência e transparência do processo.",
    )

    add_heading_custom(doc, "2.5 Transformers", 2)
    add_para(
        doc,
        "A arquitetura Transformer (Vaswani et al., 2017) introduziu mecanismos de "
        "atenção (self-attention) que permitiram modelar dependências de longo alcance "
        "em sequências com maior paralelismo de treinamento. Esse marco tornou-se base "
        "de modelos encoder (como BERT) e decoder/generativos (como a família GPT).",
    )
    add_para(
        doc,
        "Para sistemas de matching, Transformers importam porque sustentam tanto "
        "embeddings contextuais quanto LLMs capazes de avaliar rubricas (temática, "
        "tecnologias, experiência) e redigir justificativas coerentes. A atenção ajuda "
        "a ponderar trechos relevantes de um resumo de proposta frente a um perfil "
        "docente.",
    )
    add_para(
        doc,
        "Não se pretende, neste trabalho, treinar um Transformer do zero. O aproveitamento "
        "dá-se via serviços de modelos pré-treinados e via princípios de representação "
        "semântica que esses modelos popularizaram.",
    )

    add_heading_custom(doc, "2.6 Modelos de Linguagem de Grande Escala (LLMs)", 2)
    add_para(
        doc,
        "BERT (Devlin et al., 2019) demonstrou o poder do pré-treinamento bidirecional "
        "para tarefas de compreensão. Já GPT-3 (Brown et al., 2020) evidenciou que "
        "modelos generativos em escala exibem capacidades few-shot, executando tarefas "
        "a partir de instruções e exemplares em linguagem natural, sem fine-tuning "
        "específico para cada aplicação.",
    )
    add_para(
        doc,
        "Esses resultados abriram caminho para integrar LLMs em fluxos de negócio via "
        "prompts estruturados e saídas JSON. No Thesium, o serviço de matching pode "
        "solicitar a um modelo (configurável, p.ex. gpt-4o-mini) notas 0–100 para "
        "critérios e uma justificativa textual por professor elegível.",
    )
    add_para(
        doc,
        "Limitações conhecidas — alucinações, sensibilidade a prompt, custo e "
        "dependência de provedor — motivam o desenho com fallback heurístico e com "
        "revisão humana obrigatória antes da alocação efetiva.",
    )

    add_heading_custom(doc, "2.7 Inteligência Artificial Generativa", 2)
    add_para(
        doc,
        "IA Generativa refere-se a sistemas capazes de produzir conteúdo novo (texto, "
        "código, imagens etc.) a partir de padrões aprendidos. Em textos acadêmicos "
        "administrativos, a geração útil não é a “criação livre” de projetos, mas a "
        "síntese explicativa e a avaliação assistida de aderência entre documentos.",
    )
    add_para(
        doc,
        "No matching de TCC, GenAI contribui ao ler descrições heterogêneas e ao "
        "verbalizar razões de recomendação. Isso aproxima o sistema de práticas de "
        "coordenação, nas quais decisões precisam ser comunicáveis a estudantes e "
        "colegiados.",
    )
    add_para(
        doc,
        "Adotar GenAI não implica automatizar integralmente a orientação acadêmica. O "
        "Thesium delimita o papel da geração ao apoio à triagem e à explicação, "
        "mantendo proposta pedagógica, avaliação de mérito e vínculo orientador–orientando "
        "sob governança humana.",
    )

    add_heading_custom(doc, "2.8 GenAI na educação", 2)
    add_para(
        doc,
        "O guia da UNESCO (Miao & Holmes, 2023) discute oportunidades e riscos da GenAI "
        "na educação, enfatizando equidade, transparência, privacidade e centralidade "
        "humana. Em vez de celebrar automação irrestrita, o documento recomenda políticas "
        "institucionais, letramento em IA e salvaguardas.",
    )
    add_para(
        doc,
        "Aplicações educacionais de GenAI incluem apoio à escrita, tutoria, geração de "
        "exercícios e assistência a processos administrativos. O matching de orientadores "
        "situa-se nesta última categoria: não substitui ensino, mas melhora a "
        "infraestrutura de decisão que condiciona a qualidade da supervisão.",
    )
    add_para(
        doc,
        "Alinhado a essas diretrizes, o Thesium registra trilhas de sugestão e decisão, "
        "evita exposição desnecessária de dados sensíveis a terceiros quando a API não "
        "está configurada (fallback local) e deixa explícito que recomendações são "
        "apoio, não veredito automático.",
    )

    add_heading_custom(doc, "2.9 Embeddings", 2)
    add_para(
        doc,
        "Embeddings são representações vetoriais densas de tokens, sentenças ou "
        "documentos em um espaço contínuo no qual proximidade reflete similaridade "
        "semântica. Técnicas clássicas (Word2Vec, GloVe) evoluíram para embeddings "
        "contextuais e sentenciais derivados de Transformers.",
    )
    add_para(
        doc,
        "Trabalhos como SimCSE (Gao et al., 2021) avançaram o aprendizado contrastivo de "
        "embeddings de sentença, melhorando tarefas de similaridade semântica. Em "
        "matching acadêmico, embeddings permitem comparar um resumo de proposta a "
        "biografias e linhas de pesquisa sem exigir identidade lexical.",
    )
    add_para(
        doc,
        "No desenho do Thesium, a noção de embedding/semântica orienta tanto avaliações "
        "por LLM quanto heurísticas que aproximam sobreposição de termos e áreas. A "
        "evolução natural inclui pipelines explícitos de embedding local para reduzir "
        "dependência de API — tema de trabalhos futuros.",
    )

    add_heading_custom(doc, "2.10 Similaridade semântica e similaridade de cosseno", 2)
    add_para(
        doc,
        "Dada uma representação vetorial, a similaridade de cosseno mede o cosseno do "
        "ângulo entre dois vetores, sendo robusta a diferenças de magnitude e amplamente "
        "usada em recuperação de informação e recomendação baseada em conteúdo.",
    )
    add_para(
        doc,
        "No problema estudante–orientador, similaridade semântica ajuda a ranquear "
        "candidatos cuja produção e interesses se aproximam do tema do TCC. Contudo, "
        "similaridade textual isolada não basta: é preciso incorporar disponibilidade, "
        "carga e políticas de vagas, sob pena de recomendar o “melhor” professor já "
        "sobrecarregado.",
    )
    add_para(
        doc,
        "Por isso, o Thesium combina sinais semânticos/heurísticos com sinais "
        "operacionais em um score final ponderado, reconhecendo que aderência acadêmica "
        "e viabilidade institucional são dimensões complementares.",
    )

    add_heading_custom(doc, "2.11 Sistemas de recomendação", 2)
    add_para(
        doc,
        "Sistemas de recomendação sugerem itens (produtos, conteúdos, pessoas) a usuários "
        "com base em preferências, comportamento ou características (Ricci et al.; Burke, "
        "2002). Taxonomias clássicas incluem filtragem colaborativa, baseada em conteúdo, "
        "baseada em conhecimento e híbridas.",
    )
    add_para(
        doc,
        "O matching de orientadores assemelha-se a recomendação baseada em conteúdo e "
        "conhecimento: há descrições ricas de ambos os lados e restrições explícitas. "
        "Diferentemente de e-commerce, o “item” (professor) possui capacidade limitada "
        "(vagas) e a decisão tem consequências pedagógicas duradouras.",
    )
    add_para(
        doc,
        "Burke (2002) discute sistemas baseados em conhecimento e a importância de "
        "explicações. Justificativas textuais no Thesium seguem essa linhagem: não basta "
        "ordenar; é preciso tornar a recomendação inteligível para auditoria e diálogo.",
    )

    add_heading_custom(doc, "2.12 Sistemas de recomendação na educação", 2)
    add_para(
        doc,
        "Na educação, recomendadores têm apoiado escolha de disciplinas, materiais "
        "didáticos, percursos de aprendizagem e, em menor escala, pareamento "
        "estudante–supervisor. Desafios incluem escassez de dados de feedback, "
        "cold-start de novos professores/temas e necessidade de fairness entre docentes.",
    )
    add_para(
        doc,
        "Recomendações educacionais devem respeitar autonomia pedagógica e evitar "
        "estereotipia (por exemplo, concentrar certos temas em poucos nomes “célebres”). "
        "Mecanismos de balanceamento de carga, como os do Thesium, são uma resposta "
        "parcial a esse risco.",
    )
    add_para(
        doc,
        "A integração do recomendador ao ERP de TCC — e não como protótipo isolado — "
        "aumenta a chance de uso real: dados de proposta, status de grupo e decisão de "
        "alocação passam a compor o mesmo fluxo operacional.",
    )

    add_heading_custom(doc, "2.13 IA em processos acadêmicos", 2)
    add_para(
        doc,
        "Além da sala de aula, a IA tem sido explorada em processos acadêmicos como "
        "análise de plágio, triagem de artigos, apoio a comissões e matching de "
        "orientação. O valor tipicamente reside em reduzir custo de busca e aumentar "
        "consistência, não em eliminar julgamento especializado.",
    )
    add_para(
        doc,
        "Estudos de alocação estudante–supervisor e de recomendação de orientadores "
        "(discutidos na seção 2.15) mostram diversidade de técnicas: similaridade "
        "textual, otimização, híbridos e, mais recentemente, modelos generativos. O "
        "Thesium filia-se a essa agenda com ênfase em produto completo e governança.",
    )
    add_para(
        doc,
        "Um processo acadêmico mediado por IA deve registrar entradas, saídas e decisões, "
        "permitindo contestação e melhoria contínua. Por isso, sugestões de match, notas "
        "parciais e histórico de alocação são persistidos no Thesium.",
    )

    add_heading_custom(doc, "2.14 Ética, LGPD, privacidade e governança", 2)
    add_para(
        doc,
        "A Lei Geral de Proteção de Dados Pessoais (Lei nº 13.709/2018) estabelece "
        "princípios como finalidade, adequação, necessidade, transparência e segurança "
        "para tratamento de dados pessoais no Brasil. Plataformas acadêmicas tratam "
        "dados de identificação, vínculos e, eventualmente, conteúdos de projetos.",
    )
    add_para(
        doc,
        "O uso de APIs externas de LLM introduz riscos adicionais de transferência e "
        "retenção de dados. Mitigações incluem minimização (enviar apenas campos "
        "necessários ao matching), configuração opcional da integração, fallback local "
        "e controle de acesso via autenticação JWT e políticas por perfil "
        "(Aluno, Professor, Coordenador/Admin).",
    )
    add_para(
        doc,
        "Do ponto de vista ético, recomendações podem reproduzir vieses históricos "
        "(gênero, seniority, popularidade). Expor critérios e manter human-in-the-loop "
        "não elimina o problema, mas cria condições para contestação e ajuste de pesos. "
        "A governança deve incluir revisão periódica de prompts, logs e distribuição de "
        "orientações.",
    )

    add_heading_custom(doc, "2.15 Trabalhos relacionados", 2)
    add_para(
        doc,
        "Diversos trabalhos investigam recomendação de orientadores ou alocação "
        "estudante–supervisor. Wijanto et al. (2020) exploram recomendação baseada em "
        "conteúdo para supervisor de pesquisa. Hairani e Mujahid (2022) discutem "
        "métodos de matching em contexto acadêmico. Sánchez-Anguix et al. (2019) "
        "abordam alocação sob perspectiva de otimização/soft computing. Şimşek (2021) "
        "propõe abordagem para recomendação no domínio de orientação. Wang et al. "
        "(2025) examinam AVRD e dimensões recentes do pareamento acadêmico assistido.",
    )
    add_para(
        doc,
        "Outras contribuições adjacentes incluem Saptono et al. (2018), sobre apoio "
        "computacional a processos acadêmicos, e estudos que conectam similaridade "
        "semântica a pareamento científico (p.ex. Liu et al., 2025; Santos, 2026). Em "
        "conjunto, a literatura valida a relevância do problema, mas frequentemente "
        "isola o algoritmo do ciclo completo de gestão de TCC.",
    )
    add_para(
        doc,
        "A Tabela 1 sintetiza uma comparação qualitativa entre trabalhos selecionados e "
        "o Thesium. O gap identificado é a carência de plataformas que unam (i) ERP de "
        "TCC com grupos, convites, propostas e documentos; (ii) matching com pesos "
        "institucionais e justificativas GenAI; (iii) fallback heurístico; e (iv) "
        "decisão auditável do coordenador.",
    )
    add_caption(doc, "Tabela 1 – Comparação de trabalhos relacionados")
    add_table(
        doc,
        ["Trabalho", "Foco", "Técnica principal", "Gestão TCC integrada", "Justificativa GenAI", "Decisão humana explícita"],
        [
            ["Wijanto et al. (2020)", "Recomendação de supervisor", "Baseada em conteúdo", "Parcial/Não", "Não", "Variável"],
            ["Hairani & Mujahid (2022)", "Matching acadêmico", "Métodos de similaridade/matching", "Não", "Não", "Variável"],
            ["Wang et al. (2025) AVRD", "Pareamento acadêmico", "Abordagem AVRD / estudo recente", "Não central", "Não evidenciado", "Sim/estudo"],
            ["Sánchez-Anguix et al. (2019)", "Alocação estudante–supervisor", "Otimização / soft computing", "Não", "Não", "Modelo de alocação"],
            ["Şimşek (2021)", "Recomendação de orientação", "Recomendador especializado", "Não", "Não", "Variável"],
            ["Thesium (este trabalho)", "ERP TCC + matching", "GenAI/heurística + score ponderado", "Sim", "Sim (LLM opcional)", "Sim (coordenador)"],
        ],
    )
    add_para(
        doc,
        "Em síntese, o Thesium diferencia-se ao tratar matching como módulo de um sistema "
        "de gestão, e não como experimento isolado de ranqueamento. Essa escolha amplia "
        "validade ecológica — o algoritmo opera sobre propostas, vagas e fluxos reais — "
        "e cria base para avaliação longitudinal após os experimentos previstos.",
    )
    page_break(doc)

    # =========================================================================
    # 3 METODOLOGIA
    # =========================================================================
    add_heading_custom(doc, "3 METODOLOGIA", 1)

    add_heading_custom(doc, "3.1 Caracterização da pesquisa", 2)
    add_para(
        doc,
        "Esta pesquisa classifica-se como aplicada: visa produzir conhecimento orientado "
        "à solução de problema prático — a alocação aderente e eficiente de orientadores "
        "de TCC — mediante artefato tecnológico (o Thesium) e protocolo de avaliação. "
        "Do ponto de vista dos objetivos, combina caráter exploratório-descritivo na "
        "fundamentação e explicativo na testagem futura da hipótese.",
    )
    add_para(
        doc,
        "O objeto não é apenas o algoritmo, mas o sistema sociotécnico: software, regras "
        "de negócio, papéis (aluno, professor, coordenador) e práticas de decisão. Essa "
        "caracterização exige documentação de requisitos, implementação e desenho "
        "experimental comparativo.",
    )
    add_para(
        doc,
        "Limitações inerentes a pesquisas aplicadas em IES incluem variabilidade "
        "institucional e disponibilidade de dados históricos rotulados. Por isso, o "
        "protocolo prevê cenários controlados e registro cuidadoso de condições de "
        "teste, sem inventar métricas antes da execução.",
    )

    add_heading_custom(doc, "3.2 Abordagem mista", 2)
    add_para(
        doc,
        "Adota-se abordagem mista. A componente qualitativa cobre revisão de literatura, "
        "análise do processo tradicional, elicitation de requisitos e interpretação de "
        "justificativas geradas pelo matching. A componente quantitativa cobrirá "
        "indicadores de aderência, tempo de decisão, distribuição de carga e "
        "concordância com juízes especialistas — a preencher após experimento.",
    )
    add_para(
        doc,
        "A triangulação é essencial: um ranking quantitativamente “bom” pode ser "
        "pedagogicamente inadequado se ignorar nuances locais. Por isso, a avaliação "
        "prevê tanto tabelas de métricas quanto análise discursiva das recomendações.",
    )
    add_para(
        doc,
        "A mistura também se reflete na engenharia: validação funcional do software "
        "(aceitação de fluxos) convive com validação de efetividade do matching "
        "(comparação entre métodos).",
    )

    add_heading_custom(doc, "3.3 Procedimentos metodológicos", 2)
    add_para(
        doc,
        "Os procedimentos seguem etapas encadeadas: (1) levantamento bibliográfico sobre "
        "IA, GenAI, PLN, embeddings e recomendação educacional; (2) mapeamento do fluxo "
        "de TCC e pontos de dor; (3) especificação de requisitos e arquitetura; "
        "(4) implementação iterativa (back-end .NET 8, front-end Angular, SQL Server); "
        "(5) configuração do motor de matching (OpenAI opcional + heurística); "
        "(6) definição de experimentos; (7) coleta e análise de resultados; "
        "(8) discussão e conclusões.",
    )
    add_para(
        doc,
        "Ferramentas de apoio incluem repositórios Git separados (Database, Back-end, "
        "Front-end), documentação técnica interna, Swagger da API e massa de dados "
        "demo para homologação. Critérios de qualidade de software (autenticação, "
        "autorização, validação FluentValidation, tratamento de erros) são verificados "
        "ao longo da implementação.",
    )
    add_para(
        doc,
        "Para a etapa empírica, serão preparados conjuntos de grupos/propostas e perfis "
        "docentes, com rubricas de avaliação humana. Nenhuma métrica será fabricada "
        "neste documento; células experimentais permanecem explicitamente abertas.",
    )

    add_heading_custom(doc, "3.4 Ambiente de estudo", 2)
    add_para(
        doc,
        "O ambiente previsto é o de cursos de graduação que exigem TCC em grupo ou "
        "individual, com corpo docente cadastrado por áreas e tecnologias, e "
        "coordenação responsável pela homologação de orientações. O Thesium pode ser "
        "implantado localmente (SQL Server em container, API na porta 5049, web na "
        "porta 4200) para estudos controlados.",
    )
    add_para(
        doc,
        "Atores do ambiente: estudantes (criação de grupo, convites, proposta, "
        "documentos), professores (perfil, vagas, aceite de orientação), coordenadores "
        "(geração de sugestões, ranking, aprovação/rejeição) e administradores "
        "(catálogos, usuários, configuração de IA, auditoria).",
    )
    add_para(
        doc,
        "Variáveis de contexto a registrar nos experimentos incluem número de "
        "professores elegíveis, tamanho médio das propostas, presença ou ausência de "
        "chave OpenAI e política de vagas. Tais variáveis condicionam a interpretação "
        "dos resultados futuros.",
    )

    add_heading_custom(doc, "3.5 Método de avaliação", 2)
    add_para(
        doc,
        "A avaliação comparará três condições: (A) processo tradicional (análise manual "
        "pelo coordenador, sem motor de matching); (B) matching por palavras-chave "
        "(sobreposição lexical entre tema/proposta e perfil docente); (C) Thesium "
        "(score ponderado com GenAI ou heurística + justificativas).",
    )
    add_para(
        doc,
        "Desfechos previstos (operacionalização a fechar no protocolo detalhado): "
        "aderência julgada por especialistas, posição do orientador “ideal” no ranking, "
        "tempo até decisão, equilíbrio de carga e preferência subjetiva dos "
        "coordenadores. Valores constarão como “[a preencher após experimento]”.",
    )
    add_para(
        doc,
        "A Tabela 5 (estrutura) organiza a comparação. Células serão preenchidas somente "
        "após a coleta real, evitando vieses de confirmação por números inventados.",
    )
    add_caption(doc, "Tabela 5 – Estrutura de comparação experimental (valores a preencher)")
    add_table(
        doc,
        ["Indicador", "Tradicional (A)", "Palavras-chave (B)", "Thesium (C)"],
        [
            ["Aderência média (escala a definir)", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
            ["Tempo médio de alocação", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
            ["Taxa de aceitação da 1ª sugestão", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
            ["Equilíbrio de carga (dispersão)", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
            ["Satisfação do coordenador", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
        ],
    )
    page_break(doc)

    # =========================================================================
    # 4 PROPOSTA
    # =========================================================================
    add_heading_custom(doc, "4 PROPOSTA DO SISTEMA THESIUM", 1)

    add_heading_custom(doc, "4.1 Visão geral", 2)
    add_para(
        doc,
        "O Thesium é um ERP acadêmico focado no ciclo de TCC, com matching assistido por "
        "IA. A premissa de produto é clara: a IA sugere; o coordenador decide. O sistema "
        "cobre autenticação, perfis, períodos letivos, grupos de TCC, membros e convites, "
        "propostas, tecnologias e áreas, documentos, sugestões de match, alocações, "
        "histórico e notificações.",
    )
    add_para(
        doc,
        "A proposta nasce da observação de que ferramentas genéricas (planilhas, e-mail, "
        "AVAs) fragmentam o processo. Ao centralizar dados e decisões, o Thesium reduz "
        "perda de informação e cria base factual para recomendações. O matching não é um "
        "módulo “cosmético”: consome proposta/tema e perfis docentes efetivamente "
        "mantidos no sistema.",
    )
    add_para(
        doc,
        "Em termos de experiência, estudantes acompanham status do grupo e da orientação; "
        "professores atualizam disponibilidade; coordenadores disparam geração de "
        "sugestões, analisam ranking com notas parciais e aprovam ou rejeitam, gerando "
        "alocação e notificações.",
    )

    add_heading_custom(doc, "4.2 Requisitos funcionais e não funcionais", 2)
    add_para(doc, "Os principais requisitos funcionais incluem:", first_indent=True)
    add_bullet(doc, "RF01 – Autenticar usuários com JWT e autorizar por perfil (Aluno, Professor, Coordenador/Admin).")
    add_bullet(doc, "RF02 – Manter cadastros de alunos, professores, áreas, tecnologias e períodos.")
    add_bullet(doc, "RF03 – Permitir criação de grupos de TCC, convites e gestão de membros.")
    add_bullet(doc, "RF04 – Registrar propostas (título, resumo, objetivos, palavras-chave, tecnologias).")
    add_bullet(doc, "RF05 – Anexar e gerenciar documentos do grupo/proposta (armazenamento local).")
    add_bullet(doc, "RF06 – Gerar sugestões de match com score, ranking e notas parciais.")
    add_bullet(doc, "RF07 – Exibir justificativas textuais por professor sugerido.")
    add_bullet(doc, "RF08 – Permitir ao coordenador aprovar ou rejeitar sugestões, criando alocação e histórico.")
    add_bullet(doc, "RF09 – Notificar envolvidos sobre decisões e eventos relevantes.")
    add_bullet(doc, "RF10 – Disponibilizar painéis/listagens para acompanhamento por perfil.")

    add_caption(doc, "Tabela 2 – Requisitos funcionais (síntese)")
    add_table(
        doc,
        ["ID", "Requisito", "Ator principal"],
        [
            ["RF01", "Autenticação e autorização JWT", "Todos"],
            ["RF03", "Grupos e convites", "Aluno/Coordenador"],
            ["RF04", "Propostas de TCC", "Aluno"],
            ["RF06–08", "Match, ranking e decisão", "Coordenador"],
            ["RF09", "Notificações", "Sistema/Todos"],
        ],
    )

    add_para(doc, "Requisitos não funcionais relevantes:", first_indent=True)
    add_bullet(doc, "RNF01 – Usabilidade: interface web responsiva em Angular.")
    add_bullet(doc, "RNF02 – Segurança: senhas com BCrypt, JWT Bearer, políticas por role.")
    add_bullet(doc, "RNF03 – Manutenibilidade: Clean Architecture, CQRS/MediatR, validação FluentValidation.")
    add_bullet(doc, "RNF04 – Portabilidade de desenvolvimento: SQL Server via Docker, scripts de setup.")
    add_bullet(doc, "RNF05 – Resiliência de IA: funcionamento com heurística na ausência de OpenAI.")
    add_bullet(doc, "RNF06 – Auditabilidade: persistência de sugestões, notas e histórico de alocação.")
    add_bullet(doc, "RNF07 – Conformidade: minimização de dados e controles alinhados à LGPD.")

    add_caption(doc, "Tabela 3 – Requisitos não funcionais (síntese)")
    add_table(
        doc,
        ["ID", "Categoria", "Descrição"],
        [
            ["RNF02", "Segurança", "JWT + BCrypt + policies"],
            ["RNF03", "Manutenibilidade", "Camadas Domain/Application/Infrastructure/API"],
            ["RNF05", "Resiliência", "Fallback heurístico sem API key"],
            ["RNF06", "Auditabilidade", "SugestoesMatch + HistoricosAlocacao"],
        ],
    )

    add_heading_custom(doc, "4.3 Arquitetura", 2)
    add_para(
        doc,
        "A arquitetura segue Clean Architecture com quatro projetos no back-end: "
        "OrientAI.Domain (entidades e contratos), OrientAI.Application (commands/queries "
        "MediatR, DTOs, MatchScoreCalculator), OrientAI.Infrastructure (EF Core, "
        "repositórios, JWT, BCrypt, OpenAI) e OrientAI.API (controllers, Swagger, CORS, "
        "DI). O front-end é SPA Angular standalone com Angular Material.",
    )
    add_para(
        doc,
        "O fluxo de dependências preserva o domínio livre de detalhes de infraestrutura. "
        "Controllers permanecem finos; regras de matching e validação concentram-se na "
        "Application. A Figura conceitual abaixo (ASCII) resume a visão em camadas.",
    )
    add_caption(doc, "Figura 1 – Arquitetura em camadas do Thesium (diagrama ASCII)")
    add_ascii(
        doc,
        """+--------------------------------------------------+
|  Front-end Angular (SPA)                         |
|  Pages | Services | Guards | Interceptors        |
+------------------------+-------------------------+
                         | HTTPS + JWT Bearer
+------------------------v-------------------------+
|  OrientAI.API (.NET 8)                           |
|  Controllers | Auth | Swagger | Policies         |
+------------------------+-------------------------+
                         |
+------------------------v-------------------------+
|  OrientAI.Application (MediatR / CQRS)           |
|  Handlers | Validators | MatchScoreCalculator    |
+----------+--------------------------+------------+
           |                          |
+----------v-----------+   +----------v------------+
|  OrientAI.Domain     |   | OrientAI.Infrastructure|
|  Entities | Enums    |   | EF Core | OpenAI | JWT |
+----------------------+   +----------+-------------+
                                      |
                           +----------v----------+
                           | SQL Server | Files  |
                           +---------------------+""",
    )
    add_para(
        doc,
        "Essa organização facilita testes e evolução: substitui-se o provedor de LLM sem "
        "alterar contratos de aplicação; ajustam-se pesos de score em componente "
        "dedicado; e o front consome API REST estável.",
    )

    add_heading_custom(doc, "4.4 Modelo de dados", 2)
    add_para(
        doc,
        "O modelo relacional em SQL Server cobre Usuarios, Alunos, Professores, Periodos, "
        "GruposTcc, MembrosGrupo, Propostas, AreasPesquisa, Tecnologias, tabelas de "
        "junção (áreas/tecnologias de professores e de propostas), SugestoesMatch, "
        "DecisoesOrientacao, Alocacoes, HistoricosAlocacao e Notificacoes.",
    )
    add_para(
        doc,
        "Cardinalidades centrais: usuário 1:1 com aluno ou professor; grupo N:N com "
        "alunos via membros; grupo 1:N propostas; grupo 1:N sugestões de match; alocação "
        "1:1 por grupo quando orientado. Constraints de unicidade e checks de score "
        "(0–100) protegem integridade.",
    )
    add_para(
        doc,
        "Do ponto de vista do matching, SugestoesMatch armazena Score, Ranking e "
        "NotasParciaisJson, permitindo auditoria do cálculo. A aprovação cria Alocacao, "
        "decrementa vagas quando aplicável e registra histórico — fechando o ciclo entre "
        "recomendação e fato administrativo.",
    )

    add_heading_custom(doc, "4.5 Interface e fluxos de uso", 2)
    add_para(
        doc,
        "A interface Angular organiza shell autenticado, login, dashboards e features "
        "por domínio: grupos, propostas, matches, professores, alunos, coordenação, "
        "admin (usuários, catálogos, configuração de IA, e-mails, auditoria) e "
        "notificações. Componentes compartilhados (tabelas, headers, pipes) padronizam "
        "a experiência.",
    )
    add_para(
        doc,
        "Fluxo do estudante (síntese): autenticar-se; criar ou ingressar em grupo "
        "(convites); elaborar proposta com tecnologias/área; anexar documentos; "
        "acompanhar status até orientação homologada; receber notificações de decisão.",
    )
    add_para(
        doc,
        "Fluxo do professor/coordenador: o professor mantém biografia, áreas, "
        "tecnologias, vagas e flag de aceite de orientação. O coordenador seleciona "
        "grupo elegível, gera sugestões de match, analisa ranking/justificativas e "
        "aprova ou rejeita. Na aprovação, o grupo torna-se orientado e os envolvidos "
        "são notificados. Admin configura catálogos e parâmetros de IA.",
    )
    page_break(doc)

    # =========================================================================
    # 5 MODELO THESIUM SEMANTIC MATCHING
    # =========================================================================
    add_heading_custom(doc, "5 MODELO THESIUM DE SEMANTIC MATCHING", 1)
    add_para(
        doc,
        "Este capítulo formaliza o motor de matching do Thesium: entradas, processamento, "
        "similaridade/notas, filtros, pesos e geração de justificativas. O modelo é "
        "híbrido — sinais semânticos/IA e sinais operacionais locais — e determinístico "
        "na agregação final do score.",
    )

    add_heading_custom(doc, "5.1 Entradas do modelo", 2)
    add_para(
        doc,
        "Do lado do grupo/projeto, as entradas incluem título, resumo, objetivos, "
        "palavras-chave, tecnologias associadas e área principal quando disponível. "
        "Esses campos descrevem a intenção acadêmica do TCC e alimentam a avaliação "
        "de temática e tecnologias.",
    )
    add_para(
        doc,
        "Do lado do professor, entram biografia, áreas de pesquisa, tecnologias com "
        "nível de conhecimento, palavras-chave, vagas disponíveis, carga atual de "
        "orientações e indicação de se aceita novas orientações. Sem perfil mínimo "
        "preenchido, a qualidade do matching degrada — o que reforça a importância do "
        "ERP integrado.",
    )
    add_para(
        doc,
        "Parametros de execução incluem TopN do ranking, modelo OpenAI configurável e "
        "a própria disponibilidade da API key. A ausência de chave não impede o fluxo: "
        "dispara-se heurística local com as mesmas dimensões de notas parciais.",
    )

    add_heading_custom(doc, "5.2 Processamento e representação", 2)
    add_para(
        doc,
        "O processamento inicia pela seleção de professores elegíveis (aceitam orientação, "
        "pertencem ao escopo institucional do período etc.). Para cada candidato, "
        "obtêm-se notas de temática, tecnologias e experiência via OpenAI Matching "
        "Service ou Heurística, além de área (Jaccard entre conjuntos de áreas), "
        "disponibilidade (mapeamento de vagas) e balanceamento (mapeamento de carga).",
    )
    add_para(
        doc,
        "A representação textual enviada ao LLM é compacta e orientada a rubricas, "
        "reduzindo custo e ruído. A saída esperada é JSON com sugestões contendo "
        "identificador do professor, notas e justificativa. A Application layer valida "
        "e agrega esses sinais no cálculo final.",
    )
    add_para(
        doc,
        "A heurística local aproxima sobreposições de termos/tecnologias/áreas quando "
        "não há GenAI, preservando contrato funcional do ranking. Assim, ambientes de "
        "desenvolvimento e instituições sem contrato de API ainda exercitam o fluxo "
        "completo de decisão.",
    )

    add_heading_custom(doc, "5.3 Similaridade e notas parciais", 2)
    add_para(
        doc,
        "As notas parciais são normalizadas em escala 0–100. Temática avalia alinhamento "
        "do tema/resumo aos interesses e trajetória do docente. Tecnologias medem "
        "compatibilidade entre stack do projeto e competências declaradas. Experiência "
        "aproxima histórico e densidade de afinidade declarada.",
    )
    add_para(
        doc,
        "A nota de área deriva de Jaccard entre conjuntos de áreas do grupo/proposta e "
        "do professor, convertida para 0–100. Disponibilidade mapeia vagas (por exemplo, "
        "0→0, 1→40, 2→70, 3+→100). Balanceamento mapeia carga de orientações em sentido "
        "inverso (mais carga, menor nota).",
    )
    add_para(
        doc,
        "Persistir NotasParciaisJson é parte do desenho de transparência: o coordenador "
        "e auditorias posteriores podem compreender se um score alto veio de temática "
        "forte ou apenas de sobra de vagas — nuance crítica para decisão pedagógica.",
    )

    add_heading_custom(doc, "5.4 Ranking e filtros", 2)
    add_para(
        doc,
        "Filtros de elegibilidade precedem o ranking: professores que não aceitam "
        "orientação ou estão fora de critérios institucionais não entram no cálculo. "
        "Em seguida, calcula-se o score final e ordena-se de forma descendente, "
        "retornando TopN sugestões com ranking estável.",
    )
    add_para(
        doc,
        "A filtragem por disponibilidade e o termo de balanceamento no score reduzem "
        "recomendações inviáveis e concentração excessiva. Ainda assim, o coordenador "
        "pode rejeitar sugestões e solicitar nova geração conforme política local.",
    )
    add_para(
        doc,
        "Empates podem ocorrer; o desempate operacional pode considerar ordem de notas "
        "dominantes (p.ex. temática) ou identificadores estáveis. O importante é "
        "reprodutibilidade sob os mesmos dados de entrada e mesma configuração de modelo.",
    )

    add_heading_custom(doc, "5.5 Pesos e score final", 2)
    add_para(
        doc,
        "O score final é uma combinação linear normalizada das notas parciais. Os pesos "
        "adotados no Thesium priorizam aderência acadêmica, sem ignorar viabilidade:",
    )
    add_caption(doc, "Tabela 4 – Pesos do score de matching")
    add_table(
        doc,
        ["Critério", "Peso", "Origem típica"],
        [
            ["Temática", "40%", "IA / heurística"],
            ["Tecnologias", "25%", "IA / heurística"],
            ["Área", "15%", "Jaccard local"],
            ["Experiência", "10%", "IA / heurística"],
            ["Disponibilidade", "5%", "VagasDisponiveis"],
            ["Balanceamento", "5%", "Carga de orientações"],
        ],
    )
    add_para(
        doc,
        "Formalmente: final = 0,40·T + 0,25·Tec + 0,15·A + 0,10·E + 0,05·D + 0,05·B. "
        "Os pesos são configuráveis em evolução do produto, mas os valores acima "
        "correspondem à implementação de referência documentada no projeto.",
    )
    add_para(
        doc,
        "A escolha de 40% para temática reflete a hipótese central do trabalho: "
        "aderência semântica deve dominar a recomendação. Tecnologias recebem peso "
        "elevado em cursos de computação/engenharias, onde stack inadequada eleva risco "
        "de fracasso. Área, experiência e fatores operacionais completam o quadro.",
    )

    add_heading_custom(doc, "5.6 Justificativa por LLM e fallback heurístico", 2)
    add_para(
        doc,
        "Cada sugestão carrega justificativa textual. Com OpenAI configurada, o modelo "
        "produz explicação alinhada às notas. Sem API key, a heurística gera texto "
        "explicativo a partir dos sinais locais (sobreposições de áreas/tecnologias/"
        "termos), mantendo a UI e o protocolo de decisão inalterados.",
    )
    add_para(
        doc,
        "Justificativas não são ornamentais: elas materializam accountability algorítmica "
        "e apoiam o coordenador a detectar erros óbvios (tema médico sugerido a docente "
        "exclusivamente de redes, por exemplo). Também educam o uso institucional de "
        "GenAI, ao tornar visível o raciocínio aproximado do sistema.",
    )
    add_para(
        doc,
        "Riscos de justificativa persuasiva porém incorreta existem; daí a ênfase em "
        "notas parciais numéricas e em revisão humana. Prompting estruturado e validação "
        "de schema JSON reduzem falhas de integração, enquanto logs sustentam melhoria "
        "contínua do serviço de matching.",
    )
    page_break(doc)

    # =========================================================================
    # 6 IMPLEMENTAÇÃO
    # =========================================================================
    add_heading_custom(doc, "6 IMPLEMENTAÇÃO", 1)

    add_heading_custom(doc, "6.1 Visão da stack tecnológica", 2)
    add_para(
        doc,
        "A stack real do Thesium é: front-end Angular; back-end ASP.NET Core 8 em C#; "
        "persistência SQL Server com Entity Framework Core; mediação de casos de uso "
        "via MediatR (CQRS); autenticação JWT; integração opcional com OpenAI API; "
        "armazenamento local de arquivos; documentação Swagger. Não se utiliza Spring "
        "Boot nem ecossistema Java neste produto.",
    )
    add_para(
        doc,
        "A separação em repositórios Database, Back-end e Front-end facilita pipelines "
        "e ownership. Scripts PowerShell apoiam subida local (SQL em Docker, migrations/"
        "seed, API e web). Ambientes de desenvolvimento usam configuration em "
        "appsettings e environment.ts.",
    )
    add_para(
        doc,
        "Essa stack foi escolhida por produtividade em APIs tipadas, maturidade de EF "
        "Core com SQL Server em contextos corporativos/acadêmicos e ecossistema Angular "
        "maduro para SPAs com guards e interceptors JWT.",
    )

    add_heading_custom(doc, "6.2 Back-end (.NET 8)", 2)
    add_para(
        doc,
        "No Domain concentram-se entidades e enums (status de grupo, perfis etc.). Na "
        "Application, commands como geração de sugestões de match e queries de listagem "
        "são orquestrados por handlers MediatR, com FluentValidation no pipeline. O "
        "MatchScoreCalculator aplica a fórmula ponderada.",
    )
    add_para(
        doc,
        "Infrastructure implementa AppDbContext, repositórios, TokenService JWT, hash "
        "BCrypt e OpenAiMatchingService. A API expõe controllers REST, políticas de "
        "autorização por role e Swagger para inspeção de contratos. Seed popula massa "
        "demo (coordenador, admin, professores, alunos).",
    )
    add_para(
        doc,
        "Erros de domínio e validação são traduzidos para respostas HTTP consistentes, "
        "consumidas pelo front via tratamento centralizado. A tipagem forte de C# e o "
        "isolamento de camadas reduzem acoplamento entre UI e detalhes de ORM/LLM.",
    )

    add_heading_custom(doc, "6.3 Front-end (Angular)", 2)
    add_para(
        doc,
        "O front-end Angular organiza rotas protegidas por auth/role guards, "
        "AuthInterceptor para Bearer token, serviços de API tipados e features por "
        "módulo de negócio. Telas de grupos, propostas, matches e painéis de "
        "coordenação operacionalizam o fluxo descrito no Capítulo 4.",
    )
    add_para(
        doc,
        "Componentes standalone e Angular Material aceleram consistência visual. Pipes "
        "auxiliares (datas locais, status) melhoram legibilidade. O estado de autenticação "
        "e tema é gerido em serviços dedicados, mantendo o shell responsivo.",
    )
    add_para(
        doc,
        "A separação front/back permite evolução independente da UX sem alterar regras "
        "de matching. Contratos JSON estáveis e modelos TypeScript compartilham "
        "vocabulário de status e DTOs com a API.",
    )

    add_heading_custom(doc, "6.4 Integração com IA", 2)
    add_para(
        doc,
        "A integração com OpenAI é encapsulada em serviço de infraestrutura configurável "
        "(modelo e chave). O handler de geração de sugestões solicita notas e "
        "justificativas, aplica cálculo local de área/disponibilidade/balanceamento e "
        "persiste o resultado.",
    )
    add_para(
        doc,
        "Se a chave estiver ausente ou a chamada falhar de modo tratado, a heurística "
        "produz o mesmo formato de notas parciais. Essa decisão de desenho evita "
        "“hard dependency” de fornecedor no caminho crítico de alocação acadêmica.",
    )
    add_para(
        doc,
        "Configurações administrativas (tela de config de IA) permitem ajustar aspectos "
        "expostos sem recompilar o front. Logs e auditoria auxiliam diagnosticar "
        "comportamentos anômalos de prompt ou de ranking.",
    )

    add_heading_custom(doc, "6.5 Persistência e armazenamento", 2)
    add_para(
        doc,
        "SQL Server é a fonte da verdade relacional; migrations EF versionam o schema. "
        "Índices apoiam consultas por período/status de grupo, score de sugestões e "
        "notificações não lidas. Arquivos de documentos são gravados em armazenamento "
        "local referenciado por metadados no banco.",
    )
    add_para(
        doc,
        "A escolha de arquivos locais simplifica o MVP e ambientes on-premise. Em "
        "produção institucional, pode-se evoluir para object storage sem alterar a "
        "semântica de anexos percebida pelos usuários, desde que a Application preserve "
        "contratos de upload/download.",
    )
    add_para(
        doc,
        "Backup de banco e política de retenção de anexos devem integrar o plano de "
        "operação da IES, em conformidade com LGPD e com necessidades de defesa de TCC "
        "(integralidade de evidências do processo).",
    )

    add_heading_custom(doc, "6.6 Segurança e tratamento de erros", 2)
    add_para(
        doc,
        "Segurança combina senhas com BCrypt, JWT com claims de perfil, HTTPS em "
        "trânsito (ambiente adequado), CORS restrito e autorização em endpoints "
        "sensíveis (match/decisão). Admin não substitui a necessidade de gestão de "
        "segredos (chave OpenAI fora de repositório).",
    )
    add_para(
        doc,
        "Validação de entrada reduz injeção e estados inválidos. No front, interceptors "
        "e utilitários de erro apresentam mensagens compreensíveis sem vazar detalhes "
        "internos. No back, exceções esperadas tornam-se ProblemDetails/respostas "
        "padronizadas.",
    )
    add_para(
        doc,
        "O princípio de menor privilégio aplica-se aos papéis: aluno não aprova match; "
        "professor não altera catálogo global; coordenador decide orientação; auditoria "
        "registra ações relevantes. Essa higiene é parte da confiabilidade do matching "
        "assistido por IA.",
    )
    page_break(doc)

    # =========================================================================
    # 7 EXPERIMENTAÇÃO
    # =========================================================================
    add_heading_custom(doc, "7 EXPERIMENTAÇÃO", 1)
    add_para(
        doc,
        "Este capítulo descreve o plano de experimentação. Nenhum resultado numérico é "
        "inventado: todas as células de dados empíricos permanecem como "
        "“[a preencher após experimento]”.",
    )

    add_heading_custom(doc, "7.1 Experimento 1 – Aderência do ranking", 2)
    add_para(
        doc,
        "Objetivo: comparar a qualidade de aderência das recomendações entre matching "
        "por palavras-chave e Thesium, tendo como referência julgamento de especialistas "
        "(coordenadores/professores seniores) sobre pares projeto–orientador.",
    )
    add_para(
        doc,
        "Procedimento previsto: selecionar N grupos/propostas; gerar ranking B "
        "(palavras-chave) e C (Thesium); solicitar aos juízes escores de aderência e/ou "
        "escolha do melhor orientador; calcular métricas de concordância e posição "
        "ordinal do preferido. Condição A (tradicional) entra como baseline de processo "
        "quando aplicável.",
    )
    add_para(
        doc,
        "Materiais: rubrica de aderência, formulário de coleta, exportação de rankings "
        "e notas parciais. Critério de inclusão: propostas com texto mínimo e professores "
        "com perfil preenchido.",
    )
    add_caption(doc, "Tabela 6 – Resultados do Experimento 1 (a preencher)")
    add_table(
        doc,
        ["Métrica", "Palavras-chave", "Thesium", "Observações"],
        [
            ["Aderência média dos Top-3", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
            ["MRR / posição do ideal", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
            ["Concordância entre juízes", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
            ["N de casos", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
        ],
    )

    add_heading_custom(doc, "7.2 Experimento 2 – Eficiência do processo", 2)
    add_para(
        doc,
        "Objetivo: medir ganhos de eficiência (tempo e esforço) do coordenador ao usar "
        "Thesium versus processo tradicional com planilha/e-mail e versus apoio só por "
        "palavras-chave.",
    )
    add_para(
        doc,
        "Procedimento previsto: tarefas cronometradas de alocação em conjunto fixo de "
        "casos; registro de número de consultas a materiais externos; coleta de carga "
        "subjetiva (escala a definir). Controlar familiaridade prévia com os docentes "
        "para não confundir memória institucional com eficácia da ferramenta.",
    )
    add_para(
        doc,
        "Hipótese operacional associada: Thesium reduz tempo até uma decisão defensável "
        "sem piorar aderência percebida. A confirmação depende dos dados futuros.",
    )
    add_caption(doc, "Tabela 7 – Resultados do Experimento 2 (a preencher)")
    add_table(
        doc,
        ["Métrica", "Tradicional", "Palavras-chave", "Thesium"],
        [
            ["Tempo médio por grupo (min)", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
            ["Interações até decisão", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
            ["Carga subjetiva (NASA-TLX ou similar)", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
            ["N de coordenadores/participantes", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
        ],
    )

    add_heading_custom(doc, "7.3 Experimento 3 – Balanceamento e viabilidade", 2)
    add_para(
        doc,
        "Objetivo: avaliar se o Thesium melhora distribuição de carga e respeita "
        "restrições de vagas em comparação a baselines que otimizam apenas similaridade "
        "textual bruta.",
    )
    add_para(
        doc,
        "Procedimento previsto: simular sequência de alocações em período; observar "
        "histograma de orientações por professor; contar violações de capacidade; "
        "comparar diversidade de docentes contemplados. Analisar impacto dos pesos de "
        "disponibilidade e balanceamento.",
    )
    add_para(
        doc,
        "Este experimento conecta a hipótese de aderência à sustentabilidade "
        "institucional: um sistema que recomenda sempre os mesmos nomes pode ser "
        "semanticamente plausível e operacionalmente injusto.",
    )
    add_caption(doc, "Tabela 8 – Resultados do Experimento 3 (a preencher)")
    add_table(
        doc,
        ["Métrica", "Baseline similaridade", "Thesium", "Δ"],
        [
            ["Desvio-padrão da carga", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
            ["Violações de vagas", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
            ["Docentes distintos alocados", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
            ["Aderência média mantida", "[a preencher após experimento]", "[a preencher após experimento]", "[a preencher após experimento]"],
        ],
    )
    page_break(doc)

    # =========================================================================
    # 8 DISCUSSÃO
    # =========================================================================
    add_heading_custom(doc, "8 DISCUSSÃO", 1)
    add_para(
        doc,
        "A discussão deverá interpretar os resultados dos Experimentos 1–3 à luz da "
        "questão de pesquisa e da hipótese. Enquanto os dados não forem coletados, esta "
        "seção estabelece a estrutura analítica a ser preenchida, evitando conclusões "
        "empíricas prematuras.",
    )
    add_para(
        doc,
        "Espera-se analisar: (i) se o Thesium eleva aderência em relação a palavras-chave "
        "e ao processo apenas manual; (ii) se há trade-off entre aderência máxima e "
        "balanceamento de carga; (iii) se justificativas GenAI realmente ajudam a "
        "confiança do coordenador ou se introduzem viés de persuasão; (iv) em que "
        "medida o fallback heurístico aproxima-se do modo LLM.",
    )
    add_para(
        doc,
        "Também se discutirá validade externa: resultados em um curso de computação "
        "podem não se transferir linearmente a outras áreas. Diferenças de qualidade de "
        "cadastro docente, tamanho do corpo e cultura de coordenação mediarão efeitos.",
    )
    add_para(
        doc,
        "Limitações metodológicas a explicitar após os testes incluem tamanho amostral, "
        "potencial viés dos juízes, confounds de interface (efeito novidade) e "
        "variabilidade de modelos de API. A discussão deverá separar efeitos do "
        "algoritmo dos efeitos do ERP (organização da informação).",
    )
    add_para(
        doc,
        "Por fim, articular-se-ão implicações práticas para IES: políticas de transparência, "
        "treinamento de coordenadores, governança de pesos e protocolos LGPD para uso "
        "de GenAI. A discussão fechará apontando se os achados sustentam adoção "
        "assistida — nunca substituição — do julgamento acadêmico.",
    )
    page_break(doc)

    # =========================================================================
    # 9 CONCLUSÃO
    # =========================================================================
    add_heading_custom(doc, "9 CONCLUSÃO", 1)
    add_para(
        doc,
        "Este trabalho apresentou o Thesium, plataforma de gestão de TCC com matching "
        "assistido por Inteligência Artificial Generativa, fundamentada em literatura de "
        "IA, PLN, embeddings, LLMs e sistemas de recomendação, e alinhada a "
        "preocupações éticas e à LGPD. A questão de pesquisa — como a GenAI pode "
        "auxiliar na identificação de correspondências mais eficientes e aderentes entre "
        "projetos e orientadores — orientou tanto o desenho do produto quanto o "
        "protocolo experimental.",
    )
    add_para(
        doc,
        "A hipótese afirma que técnicas de GenAI associadas à representação semântica "
        "aumentam a aderência em comparação a análise manual ou palavras-chave. Após a "
        "execução dos experimentos, três desfechos são possíveis: hipótese confirmada; "
        "parcialmente confirmada (por exemplo, ganhos em eficiência/transparência sem "
        "ganho estatístico de aderência); ou não confirmada. Este documento não antecipa "
        "o veredito empírico.",
    )
    add_para(
        doc,
        "Independentemente dos números futuros, a contribuição tecnológica já se "
        "materializa na integração de ERP acadêmico com ranking ponderado, notas "
        "parciais, justificativas e decisão humana auditável — em stack Angular + "
        ".NET 8 + SQL Server + MediatR + JWT, com OpenAI opcional e heurística de "
        "fallback. Assim, o Thesium oferece base concreta para avaliação científica e "
        "para melhoria contínua do processo de orientação de TCC.",
    )
    page_break(doc)

    # =========================================================================
    # 10 TRABALHOS FUTUROS
    # =========================================================================
    add_heading_custom(doc, "10 TRABALHOS FUTUROS", 1)
    add_para(
        doc,
        "Como evoluções naturais, destacam-se: integração com currículo Lattes para "
        "enriquecer perfis docentes; ingestão de publicações e orientações prévias; "
        "suporte explícito a coorientação; aprendizado a partir de feedback de "
        "aceites/rejeições (reponderação assistida); embeddings locais para reduzir "
        "dependência de API; e painéis de fairness sobre distribuição de orientações.",
    )
    add_para(
        doc,
        "No eixo de produto, cabem aplicativos móveis de notificação, assinatura "
        "eletrônica de termos de orientação, workflows de bancas e integração com "
        "sistemas acadêmicos oficiais da IES. No eixo científico, estudos "
        "multicêntricos e ablação de pesos aprofundarão a compreensão do que mais "
        "explica aderência percebida.",
    )
    add_para(
        doc,
        "Por fim, recomenda-se formalizar comitê de governança de IA educacional na "
        "instituição parceira, com revisão periódica de prompts, logs e impactos "
        "estudantis — em linha com orientações da UNESCO e com a LGPD.",
    )
    page_break(doc)

    # =========================================================================
    # REFERÊNCIAS
    # =========================================================================
    add_heading_custom(doc, "REFERÊNCIAS", 1)
    refs = [
        "BRASIL. Lei nº 13.709, de 14 de agosto de 2018. Lei Geral de Proteção de Dados Pessoais (LGPD). Diário Oficial da União: Brasília, DF, 15 ago. 2018.",
        "BROWN, Tom et al. Language models are few-shot learners. In: ADVANCES IN NEURAL INFORMATION PROCESSING SYSTEMS (NeurIPS), 2020.",
        "BURKE, Robin. Hybrid recommender systems: survey and experiments. User Modeling and User-Adapted Interaction, v. 12, p. 331–370, 2002.",
        "DEVLIN, Jacob et al. BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding. In: NAACL-HLT, 2019.",
        "GAO, Tianyu; YAO, Xingcheng; CHEN, Danqi. SimCSE: Simple Contrastive Learning of Sentence Embeddings. In: EMNLP, 2021.",
        "GOODFELLOW, Ian; BENGIO, Yoshua; COURVILLE, Aaron. Deep Learning. Cambridge, MA: MIT Press, 2016.",
        "HAIRANI; MUJAHID, Ahmad. Implementation of content-based filtering in the thesis topic recommendation system for informatics students. Sistemasi / STMS, v. 11, n. 3, 2022. DOI: 10.32520/stmsi.v11i3.2003.",
        "LIU, Yue; HU, Tao et al. Scientific Reports, 2025. DOI: 10.1038/s41598-025-00388-6.",
        "MIAO, Fengchun; HOLMES, Wayne. Guidance for generative AI in education and research. Paris: UNESCO, 2023. DOI: 10.54675/EWZM9535.",
        "RICCI, Francesco; ROKACH, Lior; SHAPIRA, Bracha (eds.). Recommender Systems Handbook. 2. ed. Springer, 2015.",
        "RUSSELL, Stuart; NORVIG, Peter. Artificial Intelligence: A Modern Approach. 4. ed. Pearson, 2020.",
        "SÁNCHEZ-ANGUIX, Víctor et al. Student-supervisor allocation with preferences and soft constraints. Applied Soft Computing, 2019. DOI: 10.1016/j.asoc.2018.11.049.",
        "SANTOS. ePrint – University of Glasgow, 2026. Disponível em: repositório eprints institucional.",
        "SAPTONO, R. et al. In: International Conference on Advanced Computer Science and Information Systems (ICACSIS), 2018.",
        "ŞIMŞEK, A. et al. Expert Systems with Applications (ESWA), 2021. DOI: 10.1016/j.eswa.2021.116068.",
        "VASWANI, Ashish et al. Attention is all you need. In: Advances in Neural Information Processing Systems (NeurIPS), 2017.",
        "WANG et al. Frontiers in Education, 2025. DOI: 10.3389/feduc.2025.1673956.",
        "WIJANTO et al. Journal of Information Systems Engineering and Business Intelligence, v. 6, n. 2, p. 143–150, 2020. DOI: 10.20473/jisebi.6.2.143-150.",
    ]
    for r in refs:
        add_ref(doc, r)

    add_para(
        doc,
        "Nota: as referências acima seguem formatação ABNT aproximada e devem ser "
        "ajustadas ao padrão exigido pela [INSTITUIÇÃO], com conferência de páginas, "
        "traduções de título e acesso online quando couber.",
        first_indent=True,
        italic=True,
    )

    doc.save(OUT)
    return OUT


if __name__ == "__main__":
    path = generate()
    print(path)
