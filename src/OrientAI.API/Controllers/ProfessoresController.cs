using MediatR;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using OrientAI.Application.Professores.Commands.AtualizarPerfil;
using OrientAI.Application.Professores.Queries.ListarProfessores;
using OrientAI.Application.Professores.Queries.ObterProfessor;

namespace OrientAI.API.Controllers;

[Route("api/professores")]
[Authorize]
public class ProfessoresController : ApiControllerBase
{
    private readonly IMediator _mediator;

    public ProfessoresController(IMediator mediator) => _mediator = mediator;

    public record AtualizarPerfilRequest(
        string? Biografia,
        string? PalavrasChave,
        int VagasDisponiveis,
        bool AceitaOrientacao,
        List<Guid> AreaIds,
        List<Guid>? TecnologiaIds);

    [HttpGet]
    public async Task<ActionResult<IReadOnlyList<ProfessorDto>>> Listar(CancellationToken ct)
        => FromResult(await _mediator.Send(new ListarProfessoresQuery(), ct));

    [HttpGet("me")]
    [Authorize(Policy = "Professor")]
    public async Task<ActionResult<ProfessorDto>> MeuPerfil(CancellationToken ct)
        => FromResult(await _mediator.Send(new ObterMeuPerfilProfessorQuery(UsuarioId), ct));

    [HttpGet("{id:guid}")]
    public async Task<ActionResult<ProfessorDto>> Obter(Guid id, CancellationToken ct)
        => FromResult(await _mediator.Send(new ObterProfessorQuery(id), ct));

    [HttpPut("me/perfil")]
    [Authorize(Policy = "Professor")]
    public async Task<ActionResult<ProfessorDto>> AtualizarPerfil(
        [FromBody] AtualizarPerfilRequest request,
        CancellationToken ct)
        => FromResult(await _mediator.Send(new AtualizarPerfilProfessorCommand(
            UsuarioId,
            request.Biografia,
            request.PalavrasChave,
            request.VagasDisponiveis,
            request.AceitaOrientacao,
            request.AreaIds ?? new List<Guid>(),
            request.TecnologiaIds ?? new List<Guid>()), ct));
}
