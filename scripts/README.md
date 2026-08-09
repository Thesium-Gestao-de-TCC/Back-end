# Scripts — Back-end

Execute a partir da raiz do repositório `Back-end`.

| Script | Descrição |
|--------|-----------|
| `setup.ps1` | Sobe SQL (se `../Database` existir) + `dotnet restore` |
| `run-api.ps1` | Sobe a API (HTTP 5049) |

```powershell
cd Back-end
.\scripts\setup.ps1
.\scripts\run-api.ps1
```

Se o PowerShell bloquear scripts:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```
