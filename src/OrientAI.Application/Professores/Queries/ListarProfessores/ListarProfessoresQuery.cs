using MediatR;
using OrientAI.Application.Common;
using OrientAI.Application.Professores.Commands.AtualizarPerfil;
using OrientAI.Domain.Interfaces;

namespace OrientAI.Application.Professores.Queries.ListarProfessores;

public record ListarProfessoresQuery : IRequest<Result<IReadOnlyList<ProfessorDto>>>;

public class ListarProfessoresQueryHandler
    : IRequestHandler<ListarProfessoresQuery, Result<IReadOnlyList<ProfessorDto>>>
{
    private readonly IProfessorRepository _professores;

    public ListarProfessoresQueryHandler(IProfessorRepository professores) => _professores = professores;

    public async Task<Result<IReadOnlyList<ProfessorDto>>> Handle(
        ListarProfessoresQuery request,
        CancellationToken cancellationToken)
    {
        var lista = await _professores.ListarTodosAsync(cancellationToken);
        return Result<IReadOnlyList<ProfessorDto>>.Ok(lista.Select(AtualizarPerfilProfessorCommandHandler.Map).ToList());
    }
}
