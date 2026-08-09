using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;
using OrientAI.Application.Interfaces;
using OrientAI.Domain.Interfaces;
using OrientAI.Infrastructure.Auth;
using OrientAI.Infrastructure.OpenAI;
using OrientAI.Infrastructure.Persistence;
using OrientAI.Infrastructure.Persistence.Repositories;
using OrientAI.Infrastructure.Storage;

namespace OrientAI.Infrastructure;

public static class DependencyInjection
{
    public static IServiceCollection AddInfrastructure(this IServiceCollection services, string connectionString)
    {
        services.AddDbContext<AppDbContext>(options =>
            options.UseSqlServer(connectionString));

        services.AddScoped<IUnitOfWork, UnitOfWork>();
        services.AddScoped<IUsuarioRepository, UsuarioRepository>();
        services.AddScoped<IAlunoRepository, AlunoRepository>();
        services.AddScoped<IProfessorRepository, ProfessorRepository>();
        services.AddScoped<IGrupoTccRepository, GrupoTccRepository>();
        services.AddScoped<ISugestaoMatchRepository, SugestaoMatchRepository>();
        services.AddScoped<IAreaPesquisaRepository, AreaPesquisaRepository>();
        services.AddScoped<IDecisaoOrientacaoRepository, DecisaoOrientacaoRepository>();
        services.AddScoped<IPeriodoRepository, PeriodoRepository>();
        services.AddScoped<ITecnologiaRepository, TecnologiaRepository>();
        services.AddScoped<IPropostaRepository, PropostaRepository>();
        services.AddScoped<IAlocacaoRepository, AlocacaoRepository>();
        services.AddScoped<INotificacaoRepository, NotificacaoRepository>();
        services.AddScoped<ICatalogoAdminRepository, CatalogoAdminRepository>();

        var uploadsRoot = Path.Combine(AppContext.BaseDirectory, "App_Data", "uploads");
        services.AddSingleton<IFileStorage>(_ => new LocalFileStorage(uploadsRoot));

        services.AddScoped<ITokenService, JwtTokenService>();
        services.AddScoped<IPasswordHasher, BcryptPasswordHasher>();
        services.AddHttpClient<IOpenAiMatchingService, OpenAiMatchingService>();

        return services;
    }

    public static Task SeedAsync(this IServiceProvider services) =>
        DemoDataSeeder.SeedAsync(services);
}
