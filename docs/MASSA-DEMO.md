# Massa de demonstração Thesium

Seed automático em `DemoDataSeeder` (roda no startup da API se ainda não existir `aluno.ana@orientai.local`).

## Volume aproximado

| Área | Conteúdo |
|------|----------|
| Acadêmico | 12 áreas, 24 tecnologias, 5 cursos, 10 turmas, 10 linhas, 3 períodos |
| Pessoas | 1 admin, 1 coord, **18 professores**, **60 alunos** |
| Ciclo TCC | **25 grupos** em estados variados + propostas/matches |
| Operação | Dezenas de notificações, auditoria e e-mails outbox |

## Logins

| Perfil | E-mail | Senha |
|--------|--------|-------|
| Admin | `admin@orientai.local` | `Admin@123` |
| Coordenador | `coordenador@orientai.local` | `Coord@123` |
| Professor | `prof.ana@orientai.local` … `prof.rafael@orientai.local` | `Prof@123` |
| Aluno | `aluno.ana@orientai.local` e `alunoNN@orientai.local` | `Aluno@123` |
| Troca senha | `aluno.temp@orientai.local` | `Aluno@123` |
| Bloqueado | `aluno.bloqueado@orientai.local` | `Aluno@123` |

## Cenários (primeiros grupos)

1. **Thesium — Match de Orientadores** — ciclo completo (orientado + alocação).
2. **Portal de Monitoria Inteligente** — match **pendente**.
3. **Dashboard LGPD para IES** — rascunho + convites.
4. **Chatbot de Atendimento ao Aluno** — grupo sem proposta (empty state).

Os demais grupos intercalam: orientados, match pendente, rascunho, só grupo e proposta enviada.

## Recriar seed

```powershell
cd Database
.\scripts\drop-db.ps1

cd ..\Back-end
.\scripts\run-api.ps1
```
