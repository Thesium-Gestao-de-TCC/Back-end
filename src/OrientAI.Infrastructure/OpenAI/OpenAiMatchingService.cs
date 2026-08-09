using System.Net.Http.Headers;
using System.Net.Http.Json;
using System.Text;
using System.Text.Json;
using System.Text.Json.Serialization;
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Logging;
using OrientAI.Application.Interfaces;
using OrientAI.Application.Matches;
using OrientAI.Domain.Interfaces;

namespace OrientAI.Infrastructure.OpenAI;

public class OpenAiMatchingService : IOpenAiMatchingService
{
    private readonly HttpClient _http;
    private readonly IConfiguration _configuration;
    private readonly ICatalogoAdminRepository _config;
    private readonly ILogger<OpenAiMatchingService> _logger;

    public OpenAiMatchingService(
        HttpClient http,
        IConfiguration configuration,
        ICatalogoAdminRepository config,
        ILogger<OpenAiMatchingService> logger)
    {
        _http = http;
        _configuration = configuration;
        _config = config;
        _logger = logger;
    }

    public async Task<IReadOnlyList<MatchScoreResult>> AvaliarCompatibilidadeAsync(
        TemaGrupoInput tema,
        IReadOnlyList<PerfilProfessorInput> professores,
        CancellationToken ct = default)
    {
        var pesos = await CarregarPesosAsync(ct);
        var apiKey = _configuration["OpenAI:ApiKey"];
        if (string.IsNullOrWhiteSpace(apiKey) || apiKey == "CHANGE_ME")
        {
            _logger.LogWarning("OpenAI ApiKey não configurada. Usando matching heurístico local.");
            return MatchingHeuristico(tema, professores, pesos);
        }

        try
        {
            var model = _configuration["OpenAI:Model"] ?? "gpt-4o-mini";
            var prompt = MontarPrompt(tema, professores);

            using var request = new HttpRequestMessage(HttpMethod.Post, "https://api.openai.com/v1/chat/completions");
            request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", apiKey);
            request.Content = new StringContent(JsonSerializer.Serialize(new
            {
                model,
                temperature = 0.2,
                response_format = new { type = "json_object" },
                messages = new object[]
                {
                    new
                    {
                        role = "system",
                        content = "Você é um assistente de matching acadêmico entre temas de TCC e professores orientadores. Responda apenas JSON válido."
                    },
                    new { role = "user", content = prompt }
                }
            }), Encoding.UTF8, "application/json");

            using var response = await _http.SendAsync(request, ct);
            response.EnsureSuccessStatusCode();

            var payload = await response.Content.ReadFromJsonAsync<OpenAiChatResponse>(cancellationToken: ct);
            var content = payload?.Choices?.FirstOrDefault()?.Message?.Content;
            if (string.IsNullOrWhiteSpace(content))
                return MatchingHeuristico(tema, professores, pesos);

            var parsed = JsonSerializer.Deserialize<OpenAiMatchPayload>(content, new JsonSerializerOptions
            {
                PropertyNameCaseInsensitive = true
            });

            if (parsed?.Sugestoes is null || parsed.Sugestoes.Count == 0)
                return MatchingHeuristico(tema, professores, pesos);

            var porId = professores.ToDictionary(p => p.ProfessorId);
            return parsed.Sugestoes
                .Where(s => porId.ContainsKey(s.ProfessorId))
                .Select(s =>
                {
                    var prof = porId[s.ProfessorId];
                    var notas = MatchScoreCalculator.Montar(
                        s.Tematica,
                        s.Tecnologias,
                        s.Experiencia,
                        tema.Areas,
                        prof);
                    var score = MatchScoreCalculator.CalcularFinal(notas, pesos);
                    var just = string.IsNullOrWhiteSpace(s.Justificativa)
                        ? "Compatibilidade sugerida pela IA."
                        : s.Justificativa;
                    return new MatchScoreResult(s.ProfessorId, score, just, notas);
                })
                .OrderByDescending(x => x.Score)
                .ToList();
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Falha ao consultar OpenAI. Fallback heurístico.");
            return MatchingHeuristico(tema, professores, pesos);
        }
    }

    private async Task<MatchScoreCalculator.Pesos> CarregarPesosAsync(CancellationToken ct)
    {
        try
        {
            var cfg = await _config.ObterConfigAsync("MatchPesos", ct);
            if (cfg is null || string.IsNullOrWhiteSpace(cfg.ValorJson))
                return new MatchScoreCalculator.Pesos();

            using var doc = JsonDocument.Parse(cfg.ValorJson);
            var root = doc.RootElement;
            decimal Read(string key, decimal fallback) =>
                root.TryGetProperty(key, out var p) && p.TryGetDecimal(out var v) ? v : fallback;

            return new MatchScoreCalculator.Pesos(
                Read("tematica", MatchScoreCalculator.PesoTematica),
                Read("tecnologias", MatchScoreCalculator.PesoTecnologias),
                Read("area", MatchScoreCalculator.PesoArea),
                Read("experiencia", MatchScoreCalculator.PesoExperiencia),
                Read("disponibilidade", MatchScoreCalculator.PesoDisponibilidade),
                Read("balanceamento", MatchScoreCalculator.PesoBalanceamento));
        }
        catch (Exception ex)
        {
            _logger.LogWarning(ex, "Falha ao carregar MatchPesos. Usando pesos padrão.");
            return new MatchScoreCalculator.Pesos();
        }
    }

    private static string MontarPrompt(TemaGrupoInput tema, IReadOnlyList<PerfilProfessorInput> professores)
    {
        var sb = new StringBuilder();
        sb.AppendLine("Avalie a compatibilidade entre o tema do grupo de TCC e cada professor.");
        sb.AppendLine("Para cada professor, atribua notas de 0 a 100 para:");
        sb.AppendLine("- tematica: alinhamento do tema/resumo/objetivos com a atuação do professor");
        sb.AppendLine("- tecnologias: aderência das tecnologias do projeto às do professor");
        sb.AppendLine("- experiencia: experiência relevante (bio, keywords, trajetória)");
        sb.AppendLine("Retorne JSON exatamente no formato:");
        sb.AppendLine("{\"sugestoes\":[{\"professorId\":\"guid\",\"tematica\":0,\"tecnologias\":0,\"experiencia\":0,\"justificativa\":\"texto\"}]}");
        sb.AppendLine();
        sb.AppendLine($"Grupo: {tema.Titulo}");
        sb.AppendLine($"Tema: {tema.Tema}");
        sb.AppendLine($"Resumo: {tema.Resumo}");
        sb.AppendLine($"Objetivos: {tema.Objetivos}");
        sb.AppendLine($"Palavras-chave: {tema.PalavrasChave}");
        sb.AppendLine($"Tecnologias do grupo: {string.Join(", ", tema.Tecnologias)}");
        sb.AppendLine($"Áreas do grupo: {string.Join(", ", tema.Areas)}");
        sb.AppendLine();
        sb.AppendLine("Professores:");
        foreach (var p in professores)
        {
            sb.AppendLine($"- Id: {p.ProfessorId}");
            sb.AppendLine($"  Nome: {p.Nome}");
            sb.AppendLine($"  Biografia: {p.Biografia}");
            sb.AppendLine($"  Palavras-chave: {p.PalavrasChave}");
            sb.AppendLine($"  Áreas: {string.Join(", ", p.Areas)}");
            sb.AppendLine($"  Tecnologias: {string.Join(", ", p.Tecnologias)}");
            sb.AppendLine($"  Vagas: {p.VagasDisponiveis}; Carga atual: {p.CargaOrientacoes}");
        }

        return sb.ToString();
    }

    private static IReadOnlyList<MatchScoreResult> MatchingHeuristico(
        TemaGrupoInput tema,
        IReadOnlyList<PerfilProfessorInput> professores,
        MatchScoreCalculator.Pesos pesos)
    {
        var tokensTema = Tokenizar($"{tema.Titulo} {tema.Tema} {tema.Resumo} {tema.PalavrasChave} {tema.Objetivos}");
        var techsGrupo = tema.Tecnologias.Select(t => t.Trim().ToLowerInvariant()).Where(t => t.Length > 0).ToHashSet();

        return professores.Select(p =>
        {
            var tokensProf = Tokenizar($"{p.Nome} {p.Biografia} {p.PalavrasChave} {string.Join(' ', p.Areas)}");
            var tematica = JaccardPercent(tokensTema, tokensProf);

            var techsProf = p.Tecnologias.Select(t => t.Trim().ToLowerInvariant()).Where(t => t.Length > 0).ToHashSet();
            var tecnologias = techsGrupo.Count == 0 || techsProf.Count == 0
                ? JaccardPercent(tokensTema, Tokenizar(string.Join(' ', p.Tecnologias)))
                : JaccardPercent(techsGrupo, techsProf);

            var tokensExp = Tokenizar($"{p.Biografia} {p.PalavrasChave} {string.Join(' ', p.Areas)} {string.Join(' ', p.Tecnologias)}");
            var experiencia = JaccardPercent(tokensTema, tokensExp);

            var notas = MatchScoreCalculator.Montar(tematica, tecnologias, experiencia, tema.Areas, p);
            var score = MatchScoreCalculator.CalcularFinal(notas, pesos);

            var comuns = tokensTema.Intersect(tokensProf).Take(5).ToList();
            var justificativa = comuns.Count > 0
                ? $"Sobreposição de termos: {string.Join(", ", comuns)}. Score ponderado: {score}."
                : $"Baixa sobreposição lexical; score ponderado {score}. Revisão manual recomendada.";

            return new MatchScoreResult(p.ProfessorId, score, justificativa, notas);
        })
        .OrderByDescending(x => x.Score)
        .ToList();
    }

    private static decimal JaccardPercent(HashSet<string> a, HashSet<string> b)
    {
        if (a.Count == 0 || b.Count == 0) return 0;
        var inter = a.Intersect(b).Count();
        var uni = a.Union(b).Count();
        return uni == 0 ? 0 : Math.Round((decimal)inter / uni * 100m, 2);
    }

    private static HashSet<string> Tokenizar(string texto) =>
        texto.ToLowerInvariant()
            .Split([' ', ',', '.', ';', ':', '-', '_', '/', '\\', '\n', '\r', '\t'],
                StringSplitOptions.RemoveEmptyEntries | StringSplitOptions.TrimEntries)
            .Where(t => t.Length > 3)
            .ToHashSet();

    private sealed class OpenAiChatResponse
    {
        public List<Choice>? Choices { get; set; }
    }

    private sealed class Choice
    {
        public Message? Message { get; set; }
    }

    private sealed class Message
    {
        public string? Content { get; set; }
    }

    private sealed class OpenAiMatchPayload
    {
        [JsonPropertyName("sugestoes")]
        public List<OpenAiSugestao>? Sugestoes { get; set; }
    }

    private sealed class OpenAiSugestao
    {
        public Guid ProfessorId { get; set; }
        public decimal Tematica { get; set; }
        public decimal Tecnologias { get; set; }
        public decimal Experiencia { get; set; }
        public string Justificativa { get; set; } = string.Empty;
    }
}
