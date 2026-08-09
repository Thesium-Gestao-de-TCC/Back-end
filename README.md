# Thesium — Back-end

API .NET 8 (Clean Architecture) do ERP acadêmico de gestão de TCC.

A IA sugere; o coordenador decide.

## Conteúdo

```
Back-end/
├── OrientAI.sln
├── scripts/
│   ├── setup.ps1      # SQL (../Database) + restore
│   └── run-api.ps1    # sobe a API
├── src/
│   ├── OrientAI.API/
│   ├── OrientAI.Application/
│   ├── OrientAI.Domain/
│   └── OrientAI.Infrastructure/
└── docs/              # Documentação do produto / TCC
```

## Pré-requisitos

- [.NET 8 SDK](https://dotnet.microsoft.com/download)
- SQL Server via repo **Database** (Docker)
- (Opcional) chave OpenAI em `src/OrientAI.API/appsettings.json`

## Subir

Com a pasta `Database` ao lado (`Thesium/Database`):

```powershell
cd Back-end
.\scripts\setup.ps1
.\scripts\run-api.ps1
```

| Recurso | URL |
|---------|-----|
| API / Swagger | http://localhost:5049/swagger |

Na primeira execução a API aplica **migrations** e a **massa demo**.

## Connection string padrão

`src/OrientAI.API/appsettings.json`:

```
Server=localhost,1433;Database=OrientAI;User Id=sa;Password=OrientAI_Sql@2026!;TrustServerCertificate=True;MultipleActiveResultSets=true
```

## Logins demo

| Perfil | E-mail | Senha |
|--------|--------|-------|
| Coordenador | `coordenador@orientai.local` | `Coord@123` |
| Admin | `admin@orientai.local` | `Admin@123` |
| Professor | `prof.ana@orientai.local` | `Prof@123` |
| Aluno | `aluno.ana@orientai.local` | `Aluno@123` |

Mais contas: `docs/MASSA-DEMO.md`.

## Documentação

| Doc | Conteúdo |
|-----|----------|
| [COMO-RODAR](docs/COMO-RODAR.md) | Passo a passo detalhado |
| [MASSA-DEMO](docs/MASSA-DEMO.md) | Seed e roteiro de teste |
| [ERP-ONDAS](docs/ERP-ONDAS.md) | Ondas do produto |
| [01–07](docs/) | Arquitetura, BD, API, telas, IA |
