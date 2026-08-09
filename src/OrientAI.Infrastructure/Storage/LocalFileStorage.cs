using OrientAI.Application.Interfaces;

namespace OrientAI.Infrastructure.Storage;

public sealed class LocalFileStorage : IFileStorage
{
    private readonly string _root;

    public LocalFileStorage(string rootPath)
    {
        _root = Path.GetFullPath(rootPath);
        Directory.CreateDirectory(_root);
    }

    public async Task<string> SalvarAsync(string pastaRelativa, string nomeArquivo, Stream conteudo, CancellationToken ct = default)
    {
        var pasta = SanitizarPasta(pastaRelativa);
        var nome = Path.GetFileName(nomeArquivo);
        if (string.IsNullOrWhiteSpace(nome))
            throw new ArgumentException("Nome de arquivo inválido.", nameof(nomeArquivo));

        var dir = Path.Combine(_root, pasta);
        Directory.CreateDirectory(dir);

        var full = Path.Combine(dir, nome);
        await using var fs = new FileStream(full, FileMode.CreateNew, FileAccess.Write, FileShare.None);
        await conteudo.CopyToAsync(fs, ct);

        return Path.Combine(pasta, nome).Replace('\\', '/');
    }

    public Task<Stream?> AbrirLeituraAsync(string caminhoRelativo, CancellationToken ct = default)
    {
        ct.ThrowIfCancellationRequested();
        if (string.IsNullOrWhiteSpace(caminhoRelativo))
            return Task.FromResult<Stream?>(null);

        var full = Path.GetFullPath(Path.Combine(_root, caminhoRelativo.Replace('/', Path.DirectorySeparatorChar)));
        if (!full.StartsWith(_root, StringComparison.OrdinalIgnoreCase) || !File.Exists(full))
            return Task.FromResult<Stream?>(null);

        Stream stream = new FileStream(full, FileMode.Open, FileAccess.Read, FileShare.Read);
        return Task.FromResult<Stream?>(stream);
    }

    private static string SanitizarPasta(string pastaRelativa)
    {
        var parts = pastaRelativa
            .Replace('\\', '/')
            .Split('/', StringSplitOptions.RemoveEmptyEntries | StringSplitOptions.TrimEntries)
            .Where(p => p is not "." and not "..")
            .ToArray();
        return Path.Combine(parts);
    }
}
