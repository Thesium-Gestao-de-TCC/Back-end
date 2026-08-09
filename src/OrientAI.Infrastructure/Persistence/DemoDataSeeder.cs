using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;
using OrientAI.Application.Interfaces;
using OrientAI.Domain.Entities;
using OrientAI.Domain.Enums;
using OrientAI.Infrastructure.Persistence;

namespace OrientAI.Infrastructure;

/// <summary>
/// Massa de demonstração ampliada para exercitar telas e fluxos do ERP.
/// Idempotente: só cria o ciclo completo se ainda não existir o aluno âncora.
/// </summary>
public static class DemoDataSeeder
{
    public const string AnchorEmail = "aluno.ana@orientai.local";

    public static async Task SeedAsync(IServiceProvider services)
    {
        using var scope = services.CreateScope();
        var db = scope.ServiceProvider.GetRequiredService<AppDbContext>();
        var hasher = scope.ServiceProvider.GetRequiredService<IPasswordHasher>();

        await db.Database.MigrateAsync();
        await SeedCatalogosAsync(db);
        await SeedConfigAsync(db);

        if (await db.Usuarios.AnyAsync(u => u.Email == AnchorEmail))
            return;

        await SeedDemoCompletoAsync(db, hasher);
    }

    private static async Task SeedCatalogosAsync(AppDbContext db)
    {
        if (!await db.AreasPesquisa.AnyAsync())
        {
            db.AreasPesquisa.AddRange(
                AreaPesquisa.Criar("Inteligência Artificial", "ML, NLP, visão e sistemas inteligentes"),
                AreaPesquisa.Criar("Engenharia de Software", "Arquitetura, qualidade e processos"),
                AreaPesquisa.Criar("Bancos de Dados", "Modelagem, performance e Big Data"),
                AreaPesquisa.Criar("Redes e Segurança", "Cibersegurança e infraestrutura"),
                AreaPesquisa.Criar("Interação Humano-Computador", "UX, usabilidade e acessibilidade"),
                AreaPesquisa.Criar("Computação em Nuvem", "Cloud, DevOps e containers"),
                AreaPesquisa.Criar("Ciência de Dados", "Analytics, estatística e visualização"),
                AreaPesquisa.Criar("Sistemas Distribuídos", "Microsserviços, mensageria e escalabilidade"),
                AreaPesquisa.Criar("Internet das Coisas", "Sensores, edge e embarcados"),
                AreaPesquisa.Criar("Educação e Tecnologia", "EdTech, AVA e avaliação digital"),
                AreaPesquisa.Criar("Jogos Digitais", "Game design, engines e gamificação"),
                AreaPesquisa.Criar("Computação Gráfica", "Renderização, AR/VR e visão 3D"));
            await db.SaveChangesAsync();
        }

        if (!await db.Tecnologias.AnyAsync())
        {
            db.Tecnologias.AddRange(
                Tecnologia.Criar("C# / .NET", "Backend"),
                Tecnologia.Criar("Angular", "Frontend"),
                Tecnologia.Criar("SQL Server", "Dados"),
                Tecnologia.Criar("Python", "Dados/IA"),
                Tecnologia.Criar("OpenAI / LLMs", "IA"),
                Tecnologia.Criar("React", "Frontend"),
                Tecnologia.Criar("Docker", "DevOps"),
                Tecnologia.Criar("PostgreSQL", "Dados"),
                Tecnologia.Criar("TensorFlow", "IA"),
                Tecnologia.Criar("Azure", "Cloud"),
                Tecnologia.Criar("Node.js", "Backend"),
                Tecnologia.Criar("TypeScript", "Frontend"),
                Tecnologia.Criar("Kotlin", "Mobile"),
                Tecnologia.Criar("Flutter", "Mobile"),
                Tecnologia.Criar("Kubernetes", "DevOps"),
                Tecnologia.Criar("Redis", "Dados"),
                Tecnologia.Criar("Kafka", "Mensageria"),
                Tecnologia.Criar("Power BI", "Analytics"),
                Tecnologia.Criar("Unity", "Jogos"),
                Tecnologia.Criar("AWS", "Cloud"),
                Tecnologia.Criar("Scikit-learn", "IA"),
                Tecnologia.Criar("GraphQL", "Backend"),
                Tecnologia.Criar("MongoDB", "Dados"),
                Tecnologia.Criar("Figma", "Design"));
            await db.SaveChangesAsync();
        }

        if (!await db.Periodos.AnyAsync())
        {
            var hoje = DateOnly.FromDateTime(DateTime.UtcNow);
            var atual = Periodo.Criar($"TCC {hoje.Year}.2", hoje.AddMonths(-1), hoje.AddMonths(4), hoje.AddMonths(6));
            var anterior = Periodo.Criar($"TCC {hoje.Year}.1", hoje.AddMonths(-8), hoje.AddMonths(-4), hoje.AddMonths(-2));
            anterior.Encerrar();
            var antigo = Periodo.Criar($"TCC {hoje.Year - 1}.2", hoje.AddYears(-1), hoje.AddMonths(-10), hoje.AddMonths(-8));
            antigo.Encerrar();
            db.Periodos.AddRange(atual, anterior, antigo);
            await db.SaveChangesAsync();
        }

        if (!await db.Cursos.AnyAsync())
        {
            var cc = Curso.Criar("Ciência da Computação", "CC", "Bacharelado em Ciência da Computação");
            var si = Curso.Criar("Sistemas de Informação", "SI", "Bacharelado em SI");
            var ads = Curso.Criar("Análise e Desenvolvimento de Sistemas", "ADS", "Tecnólogo");
            var ec = Curso.Criar("Engenharia de Computação", "EC", "Bacharelado em Engenharia de Computação");
            var cd = Curso.Criar("Ciência de Dados", "CD", "Bacharelado em Ciência de Dados");
            db.Cursos.AddRange(cc, si, ads, ec, cd);
            await db.SaveChangesAsync();

            var y = DateTime.UtcNow.Year;
            db.Turmas.AddRange(
                Turma.Criar(cc.Id, $"CC {y}.1", $"{y}.1"),
                Turma.Criar(cc.Id, $"CC {y - 1}.2", $"{y - 1}.2"),
                Turma.Criar(si.Id, $"SI {y}.1", $"{y}.1"),
                Turma.Criar(si.Id, $"SI {y}.2 Noturno", $"{y}.2"),
                Turma.Criar(ads.Id, $"ADS Noturno {y}.1", $"{y}.1"),
                Turma.Criar(ads.Id, $"ADS Diurno {y}.1", $"{y}.1"),
                Turma.Criar(ec.Id, $"EC {y}.1", $"{y}.1"),
                Turma.Criar(ec.Id, $"EC {y - 1}.2", $"{y - 1}.2"),
                Turma.Criar(cd.Id, $"CD {y}.1", $"{y}.1"),
                Turma.Criar(cd.Id, $"CD {y}.2", $"{y}.2"));
            await db.SaveChangesAsync();
        }

        if (!await db.LinhasPesquisa.AnyAsync())
        {
            var areas = await db.AreasPesquisa.ToListAsync();
            AreaPesquisa? Find(string nome) => areas.FirstOrDefault(a => a.Nome.Contains(nome, StringComparison.OrdinalIgnoreCase));

            db.LinhasPesquisa.AddRange(
                LinhaPesquisa.Criar("Sistemas Inteligentes", "IA aplicada e agentes", Find("Inteligência")?.Id),
                LinhaPesquisa.Criar("Qualidade de Software", "Testes, arquitetura e métricas", Find("Engenharia")?.Id),
                LinhaPesquisa.Criar("Dados e Analytics", "DW, BI e bancos", Find("Bancos")?.Id),
                LinhaPesquisa.Criar("Cibersegurança Aplicada", "SOC, pentest e privacidade", Find("Redes")?.Id),
                LinhaPesquisa.Criar("UX Educacional", "Interfaces para ensino", Find("Interação")?.Id),
                LinhaPesquisa.Criar("Arquiteturas Cloud-Native", "Containers e observabilidade", Find("Nuvem")?.Id),
                LinhaPesquisa.Criar("Aprendizado de Máquina Aplicado", "Modelos supervisionados", Find("Ciência de Dados")?.Id),
                LinhaPesquisa.Criar("Microsserviços e Eventos", "Sistemas distribuídos", Find("Distribuídos")?.Id),
                LinhaPesquisa.Criar("IoT e Edge Computing", "Sensores e processamento local", Find("Coisas")?.Id),
                LinhaPesquisa.Criar("Gamificação Acadêmica", "Mecânicas de engajamento", Find("Jogos")?.Id));
            await db.SaveChangesAsync();
        }
    }

    private static async Task SeedConfigAsync(AppDbContext db)
    {
        if (!await db.ConfiguracoesSistema.AnyAsync(c => c.Chave == "MatchPesos"))
        {
            db.ConfiguracoesSistema.Add(ConfiguracaoSistema.Criar(
                "MatchPesos",
                """{"tematica":0.4,"tecnologias":0.25,"area":0.15,"experiencia":0.1,"disponibilidade":0.05,"balanceamento":0.05}""",
                "Pesos do algoritmo de match"));
        }

        if (!await db.ConfiguracoesSistema.AnyAsync(c => c.Chave == "OpenAIModel"))
        {
            db.ConfiguracoesSistema.Add(ConfiguracaoSistema.Criar(
                "OpenAIModel",
                """{"model":"gpt-4o-mini"}""",
                "Modelo OpenAI"));
        }

        if (!await db.ConfiguracoesSistema.AnyAsync(c => c.Chave == "Smtp"))
        {
            db.ConfiguracoesSistema.Add(ConfiguracaoSistema.Criar(
                "Smtp",
                """{"host":"","port":587,"user":"","from":"noreply@thesium.local","enabled":false}""",
                "SMTP (desabilitado = log/outbox apenas)"));
        }

        await db.SaveChangesAsync();
    }

    private static async Task SeedDemoCompletoAsync(AppDbContext db, IPasswordHasher hasher)
    {
        var rnd = new Random(20260809);
        var areas = await db.AreasPesquisa.OrderBy(a => a.Nome).ToListAsync();
        var techs = await db.Tecnologias.OrderBy(t => t.Nome).ToListAsync();
        var periodo = await db.Periodos.FirstAsync(p => p.Status == StatusPeriodo.Aberto);
        var cursos = await db.Cursos.Include(c => c.Turmas).OrderBy(c => c.Nome).ToListAsync();
        var turmas = await db.Turmas.Include(t => t.Curso).OrderBy(t => t.Nome).ToListAsync();

        Guid AreaId(int i) => areas[i % areas.Count].Id;
        Guid TechId(int i) => techs[i % techs.Count].Id;
        Guid AreaBy(string parte) => areas.First(a => a.Nome.Contains(parte, StringComparison.OrdinalIgnoreCase)).Id;
        Guid TechBy(string parte) => techs.First(t => t.Nome.Contains(parte, StringComparison.OrdinalIgnoreCase)).Id;

        // ——— Admin / coord ———
        var admin = Usuario.Criar("Admin Thesium", "admin@orientai.local", hasher.Hash("Admin@123"), PerfilUsuario.Admin);
        db.Usuarios.Add(admin);
        var coord = await db.Usuarios.FirstOrDefaultAsync(u => u.Email == "coordenador@orientai.local");
        if (coord is null)
        {
            coord = Usuario.Criar("Coord. Thesium", "coordenador@orientai.local", hasher.Hash("Coord@123"), PerfilUsuario.Coordenador);
            db.Usuarios.Add(coord);
        }
        await db.SaveChangesAsync();

        // ——— Professores (18) ———
        var profDefs = new (string Nome, string Email, string Bio, string Kw, int Vagas, bool Aceita, string[] Areas, string[] Techs)[]
        {
            ("Profa. Ana Souza", "prof.ana@orientai.local", "Doutora em IA. NLP, LLMs e recomendação acadêmica.", "IA, NLP, LLM, matching", 5, true, ["Inteligência", "Nuvem"], ["Python", "OpenAI", "TensorFlow", "Azure"]),
            ("Prof. Bruno Lima", "prof.bruno@orientai.local", "Engenharia de Software, Clean Architecture e DevOps.", "arquitetura, testes, .NET", 4, true, ["Engenharia", "Nuvem"], ["C#", "Angular", "Docker", "Azure"]),
            ("Profa. Carla Mendes", "prof.carla@orientai.local", "Bancos de dados, performance e analytics.", "SQL, Big Data, ETL", 3, true, ["Bancos", "Ciência de Dados"], ["SQL", "PostgreSQL", "Python", "Power BI"]),
            ("Prof. Diego Rocha", "prof.diego@orientai.local", "Segurança da informação e redes.", "segurança, redes, LGPD", 2, true, ["Redes"], ["Docker", "Azure", "Python", "Kubernetes"]),
            ("Profa. Elena Dias", "prof.elena@orientai.local", "IHC e design de interfaces educacionais.", "UX, acessibilidade", 3, false, ["Interação", "Educação"], ["Angular", "React", "Figma"]),
            ("Prof. Fabio Nogueira", "prof.fabio@orientai.local", "Sistemas distribuídos e mensageria.", "microsserviços, Kafka", 3, true, ["Distribuídos", "Nuvem"], ["Kafka", "Docker", "Kubernetes", "Redis"]),
            ("Profa. Giovana Prado", "prof.giovana@orientai.local", "Ciência de dados e visualização.", "analytics, BI, ML", 4, true, ["Ciência de Dados", "Inteligência"], ["Python", "Scikit-learn", "Power BI", "PostgreSQL"]),
            ("Prof. Hector Vale", "prof.hector@orientai.local", "IoT, sensores e edge computing.", "IoT, embarcados", 3, true, ["Coisas", "Redes"], ["Python", "AWS", "Docker", "MongoDB"]),
            ("Profa. Isabela Fontes", "prof.isabela@orientai.local", "EdTech e ambientes virtuais de aprendizagem.", "educação, AVA", 3, true, ["Educação", "Interação"], ["React", "Node.js", "TypeScript", "MongoDB"]),
            ("Prof. Julio Amaral", "prof.julio@orientai.local", "Jogos digitais e gamificação.", "Unity, game design", 2, true, ["Jogos", "Interação"], ["Unity", "C#", "Figma"]),
            ("Profa. Karina Lopes", "prof.karina@orientai.local", "Computação gráfica e realidade aumentada.", "AR, VR, 3D", 2, true, ["Gráfica", "Jogos"], ["Unity", "Python", "React"]),
            ("Prof. Lucas Breit", "prof.lucas@orientai.local", "Backend Node e APIs GraphQL.", "Node, GraphQL, TS", 4, true, ["Engenharia", "Distribuídos"], ["Node.js", "TypeScript", "GraphQL", "MongoDB"]),
            ("Profa. Marina Cubas", "prof.marina@orientai.local", "Mobile multiplataforma com Flutter.", "Flutter, Kotlin, UX", 3, true, ["Interação", "Engenharia"], ["Flutter", "Kotlin", "Figma", "AWS"]),
            ("Prof. Nelson Quirino", "prof.nelson@orientai.local", "Cloud AWS e arquiteturas serverless.", "AWS, cloud, DevOps", 3, true, ["Nuvem", "Distribuídos"], ["AWS", "Docker", "Kubernetes", "Node.js"]),
            ("Profa. Olivia Serra", "prof.olivia@orientai.local", "ML aplicado a saúde e educação.", "ML, scikit, dados", 3, true, ["Inteligência", "Ciência de Dados"], ["Python", "Scikit-learn", "TensorFlow", "PostgreSQL"]),
            ("Prof. Paulo Rego", "prof.paulo@orientai.local", "Qualidade de software e testes automatizados.", "testes, QA, CI", 3, true, ["Engenharia"], ["C#", "Angular", "Docker", "TypeScript"]),
            ("Profa. Queila Monte", "prof.queila@orientai.local", "Privacidade, LGPD e governança de dados.", "LGPD, privacidade", 2, true, ["Redes", "Bancos"], ["SQL", "Python", "Power BI", "Azure"]),
            ("Prof. Rafael Teles", "prof.rafael@orientai.local", "Full-stack React/.NET e produto digital.", "React, .NET, produto", 4, true, ["Engenharia", "Interação"], ["React", "C#", "TypeScript", "SQL"])
        };

        var professores = new List<(Usuario U, Professor P)>();
        foreach (var d in profDefs)
        {
            var (u, p) = CriarProfessor(db, hasher, d.Nome, d.Email, d.Bio, d.Kw, d.Vagas, d.Aceita);
            professores.Add((u, p));
        }
        await db.SaveChangesAsync();

        for (var i = 0; i < profDefs.Length; i++)
        {
            var d = profDefs[i];
            var areaIds = d.Areas.Select(AreaBy).Distinct().ToArray();
            var techIds = d.Techs.Select(t =>
            {
                try { return TechBy(t); }
                catch { return TechId(i); }
            }).Distinct().ToArray();
            VincularAreasTechs(db, professores[i].P.Id, areaIds, techIds);
        }
        await db.SaveChangesAsync();

        // ——— Alunos (60) ———
        var nomes = new[]
        {
            "Ana Clara Silva", "Bruno Ferreira", "Camila Torres", "Diego Alves", "Eduarda Nunes",
            "Felipe Costa", "Gabriela Ramos", "Henrique Melo", "Iris Temp", "João Bloqueado",
            "Karen Duarte", "Leandro Pires", "Mirela Santos", "Nicolas Barbosa", "Olívia Castro",
            "Pedro Azevedo", "Quésia Lima", "Rafael Gomes", "Sofia Martins", "Thiago Ribeiro",
            "Úrsula Freitas", "Vitor Hugo", "Wagner Dias", "Xênia Prado", "Yasmin Correia",
            "Zeca Antunes", "Amanda Borges", "Breno Carvalho", "Cíntia Lopes", "Davi Moreira",
            "Elisa Campos", "Fernando Reis", "Giulia Rocha", "Hugo Batista", "Ingrid Souza",
            "Jonas Teixeira", "Kelly Andrade", "Leonardo Farias", "Marcela Vieira", "Nathan Silva",
            "Otávio Brandão", "Patrícia Nunes", "Renato Figueira", "Sabrina Melo", "Tales Guimarães",
            "Vanessa Ortiz", "William Castro", "Aline Peixoto", "Caio Monteiro", "Débora Sales",
            "Enzo Carvalho", "Fernanda Brito", "Gustavo Pacheco", "Helena Duarte", "Igor Vasconcelos",
            "Júlia Fernandes", "Kaique Moura", "Larissa Pinto", "Mateus Aguiar", "Natália Cunha"
        };

        var alunos = new List<(Usuario U, Aluno A)>();
        for (var i = 0; i < nomes.Length; i++)
        {
            var turma = turmas[i % turmas.Count];
            var email = i switch
            {
                0 => AnchorEmail,
                1 => "aluno.bruno@orientai.local",
                2 => "aluno.camila@orientai.local",
                3 => "aluno.diego@orientai.local",
                4 => "aluno.eduarda@orientai.local",
                5 => "aluno.felipe@orientai.local",
                6 => "aluno.gabriela@orientai.local",
                7 => "aluno.henrique@orientai.local",
                8 => "aluno.temp@orientai.local",
                9 => "aluno.bloqueado@orientai.local",
                _ => $"aluno{i + 1:00}@orientai.local"
            };
            var mat = $"2024{(i + 1):000}";
            var deveTrocar = i == 8;
            var bloqueado = i == 9;
            var inativo = i == 58;

            var u = Usuario.Criar(nomes[i], email, hasher.Hash("Aluno@123"), PerfilUsuario.Aluno, deveTrocarSenha: deveTrocar);
            if (bloqueado) u.Bloquear();
            if (inativo) u.Desativar();
            var a = Aluno.Criar(u.Id, mat, turma.Curso.Nome, turma.Nome);
            a.AtualizarPerfil(mat, turma.Curso.Nome, turma.Nome, turma.CursoId, turma.Id);
            db.Usuarios.Add(u);
            db.Alunos.Add(a);
            alunos.Add((u, a));
        }
        await db.SaveChangesAsync();

        // ——— Temas de grupos ———
        var temas = new (string Titulo, string Tema, string Resumo, string Kw, string AreaKey, string[] TechKeys)[]
        {
            ("Thesium — Match de Orientadores", "Recomendação de orientadores de TCC com IA", "Plataforma com pesos configuráveis e aprovação humana.", "IA, matching, TCC", "Inteligência", ["C#", "Angular", "OpenAI", "SQL"]),
            ("Portal de Monitoria Inteligente", "Matching de monitores e disciplinas", "Alocar monitores por competência e carga.", "monitoria, matching", "Engenharia", ["Angular", "C#", "Docker"]),
            ("Dashboard LGPD para IES", "Consentimento e anonimização acadêmica", "Gestão de bases e trilhas de auditoria LGPD.", "LGPD, privacidade", "Redes", ["C#", "SQL", "Python"]),
            ("Chatbot de Atendimento ao Aluno", "Assistente virtual institucional", "FAQ + handoff humano para coordenação.", "chatbot, NLP", "Inteligência", ["Python", "OpenAI", "React"]),
            ("App de Trilhas de Estudo", "Personalização de conteúdo acadêmico", "Recomenda trilhas por desempenho e interesse.", "edtech, recomendação", "Educação", ["React", "Node.js", "MongoDB"]),
            ("Observabilidade para Microsserviços", "Telemetria acadêmica cloud-native", "Tracing e métricas em APIs da IES.", "observabilidade, cloud", "Nuvem", ["Kubernetes", "Docker", "AWS"]),
            ("Pipeline de Dados Acadêmicos", "ETL e painéis para coordenação", "Integra sistemas legado e gera BI.", "ETL, BI, dados", "Ciência de Dados", ["Python", "PostgreSQL", "Power BI"]),
            ("Controle de Acesso IoT no Campus", "Sensores e edge para salas", "Monitora ocupação e acesso físico.", "IoT, edge", "Coisas", ["Python", "MongoDB", "AWS"]),
            ("Gamificação do AVA", "Engajamento em disciplinas online", "Pontos, missões e ranking saudável.", "gamificação, AVA", "Jogos", ["Unity", "C#", "React"]),
            ("Lab de Realidade Aumentada", "AR para laboratórios remotos", "Sobreposição 3D de experimentos.", "AR, educação", "Gráfica", ["Unity", "React", "Python"]),
            ("API GraphQL Unificada", "Camada de dados para apps da IES", "Federação de serviços acadêmicos.", "GraphQL, API", "Distribuídos", ["GraphQL", "Node.js", "TypeScript"]),
            ("App Mobile do Aluno", "Agenda, notas e notificações", "Cliente Flutter com offline-first.", "mobile, Flutter", "Interação", ["Flutter", "Kotlin", "AWS"]),
            ("Detecção de Plágio com ML", "Similaridade semântica em trabalhos", "Pipeline de features e ranking.", "ML, plágio", "Inteligência", ["Python", "Scikit-learn", "PostgreSQL"]),
            ("Orquestração CI/CD Acadêmica", "Pipelines para projetos de alunos", "Templates GitHub Actions/Azure DevOps.", "CI/CD, DevOps", "Engenharia", ["Docker", "Kubernetes", "Azure"]),
            ("Marketplace de Projetos Extensionistas", "Match aluno–comunidade", "Catálogo e candidaturas rastreáveis.", "extensão, match", "Educação", ["React", "C#", "SQL"]),
            ("Analítica de Evasão", "Modelos preditivos de risco", "Score de risco e alertas à coordenação.", "evasão, analytics", "Ciência de Dados", ["Python", "Power BI", "SQL"]),
            ("Vault de Credenciais Acadêmicas", "Gestão segura de segredos", "Rotação e auditoria de secrets.", "segurança, secrets", "Redes", ["Docker", "Kubernetes", "Azure"]),
            ("Simulador de Redes SDN", "Laboratório virtual de redes", "Topologias e cenários de falha.", "SDN, redes", "Redes", ["Python", "Docker", "AWS"]),
            ("Assistente de Revisão de Código", "LLM para feedback em PRs de alunos", "Comentários didáticos automáticos.", "LLM, code review", "Inteligência", ["OpenAI", "TypeScript", "Node.js"]),
            ("Biblioteca Digital Acessível", "Leitores e formatos inclusivos", "WCAG e TTS para acervo.", "acessibilidade, UX", "Interação", ["Angular", "Figma", "TypeScript"]),
            ("Motor de Match de Estágios", "Alocação empresa–aluno", "Critérios e aprovação da IES.", "estágio, matching", "Engenharia", ["C#", "Angular", "SQL"]),
            ("Streaming de Eventos Acadêmicos", "Kafka para matrícula e notas", "Event-driven entre ERPs.", "Kafka, eventos", "Distribuídos", ["Kafka", "Node.js", "Redis"]),
            ("Catálogo de Competências", "Mapa de skills por curso", "Taxonomia e gaps formativos.", "competências, skills", "Educação", ["React", "PostgreSQL", "Power BI"]),
            ("Twin Digital do Laboratório", "Gêmeo digital de equipamentos", "Telemetria e manutenção preditiva.", "digital twin, IoT", "Coisas", ["Python", "MongoDB", "AWS"]),
            ("Portal de Grupos de Pesquisa", "Vitrine e inscrição em linhas", "Fluxo coordenador–aluno.", "pesquisa, linhas", "Educação", ["Angular", "C#", "SQL"])
        };

        var grupos = new List<GrupoTcc>();
        var propostas = new List<Proposta>();
        var alunoIdx = 0;

        for (var g = 0; g < temas.Length; g++)
        {
            var t = temas[g];
            var lider = alunos[alunoIdx % alunos.Count].A;
            alunoIdx++;
            // pular alunos especiais bloqueado/temp quando possível
            if (lider.Id == alunos[8].A.Id || lider.Id == alunos[9].A.Id)
            {
                lider = alunos[alunoIdx % alunos.Count].A;
                alunoIdx++;
            }

            var grupo = GrupoTcc.Criar(t.Titulo, t.Tema, t.Resumo, t.Kw, lider.Id, periodo.Id);

            // 1–2 membros extras
            var membrosExtra = 1 + (g % 3 == 0 ? 1 : 0);
            for (var m = 0; m < membrosExtra; m++)
            {
                var membro = alunos[(alunoIdx + m) % alunos.Count].A;
                if (membro.Id == lider.Id) continue;
                if (g % 5 == 3 && m == 0)
                    grupo.Membros.Add(MembroGrupo.Convidar(grupo.Id, membro.Id));
                else
                    grupo.Membros.Add(MembroGrupo.Criar(grupo.Id, membro.Id, ehLider: false));
            }
            alunoIdx += membrosExtra;

            db.GruposTcc.Add(grupo);
            grupos.Add(grupo);
        }
        await db.SaveChangesAsync();

        // Propostas / matches por cenário
        for (var g = 0; g < grupos.Count; g++)
        {
            var grupo = grupos[g];
            var tema = temas[g];
            var areaToken = tema.AreaKey.Split(' ')[0];
            var areaId = areas.FirstOrDefault(a => a.Nome.Contains(areaToken, StringComparison.OrdinalIgnoreCase))?.Id
                         ?? AreaId(g);

            var modo = g % 5; // 0 completo, 1 match pendente, 2 rascunho, 3 só grupo, 4 enviada sem match
            if (g < 4) modo = g; // preserva roteiro clássico dos 4 primeiros

            if (modo == 3 && g >= 4)
                continue; // empty group

            var pref = professores[g % professores.Count].P;
            var prop = Proposta.Criar(
                grupo.Id,
                tema.Titulo.Length > 80 ? tema.Titulo[..80] : tema.Titulo,
                $"Problema: {tema.Tema}. Há lacuna operacional na IES.",
                $"Objetivo: entregar um MVP que aborde {tema.Kw}.",
                tema.Resumo,
                areaId,
                pref.Id);

            foreach (var tk in tema.TechKeys.Take(4))
            {
                try { prop.Tecnologias.Add(PropostaTecnologia.Criar(prop.Id, TechBy(tk))); }
                catch { prop.Tecnologias.Add(PropostaTecnologia.Criar(prop.Id, TechId(g))); }
            }

            if (modo is 0 or 1 or 4)
            {
                prop.Enviar();
                if (modo == 0) prop.MarcarEmAnalise();
            }

            db.Propostas.Add(prop);
            propostas.Add(prop);

            if (modo == 2)
                continue;

            if (modo is 0 or 1)
            {
                if (modo == 1) grupo.MarcarEmAnalise();

                var p1 = professores[g % professores.Count].P;
                var p2 = professores[(g + 1) % professores.Count].P;
                var p3 = professores[(g + 2) % professores.Count].P;
                var score1 = 70m + (g % 25) + rnd.Next(0, 5);
                var score2 = Math.Max(50, score1 - 8 - rnd.Next(0, 6));
                var score3 = Math.Max(40, score2 - 10 - rnd.Next(0, 6));

                string Notas(decimal baseScore)
                {
                    var b = Math.Clamp(baseScore, 40, 98);
                    return $"{{\"tematica\":{b:0},\"tecnologias\":{b - 3:0},\"area\":{b - 5:0},\"experiencia\":{b - 8:0},\"disponibilidade\":{80 + g % 15},\"balanceamento\":{75 + g % 20}}}";
                }

                var s1 = SugestaoMatch.Criar(grupo.Id, p1.Id, Math.Round(score1, 1), 1,
                    $"Alinhamento relevante com {tema.Kw}.", coord.Id, Notas(score1));
                var s2 = SugestaoMatch.Criar(grupo.Id, p2.Id, Math.Round(score2, 1), 2,
                    "Bom fit técnico; temática parcialmente coberta.", coord.Id, Notas(score2));
                var s3 = SugestaoMatch.Criar(grupo.Id, p3.Id, Math.Round(score3, 1), 3,
                    "Overlap parcial; revisar carga e áreas.", coord.Id, Notas(score3));

                if (modo == 0)
                {
                    s1.Aprovar();
                    s2.Rejeitar();
                    s3.Substituir();
                    db.SugestoesMatch.AddRange(s1, s2, s3);
                    await db.SaveChangesAsync();

                    db.DecisoesOrientacao.Add(DecisaoOrientacao.Criar(s1.Id, coord.Id, TipoDecisao.Aprovado, "Melhor score na massa demo."));
                    if (p1.AceitaOrientacao && p1.VagasDisponiveis > 0)
                    {
                        grupo.AtribuirOrientador(p1.Id);
                        p1.ConsumirVaga();
                        var aloc = Alocacao.Criar(grupo.Id, p1.Id, coord.Id, s1.Id, "Alocação confirmada na massa ampliada.");
                        db.Alocacoes.Add(aloc);
                        await db.SaveChangesAsync();
                        db.HistoricosAlocacao.Add(HistoricoAlocacao.Criar(aloc.Id, null, p1.Id, coord.Id,
                            "Alocação inicial (seed ampliado).", "Pendente", "Confirmada"));
                    }
                }
                else
                {
                    db.SugestoesMatch.AddRange(s1, s2, s3);
                }
            }
        }
        await db.SaveChangesAsync();

        // Comentários / documentos em algumas propostas
        foreach (var prop in propostas.Take(12))
        {
            db.ComentariosProposta.Add(ComentarioProposta.Criar(prop.Id, coord.Id, "Comentário da coordenação na massa demo."));
            if (rnd.NextDouble() > 0.4)
                db.DocumentosProposta.Add(DocumentoProposta.Criar(
                    prop.Id, $"proposta-{prop.Id.ToString()[..8]}.pdf", $"/uploads/demo/{prop.Id:N}.pdf",
                    "application/pdf", rnd.Next(80_000, 400_000), admin.Id));
        }
        await db.SaveChangesAsync();

        // ——— Notificações (muitas) ———
        var notifs = new List<Notificacao>
        {
            Notificacao.Criar(coord.Id, "Massa demo ampliada", "Seed grande carregado: explore listas, filtros e match.", TipoNotificacao.Sistema),
            Notificacao.Criar(admin.Id, "Seed de demonstração", "Catálogos e ciclo TCC populados.", TipoNotificacao.Sistema)
        };
        for (var i = 0; i < Math.Min(30, grupos.Count); i++)
        {
            var g = grupos[i];
            var liderUser = alunos.First(a => a.A.Id == g.CriadoPorAlunoId).U;
            notifs.Add(Notificacao.Criar(liderUser.Id, "Grupo ativo no período",
                $"Seu grupo «{g.Titulo}» está no período {periodo.Nome}.",
                TipoNotificacao.PeriodoAberto, "GrupoTcc", g.Id));
            if (g.Status == StatusGrupo.Orientado)
                notifs.Add(Notificacao.Criar(liderUser.Id, "Orientador confirmado",
                    "A coordenação confirmou orientador para o seu grupo.",
                    TipoNotificacao.AlocacaoConfirmada, "GrupoTcc", g.Id));
            if (g.Status == StatusGrupo.EmAnalise)
                notifs.Add(Notificacao.Criar(coord.Id, "Match pendente",
                    $"O grupo «{g.Titulo}» aguarda decisão de match.",
                    TipoNotificacao.MatchGerado, "GrupoTcc", g.Id));
        }
        for (var i = 0; i < professores.Count; i++)
        {
            var n = Notificacao.Criar(professores[i].U.Id, "Perfil no Thesium",
                "Atualize áreas e tecnologias para melhorar o match.", TipoNotificacao.Sistema);
            if (i % 3 == 0) n.MarcarLida();
            notifs.Add(n);
        }
        db.Notificacoes.AddRange(notifs);
        await db.SaveChangesAsync();

        // ——— Auditoria + e-mails ———
        var audits = new List<AuditoriaLog>
        {
            AuditoriaLog.Criar(admin.Id, "Seed", "Sistema", null, "Massa ampliada aplicada", "127.0.0.1"),
            AuditoriaLog.Criar(coord.Id, "SalvarConfig", "ConfiguracaoSistema", "MatchPesos", "Pesos padrão", null)
        };
        for (var i = 0; i < 40; i++)
        {
            audits.Add(AuditoriaLog.Criar(
                i % 2 == 0 ? coord.Id : admin.Id,
                i % 5 == 0 ? "Login" : (i % 5 == 1 ? "Atualizar" : "Consultar"),
                i % 3 == 0 ? "Usuario" : (i % 3 == 1 ? "GrupoTcc" : "Proposta"),
                Guid.NewGuid().ToString("N")[..8],
                $"Evento demo #{i + 1}",
                "127.0.0.1"));
        }
        db.AuditoriaLogs.AddRange(audits);

        var emails = new List<EmailOutbox>();
        for (var i = 0; i < 25; i++)
        {
            var dest = alunos[i % alunos.Count].U.Email;
            var e = EmailOutbox.Criar(dest, $"Aviso Thesium #{i + 1}", $"Mensagem transacional de demonstração #{i + 1}.");
            if (i % 3 == 0) e.MarcarEnviado();
            else if (i % 7 == 0) e.MarcarFalha("SMTP desabilitado (demo)");
            emails.Add(e);
        }
        db.EmailsOutbox.AddRange(emails);
        await db.SaveChangesAsync();
    }

    private static (Usuario U, Professor P) CriarProfessor(
        AppDbContext db, IPasswordHasher hasher, string nome, string email,
        string bio, string keywords, int vagas, bool aceita)
    {
        var u = Usuario.Criar(nome, email, hasher.Hash("Prof@123"), PerfilUsuario.Professor);
        var p = Professor.Criar(u.Id, vagas);
        p.AtualizarPerfil(bio, keywords, vagas, aceita);
        db.Usuarios.Add(u);
        db.Professores.Add(p);
        return (u, p);
    }

    private static void VincularAreasTechs(AppDbContext db, Guid professorId, Guid[] areaIds, Guid[] techIds)
    {
        byte nivel = 4;
        foreach (var a in areaIds.Distinct())
            db.Set<ProfessorArea>().Add(ProfessorArea.Criar(professorId, a, nivel));
        foreach (var t in techIds.Distinct())
            db.Set<ProfessorTecnologia>().Add(ProfessorTecnologia.Criar(professorId, t, nivel));
    }
}
