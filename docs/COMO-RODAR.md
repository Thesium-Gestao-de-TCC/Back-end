# Thesium — Onde está cada coisa e como rodar

Os repositórios ficam lado a lado em `Thesium/`:

```
Thesium/
├── Database/     ← SQL Server (Docker) + schema de referência
├── Back-end/     ← API .NET 8 + docs + migrations
└── Front-end/    ← Angular 20
```

---

## Mapa das pastas

```
Database/
├── docker-compose.yml
├── OrientAI_Schema.sql
└── scripts/start-sql.ps1, drop-db.ps1

Back-end/
├── OrientAI.sln
├── docs/
├── scripts/setup.ps1, run-api.ps1
└── src/
    ├── OrientAI.API/            ← API REST + Swagger
    ├── OrientAI.Application/
    ├── OrientAI.Domain/
    └── OrientAI.Infrastructure/ ← EF Core, JWT, OpenAI, migrations

Front-end/
├── scripts/setup.ps1, run-web.ps1
└── orientai-web/                ← Angular 20
    └── src/app/
        ├── core/
        ├── layouts/
        └── features/
```

| O que você quer | Onde abrir |
|-----------------|------------|
| Rodar a API | `Back-end/src/OrientAI.API` |
| Código das telas Angular | `Front-end/orientai-web/src/app/features` |
| Documentação teórica | `Back-end/docs/` |
| Script do banco | `Database/OrientAI_Schema.sql` |
| Connection string / JWT / OpenAI | `Back-end/src/OrientAI.API/appsettings.json` |

---

## Pré-requisitos

1. **.NET 8 SDK** — https://dotnet.microsoft.com/download
2. **Docker Desktop** — SQL Server via repo Database
3. **Node.js 20+** e npm — https://nodejs.org
4. (Opcional) chave **OpenAI** em `appsettings.json` — sem chave o match usa heurística local

---

## 1) Configurar o banco

```powershell
cd Database
.\scripts\start-sql.ps1
```

Connection string (já configurada no Back-end):

```
Server=localhost,1433;Database=OrientAI;User Id=sa;Password=OrientAI_Sql@2026!;TrustServerCertificate=True;MultipleActiveResultSets=true
```

Na primeira execução da API, as **migrations** e o **seed** rodam automaticamente.

---

## 2) Rodar o Backend (API)

```powershell
cd Back-end
dotnet restore OrientAI.sln
dotnet run --project src/OrientAI.API --launch-profile http
# ou
.\scripts\run-api.ps1
```

| Recurso | Endereço |
|---------|----------|
| **API** | http://localhost:5049 |
| **Swagger** | http://localhost:5049/swagger |

Base usada pelo Angular: `http://localhost:5049/api`

### Logins da massa de demonstração

| Perfil | E-mail | Senha |
|--------|--------|-------|
| Admin | `admin@orientai.local` | `Admin@123` |
| Coordenador | `coordenador@orientai.local` | `Coord@123` |
| Professora (IA) | `prof.ana@orientai.local` | `Prof@123` |
| Aluna líder | `aluno.ana@orientai.local` | `Aluno@123` |

Outros: ver `MASSA-DEMO.md`.

Para **recriar a massa do zero**:

```powershell
cd Database
.\scripts\drop-db.ps1
cd ..\Back-end
.\scripts\run-api.ps1
```

---

## 3) Rodar o Frontend (Angular)

Em **outro** terminal (deixe a API rodando):

```powershell
cd Front-end\orientai-web
npm.cmd install
npm.cmd start
# ou a partir de Front-end:
.\scripts\run-web.ps1
```

> **Windows / PowerShell:** se aparecer erro de *execução de scripts desabilitada*, use `npm.cmd` ou:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

| Recurso | Endereço |
|---------|----------|
| **Aplicação** | http://localhost:4200 |

Se a API estiver em outra URL, edite:

`Front-end/orientai-web/src/environments/environment.ts`

```ts
apiUrl: 'http://localhost:5049/api'
```

---

## 4) Problemas comuns

| Problema | O que fazer |
|----------|-------------|
| Erro de conexão com SQL | Confirme `Database\scripts\start-sql.ps1` e a connection string |
| Falha no login | Confirme a API em http://localhost:5049/swagger e `environment.ts` com porta **5049** |
| Angular não chama a API | Confirme CORS (`Cors:Origins` inclui `http://localhost:4200`) |
| `npm` bloqueado no PowerShell | Use `npm.cmd` |
| Match “fraco” sem IA | Coloque a chave em `OpenAI:ApiKey` |

---

## Resumo rápido

```powershell
# Terminal 1 — SQL
cd Database
.\scripts\start-sql.ps1

# Terminal 2 — API
cd Back-end
.\scripts\run-api.ps1
# → http://localhost:5049/swagger

# Terminal 3 — Angular
cd Front-end
.\scripts\run-web.ps1
# → http://localhost:4200
```
