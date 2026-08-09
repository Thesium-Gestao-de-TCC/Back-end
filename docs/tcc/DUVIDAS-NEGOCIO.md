# Thesium — Dúvidas de negócio

Respostas às dúvidas levantadas nos testes sobre entidades e seções da aplicação.

---

## Áreas, Tecnologias e Linhas de Pesquisa

São o **catálogo acadêmico** usado para descrever o trabalho dos alunos e a expertise dos professores. O algoritmo de match compara esses dados.

| Entidade | Para que serve | Onde aparece |
|----------|----------------|--------------|
| **Áreas** | Domínios amplos (ex.: Inteligência Artificial, Engenharia de Software, Banco de Dados). | Proposta do grupo (área principal), perfil do professor, score de *área* no match. |
| **Tecnologias** | Ferramentas/stack (C#, Angular, Python, OpenAI…). | Proposta, perfil do professor, score de *tecnologias* no match. |
| **Linhas de pesquisa** | Recorte mais específico dentro de uma área (ex.: “Visão computacional aplicada à saúde”). | Catálogo acadêmico; ligação com área; apoio à organização da pesquisa institucional. |

**Fluxo típico**

1. Coordenação cadastra Áreas e Tecnologias (e Linhas, se usar).
2. Professor marca no perfil as áreas/tecnologias em que orienta.
3. Aluno, na proposta, escolhe área principal e tecnologias do TCC.
4. No match, o sistema pontua a sobreposição entre grupo e professor.

Itens **inativos** deixam de aparecer nas opções de seleção (propostas/perfis), mas permanecem no histórico administrativo.

---

## Pesos de IA

Na tela **Pesos IA** (`/config-ia`) ficam os pesos do score final de compatibilidade:

| Chave | Significado (padrão) |
|-------|----------------------|
| `tematica` | Alinhamento do tema/resumo com a atuação do professor (**0,40**) |
| `tecnologias` | Aderência da stack (**0,25**) |
| `area` | Sobreposição de áreas (**0,15**) |
| `experiencia` | Bio/keywords/trajetória (**0,10**) |
| `disponibilidade` | Vagas abertas do professor (**0,05**) |
| `balanceamento` | Carga atual de orientações (**0,05**) |

A soma deve aproximar **1,0**. Esses pesos são lidos na geração do match (heurística local ou pós-processamento das notas da OpenAI).

A IA **sugere**; o coordenador **aprova** a orientação.

---

## Seção E-mails

A tela **E-mails** é a **fila outbox** de mensagens transacionais geradas pelo sistema, por exemplo:

- boas-vindas ao criar usuário;
- e-mail de reset de senha;
- outros avisos enfileirados pelo backend.

Cada linha mostra destinatário, assunto, status (`Pendente`, `Enviado`, `Falha`) e data.

Hoje o envio SMTP real pode estar **desabilitado** na configuração (`Smtp` / `enabled: false`). Mesmo assim a outbox registra o que *seria* enviado — útil para auditoria e testes sem provedor de e-mail.

Não é uma caixa de entrada institucional nem um cliente de e-mail para conversas manuais.

---

## Campo “Código” em Cursos

No cadastro de **Cursos**, **Código** é a **sigla acadêmica** (ex.: `CC`, `SI`, `ADS`), usada em listagens e relatórios.

Não é ID interno do banco (GUID). Em **Turmas** não há código próprio: a turma tem *nome* + *curso* + *ano/semestre* (ex.: `2026.1`).

---

## Referência rápida do ciclo

```
Áreas / Tecnologias / Linhas  →  Perfis e Propostas
                ↓
         Pesos IA (score)
                ↓
     Match → Aprovação → Orientador no Grupo
                ↓
     E-mails (outbox de avisos do sistema)
```
