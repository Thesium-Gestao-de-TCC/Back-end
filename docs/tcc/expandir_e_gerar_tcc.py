# -*- coding: utf-8 -*-
"""
Expande o gerador do TCC com parágrafos adicionais por seção e regenera o DOCX.
"""
from __future__ import annotations

import gerar_tcc_completo as g
from mais_expansoes import EXTRA

# Parágrafos extras inseridos automaticamente após cada heading (chave = texto exato do heading)
EXPANSOES: dict[str, list[str]] = {
    "1.1 Contextualização": [
        "A transformação digital nas instituições de ensino superior não se restringe à "
        "adoção de ambientes virtuais de aprendizagem. Ela reorganiza processos "
        "administrativos, fluxos de comunicação e mecanismos de apoio à pesquisa. "
        "Sistemas acadêmicos passam a concentrar dados de matrícula, desempenho, "
        "produção científica e, progressivamente, evidências do percurso formativo. "
        "Nesse ecossistema informacional, decisões que antes dependiam apenas de "
        "conhecimento tácito — como a indicação de um orientador — tornam-se "
        "candidatas naturais a apoio computacional, desde que preservada a autonomia "
        "pedagógica dos atores humanos.",
        "O crescimento da Inteligência Artificial nas últimas décadas deslocou o eixo "
        "das aplicações educacionais de sistemas especialistas rígidos para modelos "
        "capazes de aprender padrões a partir de dados. Mais recentemente, a chamada "
        "IA Generativa popularizou interfaces conversacionais e capacidades de síntese "
        "textual acessíveis a não especialistas. Essa popularização, documentada em "
        "orientações internacionais como as da UNESCO (Miao & Holmes, 2023), amplia "
        "tanto oportunidades quanto riscos: se, por um lado, torna viável analisar "
        "grandes volumes de texto acadêmico, por outro exige governança, transparência "
        "e supervisão humana.",
        "No ensino superior brasileiro, o Trabalho de Conclusão de Curso concentra "
        "tensões típicas do fim do ciclo formativo: prazos rígidos, heterogeneidade de "
        "temas, desigualdade de acesso a redes informais de docentes e sobrecarga de "
        "coordenação. A literatura sobre supervisão acadêmica associa aderência "
        "temática a melhores percepções de feedback e experiência (Santos, 2026). "
        "Logo, melhorar a correspondência projeto–orientador não é apenas eficiência "
        "administrativa; é também qualidade pedagógica.",
    ],
    "1.2 Problema de pesquisa": [
        "Em muitos cursos, o estudante escolhe o orientador por proximidade pessoal, "
        "por indicação de colegas ou por uma leitura superficial de linhas de pesquisa "
        "publicadas em páginas institucionais desatualizadas. O coordenador, por sua "
        "vez, tenta equilibrar preferências, capacidades e cotas, muitas vezes em "
        "planilhas. Esse arranjo funciona em turmas pequenas, mas degrada quando o "
        "número de propostas cresce e quando a especialização docente se fragmenta "
        "em subáreas.",
        "Métodos baseados apenas em palavras-chave falham quando o estudante descreve "
        "o problema com vocabulário distinto do currículo do professor — fenômeno "
        "clássico de mismatch lexical. A análise puramente manual, embora rica em "
        "contexto, não escala e dificilmente documenta critérios. Assim, o problema "
        "não é substituir o coordenador, e sim reduzir assimetria informacional e "
        "tornar explícitos os sinais de compatibilidade usados na decisão.",
    ],
    "1.4 Justificativa": [
        "Do ponto de vista dos estudantes, a dificuldade em identificar orientadores "
        "adequados pode gerar abandono de temas, retrabalho e atraso na conclusão. "
        "Do ponto de vista docente, alocações desalinhadas aumentam o custo cognitivo "
        "da supervisão e reduzem a sinergia com a agenda de pesquisa do professor. "
        "Para a instituição, processos opacos dificultam auditoria, equidade e "
        "planejamento de capacidade de orientação.",
        "Cientificamente, o tema situa-se na interseção entre sistemas de "
        "recomendação, PLN e apoio à decisão em educação — áreas com literatura "
        "crescente, porém ainda com lacunas quando se exige integração a um fluxo "
        "operacional completo de TCC (grupos, propostas, documentos, pareceres e "
        "alocação formal), e não apenas um protótipo isolado de similaridade.",
    ],
    "2.1 Inteligência Artificial": [
        "Historicamente, a IA transitou por ciclos de entusiasmo e frustração "
        "(os chamados “invernos da IA”), associados a limites de dados, computação "
        "e formalismos. A fase simbólica privilegiou regras e conhecimento "
        "explicitamente codificado; a fase estatística e conexionista privilegiou "
        "aprendizado a partir de exemplos. O Thesium herda sobretudo a segunda "
        "tradição, ao tratar textos acadêmicos como sinais a serem interpretados, "
        "mas mantém regras simbólicas institucionais (elegibilidade, vagas, status).",
        "Russell e Norvig organizam a discussão em termos de agentes racionais e "
        "ambientes. Em processos acadêmicos, o “ambiente” inclui normas internas, "
        "calendários, assimetrias de poder e preferências não declaradas. Por isso, "
        "qualquer agente de recomendação deve ser avaliado não só por acurácia "
        "offline, mas por adequação sociotécnica — aceitação, explicabilidade e "
        "possibilidade de contestação da sugestão.",
        "Aplicações contemporâneas de IA na educação abrangem desde detecção de "
        "risco de evasão até geração de feedback formativo. O matching de "
        "orientadores é uma aplicação de decisão assistida: o sistema reduz o "
        "espaço de busca e evidencia critérios; o humano valida ou corrige. Essa "
        "divisão de papéis é coerente com recomendações de governança que "
        "privilegiam agência humana (Miao & Holmes, 2023).",
    ],
    "2.2 Aprendizado de Máquina": [
        "No aprendizado supervisionado, um modelo estima uma função a partir de pares "
        "entrada–saída rotulados. No matching de orientadores, um rótulo ideal seria "
        "“este professor foi o melhor orientador para este projeto”, mas tais rótulos "
        "são caros, enviesados por disponibilidade histórica e raramente "
        "disponibilizados de forma estruturada. Isso limita, no curto prazo, "
        "abordagens puramente supervisionadas de ranqueamento learning-to-rank.",
        "O aprendizado não supervisionado — clustering de temas, redução de "
        "dimensionalidade, descoberta de tópicos — pode ajudar a organizar o espaço "
        "de especialidades docentes. Já o aprendizado por reforço, embora poderoso "
        "em sequências de decisão, exige sinais de recompensa estáveis (por exemplo, "
        "conclusão no prazo, satisfação), o que extrapola o escopo imediato deste "
        "TCC, mas permanece como perspectiva de trabalhos futuros com feedback "
        "longitudinal.",
        "Independentemente do paradigma, o ciclo de ML envolve dados, hipóteses de "
        "modelo, treino/avaliação e monitoramento. No Thesium, parte desse ciclo é "
        "substituída por avaliação sob demanda via LLM e por heurísticas "
        "determinísticas; ainda assim, a disciplina de avaliação (conjuntos de "
        "teste, concordância humana, precisão@k) permanece indispensável para "
        "testar a hipótese do trabalho.",
    ],
    "2.3 Deep Learning": [
        "Redes neurais artificiais aproximam funções complexas por composição de "
        "transformações parametrizadas. O “aprendizado de representações” é a "
        "ideia-chave: em vez de engenheirar manualmente todas as features textuais, "
        "o modelo descobre atributos úteis em camadas intermediárias. Em PLN, isso "
        "viabilizou embeddings densos e arquiteturas capazes de capturar contexto "
        "de longo alcance.",
        "Deep Learning também impõe custos: necessidade de grandes volumes de dados "
        "ou de transferência de aprendizado; sensibilidade a hiperparâmetros; e "
        "dificuldade de explicar decisões internas. Por isso, o Thesium não "
        "treina do zero um modelo de linguagem; apoia-se em modelos pré-treinados "
        "acessíveis por API e complementa com scores locais auditáveis.",
        "Goodfellow, Bengio e Courville enfatizam regularização, generalização e "
        "otimização. No domínio acadêmico, generalizar significa recomendar bem "
        "para temas inéditos e professores com poucos metadados. Estratégias "
        "práticas incluem enriquecer perfis (áreas, tecnologias, biografia) e "
        "evitar dependência exclusiva de um único sinal (por exemplo, só título).",
    ],
    "2.4 Processamento de Linguagem Natural": [
        "A pipeline clássica de PLN inclui normalização, tokenização, remoção de "
        "stopwords, stemming/lemmatização e representação (bolsa de palavras, "
        "TF–IDF, n-gramas). Essas etapas ainda são úteis como baseline e como "
        "fallback: a heurística do Thesium, baseada em sobreposição de tokens, "
        "é deliberadamente simples, transparente e independente de rede.",
        "A compreensão semântica, contudo, exige ir além da contagem de termos. "
        "Dois resumos podem compartilhar poucas palavras e tratar do mesmo "
        "problema; ou compartilhar palavras genéricas (“sistema”, “análise”) sem "
        "afinidade real. Modelos contextuais e embeddings densos buscam capturar "
        "essas nuances, o que motiva a integração com IA Generativa no matching.",
        "No Thesium, o PLN aparece em três momentos: (i) montagem do prompt com "
        "tema do grupo e perfis docentes; (ii) interpretação das notas devolvidas "
        "pelo modelo; (iii) geração/armazenamento de justificativas legíveis. "
        "Mesmo quando o LLM falha, o sistema permanece operacional via heurística, "
        "garantindo continuidade do processo acadêmico.",
    ],
    "2.5 Transformers": [
        "A arquitetura Transformer (Vaswani et al., 2017) substituiu recorrências "
        "por mecanismos de atenção, permitindo paralelismo no treino e modelagem "
        "eficiente de dependências de longo alcance. O self-attention calcula, "
        "para cada posição da sequência, uma combinação ponderada das demais, "
        "aprendendo quais tokens são mutuamente relevantes.",
        "A formulação encoder–decoder original destinava-se à tradução, mas "
        "variantes encoder-only (como BERT) e decoder-only (como GPT) "
        "especializaram-se em compreensão e geração, respectivamente. Essa "
        "família de modelos tornou-se a base dos LLMs contemporâneos utilizados "
        "em produtos e pesquisas.",
        "Para o TCC, o ponto central não é derivar as equações de atenção, e sim "
        "compreender por que Transformers habilitam matching semântico: ao "
        "representar texto em espaços ricos, aproximam descrições lexicalmente "
        "distintas porém conceitualmente próximas — precisamente o tipo de "
        "aderência desejada entre projeto de TCC e expertise docente.",
    ],
    "2.6 Modelos de Linguagem de Grande Escala (LLMs)": [
        "Modelos de linguagem estimam distribuições de probabilidade sobre "
        "sequências de tokens. LLMs escalam essa ideia a bilhões de parâmetros e "
        "corpora massivos. Brown et al. (2020) demonstraram que o GPT-3, com 175 "
        "bilhões de parâmetros, apresenta capacidades few-shot: executar tarefas "
        "a partir de instruções e poucos exemplos no prompt, sem fine-tuning.",
        "BERT (Devlin et al., 2019), embora não generativo no sentido autoregressivo "
        "clássico, estabeleceu pré-treino bidirecional e fine-tuning como paradigma "
        "dominante para compreensão. Trabalhos posteriores de recomendação de "
        "advisors (Wang et al., 2025) exploram BERT e contrastive learning "
        "(SimCSE) para embeddings de perfis acadêmicos.",
        "Limitações dos LLMs incluem alucinações, sensibilidade ao prompt, vieses "
        "do corpus, custos e dependência de infraestrutura. No Thesium, essas "
        "limitações motivam: (a) scores estruturados em vez de respostas livres "
        "não validadas; (b) pesos e filtros locais; (c) fallback heurístico; "
        "(d) decisão final humana.",
    ],
    "2.7 Inteligência Artificial Generativa": [
        "IA Generativa designa sistemas capazes de produzir novos conteúdos — "
        "texto, imagem, código — a partir de padrões aprendidos. Diferencia-se de "
        "IA discriminativa clássica, mais voltada a classificar ou prever rótulos. "
        "Em texto, a geração ocorre tipicamente por amostragem autoregressiva "
        "condicionada a um prompt.",
        "Prompts bem desenhados funcionam como especificação de tarefa: no "
        "Thesium, o prompt solicita notas 0–100 para critérios e uma justificativa "
        "curta, em JSON. Essa escolha reduz ambiguidade e facilita persistência "
        "estruturada. Ainda assim, a saída generativa deve ser tratada como "
        "hipótese a validar, não como verdade factual automática.",
        "A utilidade da GenAI em processos acadêmicos decorre da capacidade de "
        "ler descrições heterogêneas e sintetizar evidências de compatibilidade "
        "em linguagem natural. Isso apoia coordenadores que precisam explicar "
        "por que um professor aparece no topo do ranking — requisito de "
        "transparência alinhado a boas práticas de governança algorítmica.",
    ],
    "2.8 GenAI na educação": [
        "Miao e Holmes (2023), na orientação da UNESCO, defendem abordagem "
        "centrada no humano para GenAI em educação e pesquisa: proteção de "
        "dados, validação ética e pedagógica, e desenvolvimento de capacidades. "
        "O documento alerta para riscos a equidade, diversidade e agência "
        "humana quando ferramentas são adotadas sem regulação.",
        "Aplicações promissoras incluem tutoria, apoio à escrita, sumarização "
        "bibliográfica e automação administrativa. O matching de orientadores "
        "encaixa-se nesta última categoria: não substitui a relação pedagógica, "
        "mas organiza informação para uma decisão institucional. A distinção "
        "é importante para integridade acadêmica — o sistema não escreve o TCC "
        "do aluno; recomenda supervisão.",
        "Questões éticas recorrentes — plágio assistido, dependência cognitiva, "
        "vieses e vigilância — exigem políticas locais. No Thesium, mitigações "
        "incluem autenticação por perfil, registro de decisões, justificativas "
        "inspecionáveis e princípio explícito human-in-the-loop.",
    ],
    "2.9 Embeddings": [
        "Um embedding é um mapeamento de objetos (tokens, frases, documentos) "
        "para vetores em ℝⁿ. Vetores próximos, segundo uma métrica, correspondem "
        "a itens semanticamente relacionados. Exemplos clássicos incluem word2vec "
        "e GloVe; embeddings contextuais modernos variam com o entorno da palavra.",
        "Considere os títulos “Detecção de fraudes bancárias utilizando redes "
        "neurais” e “Aplicação de Deep Learning para identificação de transações "
        "fraudulentas”. Apesar de vocabulários distintos, um bom embedding "
        "posiciona ambos em regiões próximas do espaço, refletendo o mesmo "
        "problema de pesquisa. Essa propriedade é o coração semântico do matching.",
        "No Thesium atual, embeddings densos podem ser internalizados pelo LLM "
        "durante a avaliação, enquanto a heurística local opera em espaço de "
        "tokens. Uma evolução natural — prevista em trabalhos futuros — é "
        "materializar embeddings explícitos (incluindo modelos locais) e "
        "persistir vetores para busca eficiente em larga escala.",
    ],
    "2.10 Similaridade semântica e similaridade de cosseno": [
        "A similaridade de cosseno mede o cosseno do ângulo entre dois vetores, "
        "independendo parcialmente da magnitude. Valores próximos de 1 indicam "
        "forte alinhamento direcional. Em recuperação de informação e "
        "recomendação content-based, cosseno sobre TF–IDF ou embeddings é "
        "amplamente utilizado (Wijanto et al., 2020; Hairani & Mujahid, 2022).",
        "O fluxo conceitual do Thesium pode ser descrito assim: o texto do "
        "projeto é transformado em representação; o perfil do professor também; "
        "compara-se a proximidade; agregam-se outros critérios (área, vagas, "
        "carga); produz-se um ranking. A GenAI, quando ativa, contribui "
        "especialmente para notas de temática, tecnologias e experiência, "
        "além da justificativa narrativa.",
        "É preciso cautela: similaridade alta não implica automaticidade da "
        "orientação. Preferências pessoais, conflitos de interesse e políticas "
        "de departamento podem sobrepor o sinal semântico. Por isso o ranking "
        "é input à deliberação, não output vinculante.",
    ],
    "2.11 Sistemas de recomendação": [
        "Sistemas de recomendação estimam utilidade de itens para usuários "
        "(Ricci, Rokach & Shapira, 2015). Abordagens content-based usam "
        "atributos do item; collaborative filtering usa padrões de "
        "interação; híbridos combinam sinais (Burke, 2002). Em educação, "
        "itens podem ser cursos, materiais, colegas ou, neste trabalho, "
        "docentes candidatos à orientação.",
        "O Thesium interpreta-se como recommender content-based especializado: "
        "o “usuário” é o grupo/projeto; o “item” é o professor elegível; a "
        "utilidade aproxima-se por score multi-critério. Diferencia-se de "
        "recommenders comerciais por restrições duras de capacidade e por "
        "exigência de explicação institucional.",
        "Métricas usuais incluem precision@k, recall@k, MAP e NDCG. A "
        "seção experimental deste TCC prevê comparar rankings sob diferentes "
        "métodos com julgamento humano, evitando declarar superioridade "
        "antes da coleta de evidências.",
    ],
    "2.12 Sistemas de recomendação na educação": [
        "A literatura reporta recommenders para seleção de cursos, formação "
        "de grupos, indicação de materiais e apoio a carreira. No nicho de "
        "orientação, destacam-se sistemas que comparam propostas a "
        "publicações docentes (Wijanto et al., 2020) ou títulos de trabalhos "
        "prévios (Hairani & Mujahid, 2022), e modelos baseados em embeddings "
        "modernos (Wang et al., 2025).",
        "Há também linha de otimização da alocação sob preferências e cotas "
        "(Sánchez-Anguix et al., 2019; Şimşek, 2021; Liu et al., 2025). "
        "Esses trabalhos mostram que “recomendação” e “alocação ótima” são "
        "problemas relacionados, porém distintos: o primeiro ranqueia "
        "opções; o segundo fecha um matching global. O Thesium, nesta "
        "versão, prioriza recomendação assistida por grupo.",
        "A diferenciação pretendida do Thesium é integrar recomendação "
        "explicável a um ERP do ciclo de TCC — convites, propostas, "
        "anexos, pareceres, notificações e registro de decisão — "
        "fechando o circuito entre insight algorítmico e operação acadêmica.",
    ],
    "2.13 IA em processos acadêmicos": [
        "Além da sala de aula, a IA tem sido explorada em gestão de pesquisa, "
        "triagem de submissões, detecção de plágio e apoio a comitês. Processos "
        "de orientação concentram dados sensíveis e consequências formativas; "
        "por isso demandam padrões elevados de transparência.",
        "Uma tendência relevante é o uso de IA como copiloto administrativo: "
        "resumir propostas, sugerir pareceristas, sinalizar sobrecarga docente. "
        "O Thesium alinha-se a essa tendência ao transformar matching em "
        "serviço auditável dentro da plataforma, e não em experimento "
        "desconectado dos demais fluxos do TCC.",
    ],
    "2.14 Ética, LGPD, privacidade e governança": [
        "A Lei Geral de Proteção de Dados (Lei nº 13.709/2018) estabelece "
        "princípios como finalidade, necessidade, transparência e segurança. "
        "Perfis de alunos e professores, textos de propostas e documentos "
        "anexos são dados pessoais ou informações acadêmicas sensíveis ao "
        "contexto. O tratamento deve ter base legal adequada e medidas "
        "técnicas/organizacionais proporcionais.",
        "Decisões puramente automatizadas que afetem significativamente "
        "indivíduos suscitam debates jurídicos e éticos. O desenho "
        "human-in-the-loop do Thesium mitiga esse risco ao exigir ato "
        "explícito do coordenador para alocar orientador. Mesmo assim, "
        "vieses do modelo podem influenciar a lista apresentada; daí a "
        "importância de exibir notas parciais e permitir rejeição/reprocessamento.",
        "Governança recomendada inclui: controle de acesso por perfil; "
        "logs de geração de match e de decisão; política de retenção de "
        "arquivos; uso de segredos para chaves de API; e, em produção, "
        "avaliação de transferência internacional de dados quando modelos "
        "externos forem acionados.",
    ],
    "4.1 Visão geral": [
        "O Thesium foi concebido como plataforma única para o ciclo de TCC, "
        "evitando que matching, proposta e comunicação vivam em ferramentas "
        "desconectadas. Alunos organizam grupos e propostas; professores "
        "mantêm perfil e analisam documentos; coordenadores disparam matching "
        "e formalizam alocações.",
        "A metáfora norteadora é a de um painel de decisão: a IA prepara "
        "evidências; a coordenação delibera. Essa metáfora guia escolhas de "
        "UX (ranking, notas, justificativa, ações aprovar/rejeitar) e de "
        "persistência (histórico de sugestões e decisões).",
    ],
    "3.1 Caracterização da pesquisa": [
        "A pesquisa aplicada volta-se à produção de conhecimento útil à solução "
        "de problemas concretos. No caso do Thesium, o problema concreto é a "
        "correspondência entre projetos de TCC e orientadores em um fluxo "
        "institucional realista. O artefato de software é, simultaneamente, "
        "meio de investigação e resultado tecnológico.",
        "Do ponto de vista epistemológico, adota-se pragmatismo metodológico: "
        "combina-se fundamentação teórica sólida com prototipação e avaliação "
        "empírica. A hipótese não é “prova matemática”; é proposição testável "
        "sobre aderência relativa entre métodos.",
    ],
    "3.5 Método de avaliação": [
        "A comparação entre condições experimentais deve controlar o conjunto "
        "de projetos e professores, variando apenas o método de produção da "
        "shortlist. Avaliadores devem receber recomendações anonimizadas "
        "quanto ao método (cego simples), sempre que possível.",
        "Além de métricas de ranking, recomenda-se coletar dados qualitativos: "
        "entrevistas curtas com coordenadores sobre confiança na justificativa, "
        "clareza das notas parciais e disposição a adotar o sistema em um "
        "semestre real. Esses dados iluminam a aceitação sociotécnica.",
    ],
    "4.2 Requisitos funcionais e não funcionais": [
        "Os requisitos funcionais cobrem o ciclo completo: autenticação, "
        "cadastros acadêmicos, grupos e convites, propostas e documentos, "
        "comentários, geração de match, aprovação/rejeição e notificações. "
        "Cada requisito liga-se a um ator (aluno, professor, coordenador).",
        "Nos não funcionais, destacam-se segurança (JWT, autorização), "
        "usabilidade (fluxos claros de convite e match), manutenibilidade "
        "(camadas e CQRS leve) e resiliência da integração com LLM. "
        "Desempenho é crítico sobretudo na geração de match com muitos "
        "professores elegíveis.",
    ],
    "4.3 Arquitetura": [
        "A separação em Domain, Application e Infrastructure favorece testes "
        "e evolução do motor de matching sem acoplar regras de negócio a "
        "detalhes de HTTP ou SQL. O frontend consome DTOs estáveis; a API "
        "aplica políticas de autorização por perfil (Aluno, Professor, "
        "Coordenador, Admin).",
        "Em cenários de nuvem, a mesma arquitetura admite substituir "
        "armazenamento local de arquivos por object storage e parametrizar "
        "o endpoint do LLM, preservando contratos de aplicação "
        "(por exemplo, IOpenAiMatchingService / IFileStorage).",
    ],
    "5 MODELO THESIUM DE SEMANTIC MATCHING": [
        "Esta seção formaliza o mecanismo central que materializa a hipótese "
        "do trabalho: combinar sinais semânticos (via GenAI ou heurística) "
        "com restrições operacionais, produzindo ranking e justificativa. "
        "O modelo é deliberadamente híbrido para equilibrar poder expressivo "
        "e robustez operacional.",
        "Entradas do lado do projeto incluem título, tema, resumo, palavras-chave, "
        "objetivos, área e tecnologias da proposta. Entradas do professor "
        "incluem biografia, palavras-chave, áreas, tecnologias, "
        "VagasDisponiveis e carga de orientações. A saída é uma lista "
        "ordenada de SugestaoMatch com score, ranking, notas e texto "
        "explicativo.",
    ],
    "5.1 Entradas do modelo": [
        "A qualidade da entrada condiciona a qualidade do ranking. Propostas "
        "vazias ou genéricas degradam qualquer método semântico. Por isso, "
        "o fluxo do Thesium incentiva preenchimento de problema, objetivos, "
        "resumo, área e tecnologias antes do matching.",
        "Do lado docente, perfis pobres (sem áreas/tecnologias/biografia) "
        "tendem a receber scores baixos ou pouco discriminativos. Políticas "
        "institucionais de atualização cadastral são, portanto, complemento "
        "necessário ao algoritmo.",
    ],
    "5.2 Processamento e representação": [
        "Quando o LLM está disponível, a representação semântica é "
        "internalizada na avaliação solicitada pelo prompt (notas de "
        "temática, tecnologias e experiência). Quando não está, a "
        "representação reduz-se a conjuntos de tokens normalizados e "
        "medidas de sobreposição. Em ambos os casos, área, "
        "disponibilidade e balanceamento permanecem funções determinísticas.",
    ],
    "5.3 Similaridade e notas parciais": [
        "As notas parciais operacionalizam a multi-criterialidade. Em vez de "
        "um único “score opaco”, o coordenador inspeciona temática, "
        "tecnologias, área, experiência, disponibilidade e balanceamento. "
        "Essa decomposição facilita contestação e ajuste fino de pesos "
        "(configuração MatchPesos).",
        "A área é tipicamente Jaccard entre conjuntos nominais; "
        "disponibilidade e balanceamento são funções monotônicas de vagas "
        "e carga. Já temática/tecnologias/experiência concentram o sinal "
        "semântico — locus principal da hipótese GenAI versus keyword.",
    ],
    "5.4 Ranking e filtros": [
        "Filtros de elegibilidade removem professores que não aceitam "
        "orientação, sem vagas ou inativos. O Top-N (configurável) limita "
        "a carga cognitiva do coordenador. Sugestões pendentes anteriores "
        "são substituídas no reprocessamento, preservando histórico "
        "rejeitado quando necessário.",
        "A unicidade de (grupo, professor) e (grupo, ranking) apenas para "
        "status pendente permite regenerar matches após rejeições — "
        "requisito prático observado em testes do protótipo.",
    ],
    "5.5 Pesos e score final": [
        "Os pesos padrão privilegiam aderência de conteúdo (temática + "
        "tecnologias + área ≈ 80%) e reservam 10% para capacidade "
        "operacional (disponibilidade + balanceamento), além de 10% para "
        "experiência. Essa calibração é ponto de partida, não dogma: "
        "instituições podem reponderar conforme política local.",
        "O score final é limitado a [0, 100] e arredondado. Persistência "
        "conjunta com NotasParciaisJson garante auditoria posterior e "
        "análise experimental sem recalcular o passado.",
    ],
    "5.6 Justificativa por LLM e fallback heurístico": [
        "A justificativa cumpre papel epistêmico e organizacional: permite "
        "ao coordenador compreender o racional da sugestão e documentar a "
        "decisão. Com LLM, espera-se texto natural; com heurística, o "
        "sistema declara explicitamente sobreposição de termos — sinal "
        "útil também para distinguir, na validação, qual motor produziu "
        "o ranking.",
        "Exemplo ilustrativo (fictício, apenas didático): “Professor "
        "recomendado com score 91. Motivos: forte aderência a aprendizado "
        "de máquina aplicado a risco financeiro; tecnologias alinhadas "
        "(Python, redes neurais); vagas disponíveis e carga moderada.” "
        "A plausibilidade de tais textos deve ser checada empiricamente "
        "no capítulo experimental.",
    ],
    "6.1 Visão da stack tecnológica": [
        "A escolha de Angular no frontend privilegia componentes "
        "reativos e tipagem com TypeScript. No backend, .NET 8 oferece "
        "desempenho, ecossistema maduro de ORM (EF Core) e integração "
        "direta com autenticação JWT. SQL Server atende requisitos "
        "relacionais do domínio acadêmico com integridade referencial.",
        "A integração com IA é intencionalmente plugável: HttpClient "
        "para a API OpenAI-compatible, configuração por "
        "OpenAI:ApiKey/Model, e degradacão graciosa. Isso permite "
        "demonstrar o sistema sem custo de API e, quando houver crédito, "
        "ativar o caminho generativo sem reescrever o domínio.",
    ],
    "6.4 Integração com IA": [
        "O serviço OpenAiMatchingService monta o prompt, exige "
        "response_format JSON, valida professorIds retornados e aplica "
        "MatchScoreCalculator.Pesos (incluindo MatchPesos da "
        "configuração). Falhas HTTP (por exemplo, HTTP 429) disparam "
        "fallback, assegurando que o coordenador não fique bloqueado.",
        "Essa engenharia de resiliência é parte da contribuição "
        "tecnológica: em ambientes reais, cotas e latência de LLMs são "
        "esperadas; um TCC que ignore falhas produziria experimentação "
        "frágil.",
    ],
    "7 EXPERIMENTAÇÃO": [
        "Este capítulo descreve o protocolo destinado a testar a hipótese. "
        "Enquanto os experimentos não forem executados e tabulados, "
        "células numéricas permanecem como “[a preencher após experimento]”. "
        "Inventar métricas comprometeria a validade científica do TCC.",
        "O protocolo prevê três condições: (T1) simulação de seleção "
        "manual/coordenação tradicional; (T2) matching por palavras-chave/"
        "heurística lexical; (T3) Thesium com GenAI ativa. O mesmo conjunto "
        "de projetos e professores deve alimentar as três condições.",
        "Avaliadores humanos (coordenadores ou docentes) podem ranquear "
        "cegamento a relevância dos Top-k, permitindo calcular precisão "
        "e concordância. Medem-se também tempo até produzir uma shortlist "
        "e percepção de utilidade (escala Likert). A análise estatística "
        "detalhada será definida após o tamanho amostral final.",
    ],
    "8 DISCUSSÃO": [
        "Após a coleta, a discussão deverá interpretar não apenas médias, "
        "mas padrões de erro: falsos positivos (professor semanticamente "
        "próximo porém sem disponibilidade real de agenda), falsos "
        "negativos (professor adequado mal descrito nos metadados) e "
        "sensibilidade à qualidade do texto da proposta.",
        "Também será necessário discutir o papel da GenAI: ganhos de "
        "justificativa e aderência versus custo, latência e risco de "
        "alucinação. Se T3 não superar T2 de forma consistente, isso "
        "não invalida o TCC; pode indicar que, no corpus local, a "
        "heurística já captura o sinal dominante — resultado publicável "
        "e pedagogicamente relevante.",
    ],
    "9 CONCLUSÃO": [
        "O fio condutor deste trabalho foi a pergunta: a IA Generativa "
        "pode auxiliar, de modo eficiente e aderente, a correspondência "
        "entre projetos acadêmicos e orientadores? A resposta final "
        "dependerá dos experimentos do Capítulo 7. Desde já, o artefato "
        "Thesium demonstra viabilidade engenheirada de um DSS acadêmico "
        "com matching híbrido e governança human-in-the-loop.",
        "Espera-se que a conclusão retome objetivos específicos, delimite "
        "o alcance das evidências e articule implicações práticas para "
        "coordenadorias de curso interessadas em adotar apoio "
        "algorítmico sem abrir mão do juízo acadêmico.",
    ],
}

for _k, _v in EXTRA.items():
    EXPANSOES.setdefault(_k, []).extend(_v)


def _patched_heading(doc, text, level=1):
    p = _orig_heading(doc, text, level)
    for para in EXPANSOES.get(text, []):
        g.add_para(doc, para)
    return p


_orig_heading = g.add_heading_custom
g.add_heading_custom = _patched_heading


if __name__ == "__main__":
    g.generate()
    out = g.OUT
    from docx import Document

    d = Document(out)
    paras = [x.text.strip() for x in d.paragraphs if x.text.strip()]
    words = sum(len(t.split()) for t in paras)
    print(f"Wrote: {out}")
    print(f"Size KB: {out.stat().st_size / 1024:.1f}")
    print(f"Paragraphs: {len(paras)}")
    print(f"Words: {words}")
    print(f"Approx pages (@350 w): {words / 350:.1f}")
