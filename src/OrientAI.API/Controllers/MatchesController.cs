using MediatR;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using OrientAI.Application.Matches.Commands.AprovarOrientacao;
using OrientAI.Application.Matches.Commands.GerarSugestoes;
using OrientAI.Application.Matches.Commands.RejeitarOrientacao;
using OrientAI.Application.Matches.Queries.ListarSugestoes;

namespace OrientAI.API.Controllers;

[Route("api/matches")]
[Authorize]
public class MatchesController : ApiControllerBase
{
    private readonly IMediator _mediator;

    public MatchesController(IMediator mediator) => _mediator = mediator;

    public record GerarRequest(int TopN = 5);
    public record DecisaoRequest(string? Observacao);

    [HttpPost("grupos/{grupoId:guid}/gerar")]
    [Authorize(Policy = "Coordenador")]
    public async Task<ActionResult<IReadOnlyList<SugestaoMatchDto>>> Gerar(
        Guid grupoId,
        [FromBody] GerarRequest? request,
        CancellationToken ct)
        => FromResult(await _mediator.Send(
            new GerarSugestoesMatchCommand(grupoId, UsuarioId, request?.TopN ?? 5), ct));

    [HttpGet("grupos/{grupoId:guid}")]
    public async Task<ActionResult<IReadOnlyList<SugestaoMatchDto>>> Listar(Guid grupoId, CancellationToken ct)
        => FromResult(await _mediator.Send(new ListarSugestoesPorGrupoQuery(grupoId), ct));

    [HttpPost("{sugestaoId:guid}/aprovar")]
    [Authorize(Policy = "Coordenador")]
    public async Task<ActionResult> Aprovar(Guid sugestaoId, [FromBody] DecisaoRequest? request, CancellationToken ct)
        => FromResult(await _mediator.Send(
            new AprovarOrientacaoCommand(sugestaoId, UsuarioId, request?.Observacao), ct));

    [HttpPost("{sugestaoId:guid}/rejeitar")]
    [Authorize(Policy = "Coordenador")]
    public async Task<ActionResult> Rejeitar(Guid sugestaoId, [FromBody] DecisaoRequest? request, CancellationToken ct)
        => FromResult(await _mediator.Send(
            new RejeitarOrientacaoCommand(sugestaoId, UsuarioId, request?.Observacao), ct));
}
