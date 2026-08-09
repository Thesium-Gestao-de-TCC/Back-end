namespace OrientAI.Application.Interfaces;

public interface IFileStorage
{
    /// <summary>Persists the stream and returns a relative storage path.</summary>
    Task<string> SalvarAsync(string pastaRelativa, string nomeArquivo, Stream conteudo, CancellationToken ct = default);

    Task<Stream?> AbrirLeituraAsync(string caminhoRelativo, CancellationToken ct = default);
}
