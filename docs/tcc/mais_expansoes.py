# -*- coding: utf-8 -*-
"""Parágrafos adicionais para ampliar o volume do TCC."""

EXTRA = {
    "2.1 Inteligência Artificial": [
        "Em síntese, a IA fornece ao Thesium a capacidade de operar sobre linguagem "
        "natural acadêmica com graus variados de sofisticação, sempre subordinada a "
        "regras institucionais e à deliberação humana. Essa subordinação não é "
        "limitação técnica; é requisito de legitimidade.",
        "A literatura clássica também discute testes de inteligência e benchmarks. "
        "No domínio deste TCC, o benchmark relevante não é um leaderboard genérico "
        "de PLN, e sim a concordância com especialistas institucionais e a utilidade "
        "percebida no processo de alocação.",
    ],
    "2.2 Aprendizado de Máquina": [
        "Outro ponto metodológico é a separação entre treino e inferência. LLMs "
        "comerciais chegam pré-treinados; o Thesium realiza apenas inferência sob "
        "demanda. Isso reduz custo de infraestrutura local, mas cria dependência de "
        "provedor e de políticas de uso aceitável.",
        "Caso a instituição disponha de histórico rotulado de alocações bem-sucedidas, "
        "uma linha futura seria treinar um ranker supervisionado leve sobre features "
        "do Thesium (notas parciais, overlapping de área, carga), combinando GenAI e "
        "aprendizado de máquina clássico.",
    ],
    "2.3 Deep Learning": [
        "Redes profundas também sustentam modelos multimodais, potencialmente úteis "
        "se documentos anexos (PDF) forem incorporados à análise semântica. Nesta "
        "versão, o anexo apoia a leitura humana do professor; a extensão multimodal "
        "fica para trabalhos futuros.",
        "Do ponto de vista didático do TCC, Deep Learning explica por que embeddings "
        "e Transformers superam baselines lexicais em muitos cenários — sem exigir "
        "que o leitor implemente backpropagation do zero.",
    ],
    "2.4 Processamento de Linguagem Natural": [
        "Ambiguidades acadêmicas são frequentes: “rede” pode significar neural network "
        "ou network science; “segurança” pode ser da informação ou pública. "
        "Desambiguação contextual é exatamente o tipo de desafio em que modelos "
        "generativos e embeddings contextuais tendem a ajudar.",
        "A avaliação de sistemas de PLN no Thesium deve distinguir erro de compreensão "
        "(tema mal interpretado) de erro de política (professor correto semanticamente, "
        "mas sem vaga). Só o primeiro testa a hipótese semântica; o segundo testa o "
        "módulo de filtros.",
    ],
    "2.5 Transformers": [
        "Implementações práticas usam multi-head attention, residual connections e "
        "layer normalization. Para o escopo deste trabalho, basta reconhecer que tais "
        "componentes estabilizam o treino de modelos profundos e viabilizam LLMs "
        "utilizáveis via API.",
        "A transição de RNNs para Transformers também reduziu o viés de posição final "
        "em sequências longas, relevante quando propostas e biografias possuem "
        "extensões variadas.",
    ],
    "2.6 Modelos de Linguagem de Grande Escala (LLMs)": [
        "Escalas diferentes de modelos oferecem trade-offs custo–qualidade. Modelos "
        "menores (como variantes “mini”) são atrativos para matching acadêmico se o "
        "prompt for bem estruturado e a saída for validada. O Thesium adota essa "
        "pragmática ao privilegiar modelos configuráveis.",
        "Few-shot e zero-shot mudam a engenharia de software: em vez de coletar "
        "datasets massivos locais, investe-se em design de prompt, schema de resposta "
        "e testes de regressão da integração.",
    ],
    "2.7 Inteligência Artificial Generativa": [
        "Um risco específico da GenAI é a fluência enganosa: textos persuasivos podem "
        "mascarar baixa aderência real. Por isso o Thesium acopla justificativa a "
        "notas numéricas e a filtros objetivos de capacidade.",
        "Outra contribuição da GenAI é a interface cognitiva: coordenadores leem "
        "prosa, não apenas matrizes. Isso pode acelerar a deliberação, hipótese "
        "secundária a explorar qualitativamente na experimentação.",
    ],
    "2.8 GenAI na educação": [
        "Políticas institucionais devem distinguir uso legítimo (apoio administrativo, "
        "acessibilidade, feedback) de uso ilegítimo (substituição integral de autoria "
        "discente). O Thesium situa-se claramente no primeiro polo.",
        "A UNESCO também enfatiza capacitação docente. Um sistema como o Thesium só "
        "gera valor se coordenadores compreenderem limites do ranking e souberem "
        "sobrescrevê-lo quando o contexto exigir.",
    ],
    "2.9 Embeddings": [
        "Dimensionalidade, normalização e escolha de encoder afetam clusters "
        "semânticos. Em trabalhos futuros com embeddings explícitos, será necessário "
        "validar estabilidade do espaço frente a sinônimos em português e termos em "
        "inglês comuns em Computação.",
        "Embeddings de documento podem ser médios de tokens, CLS tokens ou pooling "
        "especializado. A escolha impacta matching de textos curtos (título) versus "
        "longos (resumo e objetivos).",
    ],
    "2.10 Similaridade semântica e similaridade de cosseno": [
        "Alternativas ao cosseno incluem distância euclidiana, produto interno e "
        "medidas de ranking aprendidas. Cosseno permanece baseline interpretável e "
        "suficiente para o argumento central deste TCC.",
        "Em avaliação humana, recomenda-se apresentar não só o Top-1, mas o Top-3 "
        "ou Top-5, pois a utilidade do recommender frequentemente está em oferecer "
        "um conjunto curto de alternativas boas.",
    ],
    "2.11 Sistemas de recomendação": [
        "Cold start é desafio clássico: novos professores ou novos temas carecem de "
        "histórico. Content-based mitiga parte do problema ao depender de atributos "
        "descritivos, estratégia adotada pelo Thesium.",
        "Fairness em recommenders educacionais inclui não concentrar recomendações "
        "sempre nos mesmos docentes centrais. O critério de balanceamento no score "
        "atacá parcialmente essa questão.",
    ],
    "2.12 Sistemas de recomendação na educação": [
        "Estudos de caso em universidades indonésias e chinesas (Wijanto; Hairani; "
        "Wang) mostram viabilidade técnica; estudos europeus de alocação "
        "(Sánchez-Anguix; Şimşek; Santos) enfatizam preferências e equidade. O "
        "Thesium dialoga com ambos os polos.",
        "A transferência para o contexto brasileiro exige atenção a LGPD, "
        "diversidade de cursos e maturidade digital heterogênea das IES.",
    ],
    "2.15 Trabalhos relacionados": [
        "A lacuna específica que motivou o Thesium pode ser enunciada assim: faltam "
        "plataformas que unam (i) matching semântico/generativo explicável, "
        "(ii) restrições de capacidade e (iii) operação completa do ciclo de TCC "
        "em um único produto, com princípio explícito de decisão humana.",
        "Essa lacuna não diminui os trabalhos citados; ao contrário, apoia-se neles. "
        "A contribuição pretendida é de integração sociotécnica e de engenharia de "
        "um DSS acadêmico avaliável empiricamente.",
    ],
    "1.3 Hipótese": [
        "É fundamental reiterar que a hipótese é uma proposição a ser testada no "
        "Capítulo 7, e não uma verdade assumida. Resultados que a confirmem "
        "parcialmente — por exemplo, melhora na qualidade da justificativa sem "
        "ganho estatístico em precisão@k — também são cientificamente válidos e "
        "devem ser reportados com transparência.",
        "Operacionalmente, “aumentar a aderência” será medido por concordância "
        "com especialistas e/ou por métricas de ranking em um conjunto de casos "
        "de teste controlados, sempre em comparação com baseline manual e "
        "keyword.",
    ],
    "1.5 Objetivo geral": [
        "O objetivo geral articula contribuição tecnológica (plataforma) e "
        "contribuição científica (avaliação da hipótese semântica/generativa). "
        "Sem a segunda, o trabalho reduzir-se-ia a um relatório de software; "
        "sem a primeira, ficaria abstrato demais para um TCC de curso "
        "tecnológico.",
    ],
    "1.8 Organização do trabalho": [
        "A organização segue um arco narrativo deliberado: do problema à teoria, "
        "da teoria ao método, do método à construção, da construção ao teste e, "
        "por fim, à resposta à pergunta de pesquisa. Cada capítulo deve ser lido "
        "como etapa desse arco, e não como peça isolada.",
    ],
    "4.4 Modelo de dados": [
        "Entidades centrais incluem Usuario, Aluno, Professor, GrupoTcc, "
        "MembroGrupo, Proposta, DocumentoProposta, SugestaoMatch, "
        "DecisaoOrientacao, Alocacao e Notificacao. Relacionamentos 1:N e N:N "
        "(áreas, tecnologias) suportam o matching multi-critério.",
        "Índices e restrições de unicidade (por exemplo, sugestões pendentes) "
        "protegem a integridade do reprocessamento. Migrations EF Core "
        "documentam a evolução do esquema.",
    ],
    "4.5 Interface e fluxos de uso": [
        "Fluxo do aluno: autenticar, criar ou participar de grupo, convidar "
        "membros, elaborar proposta, anexar documento e acompanhar "
        "notificações.",
        "Fluxo do coordenador: autenticar, revisar grupos e propostas, gerar "
        "match, inspecionar ranking e notas, aprovar ou rejeitar e comunicar "
        "a alocação.",
        "Fluxo do professor: autenticar, atualizar perfil e vagas, acessar "
        "propostas, baixar documentos e registrar pareceres.",
    ],
    "6.2 Back-end (.NET 8)": [
        "Handlers MediatR encapsulam casos de uso (GerarSugestoesMatch, "
        "AprovarOrientacao, AnexarDocumento). Validadores FluentValidation "
        "protegem invariantes de entrada. Repositórios abstraem o EF Core.",
        "O princípio de falha explícita (Result.Fail) padroniza erros de "
        "negócio consumidos pelo frontend via mensagens amigáveis.",
    ],
    "6.3 Front-end (Angular)": [
        "Componentes standalone e Angular Material aceleram a UI acadêmica. "
        "Interceptors JWT tratam sessão; guards restringem rotas por perfil. "
        "Telas críticas incluem detalhe do grupo (convites), proposta (anexos) "
        "e match (ranking).",
        "A distinção visual entre justificativa heurística (“Sobreposição de "
        "termos”) e justificativa generativa ajuda a validar, na prática, "
        "qual motor respondeu — requisito de transparência experimental.",
    ],
    "6.5 Persistência e armazenamento": [
        "Arquivos de proposta residem sob App_Data/uploads em desenvolvimento. "
        "Em nuvem, recomenda-se object storage com URLs pré-assinadas, "
        "mantendo metadados no SQL.",
        "Backup e retenção devem cobrir tanto o banco quanto o armazenamento "
        "de arquivos, sob política alinhada à LGPD.",
    ],
    "6.6 Segurança e tratamento de erros": [
        "Senhas com hash adequado, HTTPS em produção, segregação de papéis e "
        "proteção contra XSS no frontend são baseline. Chaves de LLM nunca "
        "devem ir para o repositório Git.",
        "Erros de integração são logados e convertidos em fallback ou "
        "mensagem clara — evitando falhas silenciosas que invalidariam "
        "experimentos.",
    ],
    "7.1 Experimento 1 – Aderência do ranking": [
        "Protocolo sugerido: selecionar N projetos e M professores; gerar "
        "shortlists pelas condições T2 e T3; solicitar a avaliadores que "
        "indiquem, para cada projeto, quais professores do Top-k são "
        "adequados. Calcular precision@k e acordo entre avaliadores.",
        "Valores numéricos desta seção serão preenchidos somente após a "
        "execução controlada do protocolo.",
    ],
    "7.2 Experimento 2 – Eficiência do processo": [
        "Medir tempo desde a abertura do caso até a obtenção de uma shortlist "
        "utilizável, comparando processo assistido versus simulação manual. "
        "Registrar também número de iterações de rejeição/reprocessamento.",
    ],
    "7.3 Experimento 3 – Balanceamento e viabilidade": [
        "Analisar distribuição de recomendações Top-1 entre professores e "
        "verificar se o termo de balanceamento reduz concentração excessiva. "
        "Confrontar com restrições reais de VagasDisponiveis.",
    ],
    "10 TRABALHOS FUTUROS": [
        "Integração com Currículo Lattes e bases de publicações enriqueceria "
        "perfis automaticamente, aproximando o Thesium de Wijanto et al. (2020).",
        "Aprendizado com feedback (aceites e rejeições) poderia recalibrar "
        "pesos ou treinar um reranker. Recomendação de coorientadores e "
        "bancas expandiria o DSS.",
        "Modelos locais (por exemplo, via Ollama) reduziriam custo e risco "
        "de transferência internacional de dados, alinhando-se a exigências "
        "de soberania informacional.",
    ],
}
