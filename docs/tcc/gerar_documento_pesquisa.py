# -*- coding: utf-8 -*-
"""Gera rascunho de documento de pesquisa (TCC) do Thesium com referências reais."""
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


OUT = Path(__file__).resolve().parent / "Thesium_Documento_Pesquisa_TCC.docx"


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


def add_para(doc, text, *, first_indent=True, bold=False, italic=False, align="justify", space_after=8):
    p = doc.add_paragraph()
    if align == "justify":
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    elif align == "center":
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "right":
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(space_after)
    if first_indent:
        pf.first_line_indent = Cm(1.25)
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


def main():
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Cm(3)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(3)
    section.right_margin = Cm(2)

    # ---- CAPA ----
    for _ in range(2):
        doc.add_paragraph()
    add_para(doc, "[NOME DA INSTITUIÇÃO]", first_indent=False, align="center", bold=True)
    add_para(doc, "[CURSO / DEPARTAMENTO]", first_indent=False, align="center")
    for _ in range(3):
        doc.add_paragraph()
    add_para(doc, "[NOME DO(S) AUTOR(ES)]", first_indent=False, align="center", bold=True)
    for _ in range(3):
        doc.add_paragraph()
    add_para(
        doc,
        "THESIUM: plataforma de gestão acadêmica de TCC com matching assistido por "
        "inteligência artificial entre grupos de trabalho e orientadores",
        first_indent=False,
        align="center",
        bold=True,
    )
    add_para(
        doc,
        "Documento de pesquisa / rascunho de monografia (Trabalho de Conclusão de Curso)",
        first_indent=False,
        align="center",
        italic=True,
    )
    for _ in range(4):
        doc.add_paragraph()
    add_para(doc, "[CIDADE] – [UF]", first_indent=False, align="center")
    add_para(doc, "2026", first_indent=False, align="center")
    doc.add_page_break()

    # ---- NOTA ----
    add_heading_custom(doc, "Nota sobre este documento", 1)
    add_para(
        doc,
        "Este arquivo é um rascunho estruturado de documento de pesquisa alinhado ao "
        "produto Thesium (ERP acadêmico de gestão de TCC com matching assistido por IA). "
        "Os campos entre colchetes devem ser preenchidos pela equipe. As referências "
        "bibliográficas listadas ao final correspondem a publicações reais identificadas "
        "em bases acadêmicas (DOI / periódicos indexados). Recomenda-se revisar citações "
        "no texto original e ajustar o formato ABNT da instituição antes da entrega final.",
    )
    doc.add_page_break()

    # ---- RESUMO ----
    add_heading_custom(doc, "Resumo", 1)
    add_para(
        doc,
        "A alocação de orientadores a trabalhos de conclusão de curso (TCC) é uma decisão "
        "recorrente e crítica no ensino superior: o desalinhamento entre tema do estudante "
        "(ou grupo) e expertise docente tende a degradar a qualidade da supervisão, atrasar "
        "a conclusão e gerar insatisfação. Na prática, o processo ainda é frequentemente "
        "manual, dependente da memória institucional do coordenador e pouco transparente. "
        "Este trabalho apresenta o Thesium, uma plataforma web de gestão do ciclo de TCC "
        "que integra cadastro acadêmico, formação de grupos, propostas, anexos, pareceres "
        "e um motor de matching assistido por inteligência artificial. O matching produz "
        "um ranking ponderado de professores elegíveis a partir de critérios de temática, "
        "tecnologias, área, experiência, disponibilidade e balanceamento de carga, "
        "preservando a decisão final sob responsabilidade do coordenador (human-in-the-loop). "
        "O documento discute o problema, o referencial teórico e trabalhos relacionados "
        "sobre sistemas de recomendação de orientadores e alocação estudante–supervisor, "
        "além de descrever a arquitetura proposta e as contribuições esperadas.",
    )
    add_para(
        doc,
        "Palavras-chave: Trabalho de Conclusão de Curso; sistemas de recomendação; "
        "matching estudante–orientador; inteligência artificial; gestão acadêmica; "
        "apoio à decisão.",
        first_indent=False,
        italic=True,
    )

    add_heading_custom(doc, "Abstract", 1)
    add_para(
        doc,
        "Assigning thesis supervisors is a recurring and critical decision in higher "
        "education: misalignment between the student (or group) topic and faculty expertise "
        "often harms supervision quality, delays completion, and reduces satisfaction. "
        "In practice, the process remains largely manual, reliant on coordinators’ "
        "institutional memory, and insufficiently transparent. This work presents Thesium, "
        "a web platform for managing the undergraduate thesis lifecycle that integrates "
        "academic registries, group formation, proposals, document attachments, feedback, "
        "and an AI-assisted matching engine. Matching produces a weighted ranking of "
        "eligible supervisors based on thematic fit, technologies, research area, experience, "
        "availability, and workload balance, while keeping the final decision with the "
        "coordinator (human-in-the-loop). The document discusses the problem, related work "
        "on supervisor recommender systems and student–supervisor allocation, and describes "
        "the proposed architecture and expected contributions.",
    )
    add_para(
        doc,
        "Keywords: undergraduate thesis; recommender systems; student–supervisor matching; "
        "artificial intelligence; academic management; decision support.",
        first_indent=False,
        italic=True,
    )
    doc.add_page_break()

    # ---- 1 INTRO ----
    add_heading_custom(doc, "1 Introdução", 1)
    add_para(
        doc,
        "O Trabalho de Conclusão de Curso (TCC) é etapa formativa central em cursos de "
        "graduação, especialmente em Ciência da Computação e áreas afins. Nessa etapa, "
        "o estudante (individualmente ou em grupo) elabora um projeto sob orientação "
        "docente. A literatura e a prática institucional convergem no ponto de que a "
        "qualidade e o alinhamento da orientação influenciam engajamento, feedback e "
        "percepção de sucesso (WANG et al., 2025; SÁNCHEZ-ANGUIX et al., 2019).",
    )
    add_para(
        doc,
        "Apesar disso, a designação de orientadores permanece, em muitas instituições, "
        "um processo artesanal: planilhas, e-mails e negociações informais. Estudos sobre "
        "recomendação de supervisores apontam que a seleção manual é demorada, sujeita a "
        "vieses e propensa a erros quando o volume de propostas e o número de docentes "
        "crescem (WIJANTO; RACHMADIANY; KARNALIM, 2020; HAIRANI; MUJAHID, 2022).",
    )
    add_para(
        doc,
        "Paralelamente, a literatura de otimização e apoio à decisão trata a alocação "
        "estudante–supervisor como problema multiobjetivo, envolvendo preferências "
        "bilaterais, cotas de orientação e equilíbrio de carga (SÁNCHEZ-ANGUIX et al., "
        "2019; ŞIMŞEK, 2021). Esse conjunto de trabalhos reforça a oportunidade de "
        "sistemas computacionais que apoiem — sem substituir — a coordenação acadêmica.",
    )
    add_para(
        doc,
        "Neste contexto, o Thesium propõe integrar gestão operacional do ciclo de TCC "
        "com um motor de matching assistido por IA. Em vez de automatizar a alocação "
        "final, o sistema gera sugestões ranqueadas e justificadas; o coordenador "
        "aprova ou rejeita, mantendo accountability institucional.",
    )

    # ---- 2 PROBLEMA ----
    add_heading_custom(doc, "2 Problema de pesquisa e justificativa", 1)
    add_heading_custom(doc, "2.1 Problema", 2)
    add_para(
        doc,
        "Como apoiar, de forma transparente e auditável, a recomendação de orientadores "
        "a grupos de TCC, considerando aderência temática/tecnológica, áreas de pesquisa, "
        "disponibilidade docente e balanceamento de carga, sem retirar a decisão final "
        "do coordenador acadêmico?",
    )
    add_heading_custom(doc, "2.2 Justificativa", 2)
    add_para(
        doc,
        "A justificativa é prática e científica. Do ponto de vista prático, instituições "
        "enfrentam picos de demanda no calendário de TCC, assimetria de informação entre "
        "alunos e professores, e risco de sobrecarregar poucos docentes “populares”. "
        "Do ponto de vista científico, há uma linha consolidada de sistemas de "
        "recomendação de orientadores baseada em similaridade de conteúdo "
        "(WIJANTO; RACHMADIANY; KARNALIM, 2020; HAIRANI; MUJAHID, 2022) e outra de "
        "alocação ótima/estável com restrições de capacidade (SÁNCHEZ-ANGUIX et al., "
        "2019; ŞIMŞEK, 2021). O Thesium dialoga com ambas: recomenda com critérios "
        "explicáveis e operacionaliza o fluxo em um ERP acadêmico completo.",
    )

    # ---- 3 OBJETIVOS ----
    add_heading_custom(doc, "3 Objetivos", 1)
    add_heading_custom(doc, "3.1 Objetivo geral", 2)
    add_para(
        doc,
        "Desenvolver e descrever uma plataforma de gestão de TCC com matching assistido "
        "por inteligência artificial que produza rankings de orientadores elegíveis e "
        "preserve a decisão humana do coordenador.",
    )
    add_heading_custom(doc, "3.2 Objetivos específicos", 2)
    for item in [
        "Mapear o ciclo de TCC (grupos, propostas, documentos, pareceres, alocação) e modelar requisitos de software.",
        "Implementar motor de scoring com notas parciais e pesos configuráveis (temática, tecnologias, área, experiência, disponibilidade, balanceamento).",
        "Integrar avaliação semântica via modelo de linguagem (quando disponível) com fallback heurístico local.",
        "Garantir rastreabilidade: justificativas, status de sugestões, decisões de aprovação/rejeição e notificações.",
        "Situar a proposta diante da literatura de recomendação de orientadores e de alocação estudante–supervisor.",
    ]:
        p = doc.add_paragraph(style="List Bullet")
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        run = p.add_run(item)
        set_run_font(run)

    # ---- 4 REFERENCIAL ----
    add_heading_custom(doc, "4 Referencial teórico", 1)
    add_heading_custom(doc, "4.1 Sistemas de recomendação", 2)
    add_para(
        doc,
        "Sistemas de recomendação buscam estimar a utilidade de itens para usuários a "
        "partir de conteúdo, comportamento ou relações (RICCI; ROKACH; SHAPIRA, 2015). "
        "No domínio acadêmico, o “item” pode ser um docente (ou um par tema–docente) e "
        "o “usuário” um estudante ou grupo com proposta textual. Abordagens content-based "
        "são naturais quando há texto de propostas e perfis de pesquisa (publicações, "
        "áreas, palavras-chave).",
    )
    add_heading_custom(doc, "4.2 Matching estudante–orientador", 2)
    add_para(
        doc,
        "Wijanto, Rachmadiany e Karnalim (2020) propõem um recommender de supervisor de "
        "tese que recebe a proposta do estudante e ranqueia docentes pela similaridade "
        "cosseno entre a proposta e publicações prévias do professor, em um modelo de "
        "espaço vetorial. Hairani e Mujahid (2022) aplicam TF–IDF e cosseno a documentos "
        "de monografias, reportando acurácia de 91,3% em estudo de caso. Wang et al. "
        "(2025) avançam para embeddings com BERT e SimCSE (modelo AVRD), avaliando "
        "recomendação de advisors com dados de questionário e comparação a baselines "
        "clássicos e a LLMs comerciais.",
    )
    add_para(
        doc,
        "Além da similaridade textual, a alocação envolve restrições operacionais. "
        "Sánchez-Anguix et al. (2019) formulam um algoritmo genético multiobjetivo "
        "quase Pareto-ótimo considerando preferências bilaterais, cotas mínimas/máximas "
        "e equilíbrio de carga. Şimşek (2021) apresenta ferramenta de apoio à decisão "
        "para alocação estável pós-graduação, com parâmetro de trade-off entre "
        "estratégias. Esses trabalhos justificam incluir disponibilidade e "
        "balanceamento no score do Thesium, e não apenas aderência temática.",
    )
    add_heading_custom(doc, "4.3 Modelos de linguagem e apoio à decisão", 2)
    add_para(
        doc,
        "Arquiteturas Transformer (VASWANI et al., 2017) e modelos pré-treinados como "
        "BERT (DEVLIN et al., 2019) popularizaram representações semânticas densas para "
        "texto. No Thesium, quando há chave de API configurada, um modelo de linguagem "
        "é solicitado a atribuir notas parciais (temática, tecnologias, experiência) e "
        "uma justificativa em linguagem natural; notas de área, vagas e carga permanecem "
        "determinísticas. Sem API (ou em falha/quota), aplica-se heurística lexical "
        "(sobreposição de termos / Jaccard). Em ambos os casos, o score final é "
        "ponderado e a decisão de alocação permanece humana — alinhada à ideia de "
        "sistemas de apoio à decisão, não de automação completa (ŞIMŞEK, 2021).",
    )

    # ---- 5 TRABALHOS RELACIONADOS ----
    add_heading_custom(doc, "5 Trabalhos relacionados", 1)
    add_para(
        doc,
        "A Tabela conceitual a seguir organiza contribuições próximas e o posicionamento "
        "do Thesium.",
        first_indent=False,
    )

    table = doc.add_table(rows=6, cols=3)
    table.style = "Table Grid"
    headers = ("Trabalho", "Enfoque", "Relação com o Thesium")
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for p in cell.paragraphs:
            for r in p.runs:
                set_run_font(r, size=10, bold=True)

    rows = [
        (
            "Wijanto et al. (2020)",
            "IR + cosseno sobre publicações × proposta",
            "Inspira ranking por aderência de conteúdo; Thesium adiciona pesos multi-critério e workflow institucional.",
        ),
        (
            "Hairani; Mujahid (2022)",
            "TF–IDF + cosseno em títulos/documentos de TCC",
            "Baseline clássico de similaridade; Thesium usa LLM ou Jaccard + critérios de capacidade.",
        ),
        (
            "Wang et al. (2025) – AVRD",
            "BERT + SimCSE para recomendação de advisors",
            "Mostra ganho de embeddings modernos; Thesium usa LLM via API com fallback e UI de decisão.",
        ),
        (
            "Sánchez-Anguix et al. (2019)",
            "GA multiobjetivo com cotas e preferências",
            "Fundamenta inclusão de carga/vagas; Thesium não resolve otimização global, mas ranqueia e deixa o coordenador decidir.",
        ),
        (
            "Şimşek (2021)",
            "DSS de alocação com trade-offs",
            "Reforça papel do decisor; Thesium materializa DSS no ciclo completo (proposta → match → alocação).",
        ),
    ]
    for ri, row in enumerate(rows, start=1):
        for ci, val in enumerate(row):
            cell = table.rows[ri].cells[ci]
            cell.text = val
            for p in cell.paragraphs:
                for r in p.runs:
                    set_run_font(r, size=9)

    doc.add_paragraph()
    add_para(
        doc,
        "Em síntese, a lacuna explorada pelo Thesium não é apenas “mais um algoritmo de "
        "similaridade”, e sim a integração de matching explicável a um ERP acadêmico "
        "(grupos, convites, propostas, documentos, notificações e alocação), com "
        "princípio explícito: a IA sugere; o coordenador decide.",
    )

    # ---- 6 PROPOSTA ----
    add_heading_custom(doc, "6 Proposta: plataforma Thesium", 1)
    add_heading_custom(doc, "6.1 Visão geral", 2)
    add_para(
        doc,
        "O Thesium é um sistema web composto por: (i) frontend Angular; (ii) API .NET 8 "
        "com arquitetura em camadas (Domain, Application, Infrastructure); (iii) banco "
        "relacional SQL Server. Perfis principais: Aluno, Professor, Coordenador e Admin.",
    )
    add_heading_custom(doc, "6.2 Fluxo do ciclo de TCC", 2)
    for item in [
        "Aluno cria grupo de TCC e convida colegas (convite com aceite/recusa).",
        "Grupo elabora proposta (problema, objetivos, resumo, área, tecnologias) e pode anexar documento (PDF/DOCX).",
        "Professor e coordenação analisam proposta (leitura, download, comentários).",
        "Coordenador aciona o matching: o sistema avalia professores elegíveis e gera Top-N sugestões.",
        "Coordenador aprova uma sugestão (cria alocação, notifica envolvidos) ou rejeita e pode reprocessar.",
    ]:
        p = doc.add_paragraph(style="List Number")
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        run = p.add_run(item)
        set_run_font(run)

    add_heading_custom(doc, "6.3 Motor de matching", 2)
    add_para(
        doc,
        "Entradas do grupo: título, tema, resumo, palavras-chave e, quando existir, "
        "dados da proposta (tecnologias, área principal, objetivos). Entradas do "
        "professor: biografia, palavras-chave, áreas, tecnologias, vagas disponíveis "
        "e carga atual de orientações. Elegibilidade: aceita orientação, possui vagas "
        "e usuário ativo.",
    )
    add_para(
        doc,
        "Notas parciais (0–100) e pesos padrão: Temática 40%; Tecnologias 25%; Área 15%; "
        "Experiência 10%; Disponibilidade 5%; Balanceamento 5%. O score final é a soma "
        "ponderada. Os pesos podem ser ajustados via configuração (MatchPesos). "
        "Área, disponibilidade e balanceamento são calculados localmente; temática, "
        "tecnologias e experiência podem vir de LLM ou da heurística. As sugestões "
        "persistem com justificativa e JSON de notas parciais para auditoria e UI.",
    )
    add_heading_custom(doc, "6.4 Aspectos de engenharia de software", 2)
    add_para(
        doc,
        "Do ponto de vista de ES, a solução adota CQRS leve com MediatR, validação "
        "FluentValidation, autenticação JWT por perfil, migrations EF Core e seed "
        "demonstrativo. Anexos de proposta usam armazenamento em disco local em "
        "desenvolvimento, com caminho natural para object storage (ex.: Amazon S3) "
        "em produção. Segredos (JWT, API de LLM) devem residir em variáveis de "
        "ambiente ou cofre de segredos na nuvem.",
    )

    # ---- 7 METODOLOGIA ----
    add_heading_custom(doc, "7 Metodologia de desenvolvimento", 1)
    add_para(
        doc,
        "A pesquisa e o desenvolvimento seguem abordagem aplicada, de natureza "
        "tecnológica, com ciclo iterativo: levantamento de requisitos do domínio TCC; "
        "prototipação do domínio e das APIs; implementação do matching; validação "
        "funcional com massa demo; e redação do referencial. Para avaliação futura "
        "recomenda-se: (a) estudo com coordenadores (usabilidade e utilidade percebida); "
        "(b) comparação offline entre ranking heurístico e ranking com LLM em um "
        "conjunto rotulado de “bons pares” tema–professor; (c) métricas clássicas de "
        "recomendação (precision@k, MAP), no espírito de Wijanto et al. (2020) e "
        "Hairani e Mujahid (2022).",
    )

    # ---- 8 RESULTADOS ESPERADOS ----
    add_heading_custom(doc, "8 Resultados esperados e contribuições", 1)
    for item in [
        "Artefato de software utilizável (Thesium) cobrindo o ciclo TCC além do algoritmo isolado.",
        "Matching multi-critério explicável, com fallback robusto quando a API de LLM falha.",
        "Princípio human-in-the-loop alinhado a DSS acadêmicos (Şimşek, 2021).",
        "Base documental que articula a engenharia do produto à literatura internacional de supervisor recommendation e student–supervisor allocation.",
    ]:
        p = doc.add_paragraph(style="List Bullet")
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        run = p.add_run(item)
        set_run_font(run)

    # ---- 9 LIMITAÇÕES ----
    add_heading_custom(doc, "9 Limitações e trabalhos futuros", 1)
    add_para(
        doc,
        "Limitações atuais incluem dependência de provedor externo de LLM (custo, "
        "quota, latência), necessidade de avaliação empírica formal com usuários reais, "
        "e ausência — nesta versão — de otimização global multi-grupo (como em "
        "Sánchez-Anguix et al., 2019). Trabalhos futuros: embeddings locais (ex.: "
        "modelos open-source via Ollama), matching estável multiobjetivo, uso de "
        "publicações reais dos docentes (como em Wijanto et al., 2020), e estudo "
        "controlado de impacto na satisfação com a orientação.",
    )

    # ---- 10 CONCLUSÃO ----
    add_heading_custom(doc, "10 Considerações finais", 1)
    add_para(
        doc,
        "A alocação de orientadores de TCC é um problema social e computacional: exige "
        "aderência temática, justiça de carga e legitimidade institucional. A literatura "
        "oferece tanto recommenders baseados em similaridade textual quanto modelos de "
        "otimização com restrições. O Thesium combina essas ideias em uma plataforma "
        "de gestão, com matching assistido por IA e decisão final humana. Espera-se "
        "que o sistema reduza atrito operacional e aumente a transparência do processo, "
        "sem pretender substituir o juízo acadêmico do coordenador.",
    )
    doc.add_page_break()

    # ---- REFERÊNCIAS ----
    add_heading_custom(doc, "Referências", 1)
    add_para(
        doc,
        "Formatação aproximada ABNT NBR 6023. Verifique DOIs e páginas no texto original "
        "antes da versão de depósito.",
        first_indent=False,
        italic=True,
        space_after=12,
    )

    refs = [
        "DEVLIN, J. et al. BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding. In: CONFERENCE OF THE NORTH AMERICAN CHAPTER OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS (NAACL-HLT), 2019, Minneapolis. Proceedings [...]. Stroudsburg: ACL, 2019. p. 4171–4186. DOI: https://doi.org/10.18653/v1/N19-1423.",
        "HAIRANI, H.; MUJAHID, M. Recommendations of Thesis Supervisor using the Cosine Similarity Method. Sistemasi: Jurnal Sistem Informasi, v. 11, n. 3, p. 646–654, 2022. DOI: https://doi.org/10.32520/stmsi.v11i3.2003.",
        "RICCI, F.; ROKACH, L.; SHAPIRA, B. (ed.). Recommender Systems Handbook. 2. ed. New York: Springer, 2015. DOI: https://doi.org/10.1007/978-1-4899-7637-6.",
        "SÁNCHEZ-ANGUIX, V.; CHALUMURI, R.; AYDOĞAN, R.; JULIÁN, V. A near Pareto optimal approach to student–supervisor allocation with two sided preferences and workload balance. Applied Soft Computing, v. 76, p. 1–15, 2019. DOI: https://doi.org/10.1016/j.asoc.2018.11.049.",
        "ŞIMŞEK, A. B. A decision support tool for the student–supervisor allocation problem of postgraduate programs. Expert Systems with Applications, v. 187, 116068, 2022. DOI: https://doi.org/10.1016/j.eswa.2021.116068. (Disponível online 2021).",
        "VASWANI, A. et al. Attention is all you need. In: ADVANCES IN NEURAL INFORMATION PROCESSING SYSTEMS (NeurIPS), 30., 2017. Proceedings [...]. 2017. p. 5998–6008. Disponível em: https://papers.nips.cc/paper/7181-attention-is-all-you-need. Acesso em: 9 ago. 2026.",
        "WANG, X.; ZHOU, J.; JIAN, L.; YIN, Y.; LI, L. Empowering college students to select ideal advisors: a text-based recommendation model. Frontiers in Education, v. 10, 1673956, 2025. DOI: https://doi.org/10.3389/feduc.2025.1673956.",
        "WIJANTO, M. C.; RACHMADIANY, R.; KARNALIM, O. Thesis Supervisor Recommendation with Representative Content and Information Retrieval. Journal of Information Systems Engineering and Business Intelligence, v. 6, n. 2, p. 143–150, 2020. DOI: https://doi.org/10.20473/jisebi.6.2.143-150.",
        # Referências adicionais reais para aprofundamento
        "LIU, X.; YUE, Q.; HU, B.; TAO, Y. Graduate students and supervisors matching decision-making considering stability-based fairness based on TOPSIS and grey correlation degrees. Scientific Reports, 2025. DOI: https://doi.org/10.1038/s41598-025-00388-6.",
        "SANTOS, A. Improving Student–Supervisor Matching: Educational Gains from a Data-Driven Approach. Working paper. Adam Smith Business School, University of Glasgow, 2026. Disponível em: https://eprints.gla.ac.uk/371235/. Acesso em: 9 ago. 2026.",
        "SAPTONO, R. et al. Examiners recommendation system at proposal seminar of undergraduate thesis by using content-based filtering. In: INTERNATIONAL CONFERENCE ON ADVANCED COMPUTER SCIENCE AND INFORMATION SYSTEMS (ICACSIS), 2018. Proceedings [...]. IEEE, 2018. p. 265–269. DOI: https://doi.org/10.1109/ICACSIS.2018.8618224.",
        "GAO, T.; YAO, X.; CHEN, D. SimCSE: Simple Contrastive Learning of Sentence Embeddings. In: EMPIRICAL METHODS IN NATURAL LANGUAGE PROCESSING (EMNLP), 2021. Proceedings [...]. ACL, 2021. p. 6894–6910. DOI: https://doi.org/10.18653/v1/2021.emnlp-main.552.",
        "BURKE, R. Hybrid recommender systems: Survey and experiments. User Modeling and User-Adapted Interaction, v. 12, n. 4, p. 331–370, 2002. DOI: https://doi.org/10.1023/A:1021240731435.",
    ]
    for r in refs:
        add_ref(doc, r)

    doc.add_paragraph()
    add_heading_custom(doc, "Anexo A — Links úteis das referências principais", 1)
    links = [
        "Wijanto et al. (2020): https://doi.org/10.20473/jisebi.6.2.143-150",
        "Hairani; Mujahid (2022): https://doi.org/10.32520/stmsi.v11i3.2003",
        "Wang et al. (2025): https://doi.org/10.3389/feduc.2025.1673956",
        "Sánchez-Anguix et al. (2019): https://doi.org/10.1016/j.asoc.2018.11.049",
        "Şimşek (ESWA): https://doi.org/10.1016/j.eswa.2021.116068",
        "Devlin et al. BERT (2019): https://doi.org/10.18653/v1/N19-1423",
        "Vaswani et al. (2017): https://papers.nips.cc/paper/7181-attention-is-all-you-need",
    ]
    for link in links:
        p = doc.add_paragraph(style="List Bullet")
        run = p.add_run(link)
        set_run_font(run, size=11)

    doc.save(OUT)
    print(f"Wrote: {OUT}")


if __name__ == "__main__":
    main()
