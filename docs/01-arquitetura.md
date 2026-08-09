# OrientAI — Arquitetura de Software

## Visão geral

O **OrientAI** é uma plataforma acadêmica de match assistido por IA entre grupos de TCC e professores orientadores. A IA sugere; o coordenador decide.

**Stack:** ASP.NET Core 8, Entity Framework Core, SQL Server, Angular 20, JWT, OpenAI API, Clean Architecture, Repository Pattern, CQRS (MediatR), FluentValidation, Swagger.

## Diagrama de camadas

```
┌─────────────────────────────────────────────────────────┐
│  Front-end/orientai-web (Angular 20 + Material)         │
│  Pages · Services · Guards · Interceptors · Models      │
└──────────────────────────┬──────────────────────────────┘
                           │ HTTPS + JWT Bearer
┌──────────────────────────▼──────────────────────────────┐
│  OrientAI.API                                           │
│  Controllers · Auth JWT · Swagger · CORS · Policies     │
└──────────────────────────┬──────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────┐
│  OrientAI.Application                                   │
│  Commands/Queries (MediatR) · DTOs · Validators ·       │
│  MatchScoreCalculator · Interfaces de serviços          │
└──────────────┬───────────────────────────┬──────────────┘
               │                           │
               ▼                           ▼
┌──────────────────────────┐  ┌───────────────────────────┐
│  OrientAI.Domain         │  │  OrientAI.Infrastructure  │
│  Entities · Enums ·      │  │  EF Core · Repositories · │
│  Repository interfaces   │  │  JWT · BCrypt · OpenAI    │
└──────────────────────────┘  └─────────────┬─────────────┘
                                            │
                                            ▼
                                   ┌────────────────┐
                                   │  SQL Server    │
                                   │  OpenAI API    │
                                   └────────────────┘
```

## Projetos da solution

| Projeto | Responsabilidade |
|---------|------------------|
| **OrientAI.Domain** | Entidades de negócio, enums, interfaces de repositório. Sem dependências externas. |
| **OrientAI.Application** | Casos de uso (CQRS via MediatR), DTOs, FluentValidation, cálculo ponderado do match, contratos de serviços (`IOpenAiMatchingService`, `ITokenService`). |
| **OrientAI.Infrastructure** | EF Core (`AppDbContext`), migrações, repositórios, JWT, BCrypt, cliente OpenAI, seed. |
| **OrientAI.API** | Host ASP.NET Core: controllers REST, autenticação, políticas de autorização, Swagger, DI. |
| **orientai-web** | SPA Angular 20 standalone com Angular Material. |

**Fluxo de dependências:** API → Application + Infrastructure; Infrastructure → Application → Domain.

## Fluxo da aplicação

1. **Aluno** registra-se, cria grupo e (opcionalmente) proposta formal.
2. **Professor** registra-se e atualiza perfil (áreas, tecnologias, vagas).
3. **Coordenador** gera sugestões de match para o grupo.
4. O serviço de matching obtém notas parciais (OpenAI ou heurística) e calcula score final ponderado.
5. Coordenador visualiza ranking, aprova ou rejeita.
6. Na aprovação: cria-se `Alocacao` + `HistoricoAlocacao` + `Notificacao`; decrementa vagas; grupo fica `Orientado`.

## Autenticação e autorização

- Usuário próprio (`Usuario`) com senha BCrypt (sem ASP.NET Identity).
- JWT Bearer com claims: `sub`, e-mail, nome, `perfil`/Role.
- Políticas: `Aluno`, `Professor`, `Coordenador` (Admin incluso em todas).

## Princípios

- Clean Architecture e SOLID.
- Controllers finos; regras de negócio em handlers e entidades.
- Repository + Unit of Work.
- CQRS quando o caso de uso justifica (comandos de escrita vs consultas).
- Validação com FluentValidation via pipeline MediatR.
