using MediatR;
using OrientAI.Application.Common;
using OrientAI.Application.Erp;
using OrientAI.Application.Interfaces;
using OrientAI.Domain.Entities;
using OrientAI.Domain.Enums;
using OrientAI.Domain.Interfaces;

namespace OrientAI.Application.Propostas;

public record AnexarDocumentoCommand(
    Guid PropostaId,
    Guid UsuarioId,
    string NomeArquivo,
    string? ContentType,
    Stream Conteudo,
    long TamanhoBytes) : IRequest<Result<DocumentoDto>>;

public record ArquivoDownloadDto(Stream Conteudo, string ContentType, string NomeArquivo);

public record BaixarDocumentoQuery(Guid PropostaId, Guid DocumentoId)
    : IRequest<Result<ArquivoDownloadDto>>;

public class AnexarDocumentoCommandHandler : IRequestHandler<AnexarDocumentoCommand, Result<DocumentoDto>>
{
    public const long TamanhoMaximoBytes = 10 * 1024 * 1024;

    private static readonly HashSet<string> ExtensoesPermitidas = new(StringComparer.OrdinalIgnoreCase)
    {
        ".pdf", ".doc", ".docx"
    };

    private readonly IPropostaRepository _propostas;
    private readonly IGrupoTccRepository _grupos;
    private readonly IAlunoRepository _alunos;
    private readonly ICatalogoAdminRepository _admin;
    private readonly IFileStorage _files;
    private readonly IUnitOfWork _uow;

    public AnexarDocumentoCommandHandler(
        IPropostaRepository propostas,
        IGrupoTccRepository grupos,
        IAlunoRepository alunos,
        ICatalogoAdminRepository admin,
        IFileStorage files,
        IUnitOfWork uow)
    {
        _propostas = propostas;
        _grupos = grupos;
        _alunos = alunos;
        _admin = admin;
        _files = files;
        _uow = uow;
    }

    public async Task<Result<DocumentoDto>> Handle(AnexarDocumentoCommand request, CancellationToken ct)
    {
        if (request.TamanhoBytes <= 0)
            return Result<DocumentoDto>.Fail("Arquivo vazio.");

        if (request.TamanhoBytes > TamanhoMaximoBytes)
            return Result<DocumentoDto>.Fail("Arquivo excede o limite de 10 MB.");

        var nomeOriginal = Path.GetFileName(request.NomeArquivo?.Trim() ?? string.Empty);
        if (string.IsNullOrWhiteSpace(nomeOriginal))
            return Result<DocumentoDto>.Fail("Nome do arquivo inválido.");

        if (nomeOriginal.Length > 260)
            nomeOriginal = nomeOriginal[..260];

        var ext = Path.GetExtension(nomeOriginal);
        if (!ExtensoesPermitidas.Contains(ext))
            return Result<DocumentoDto>.Fail("Formato não permitido. Use PDF, DOC ou DOCX.");

        var contentType = ext.ToLowerInvariant() switch
        {
            ".pdf" => "application/pdf",
            ".doc" => "application/msword",
            ".docx" => "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            _ => "application/octet-stream"
        };

        var aluno = await _alunos.ObterPorUsuarioIdAsync(request.UsuarioId, ct);
        if (aluno is null)
            return Result<DocumentoDto>.Fail("Somente alunos podem anexar documentos.");

        var proposta = await _propostas.ObterPorIdAsync(request.PropostaId, ct);
        if (proposta is null)
            return Result<DocumentoDto>.Fail("Proposta não encontrada.");

        var grupo = await _grupos.ObterPorIdAsync(proposta.GrupoTccId, ct);
        if (grupo is null)
            return Result<DocumentoDto>.Fail("Grupo não encontrado.");

        if (!grupo.Membros.Any(m => m.AlunoId == aluno.Id && m.StatusConvite == StatusConviteGrupo.Aceito))
            return Result<DocumentoDto>.Fail("Você não é membro deste grupo.");

        var nomeStorage = $"{Guid.NewGuid():N}{ext.ToLowerInvariant()}";
        var pasta = Path.Combine("propostas", proposta.Id.ToString("N"));
        string caminho;
        try
        {
            caminho = await _files.SalvarAsync(pasta, nomeStorage, request.Conteudo, ct);
        }
        catch (Exception)
        {
            return Result<DocumentoDto>.Fail("Falha ao gravar o arquivo.");
        }

        var doc = DocumentoProposta.Criar(
            proposta.Id,
            nomeOriginal,
            caminho,
            contentType,
            request.TamanhoBytes,
            request.UsuarioId);

        await _admin.AdicionarDocumentoAsync(doc, ct);
        await _uow.SaveChangesAsync(ct);

        return Result<DocumentoDto>.Ok(new DocumentoDto(
            doc.Id, doc.NomeArquivo, doc.ContentType, doc.TamanhoBytes, doc.CriadoEm));
    }
}

public class BaixarDocumentoQueryHandler : IRequestHandler<BaixarDocumentoQuery, Result<ArquivoDownloadDto>>
{
    private readonly ICatalogoAdminRepository _admin;
    private readonly IFileStorage _files;

    public BaixarDocumentoQueryHandler(ICatalogoAdminRepository admin, IFileStorage files)
    {
        _admin = admin;
        _files = files;
    }

    public async Task<Result<ArquivoDownloadDto>> Handle(BaixarDocumentoQuery request, CancellationToken ct)
    {
        var doc = await _admin.ObterDocumentoAsync(request.DocumentoId, ct);
        if (doc is null || doc.PropostaId != request.PropostaId)
            return Result<ArquivoDownloadDto>.Fail("Documento não encontrado.");

        var stream = await _files.AbrirLeituraAsync(doc.Caminho, ct);
        if (stream is null)
            return Result<ArquivoDownloadDto>.Fail("Arquivo não encontrado no armazenamento.");

        return Result<ArquivoDownloadDto>.Ok(new ArquivoDownloadDto(
            stream,
            string.IsNullOrWhiteSpace(doc.ContentType) ? "application/octet-stream" : doc.ContentType,
            doc.NomeArquivo));
    }
}
