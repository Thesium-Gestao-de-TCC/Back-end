using Microsoft.EntityFrameworkCore.Migrations;

#nullable disable

namespace OrientAI.Infrastructure.Persistence.Migrations
{
    /// <inheritdoc />
    public partial class SugestaoMatchUniquePendenteOnly : Migration
    {
        /// <inheritdoc />
        protected override void Up(MigrationBuilder migrationBuilder)
        {
            migrationBuilder.DropIndex(
                name: "IX_SugestoesMatch_GrupoTccId_ProfessorId",
                table: "SugestoesMatch");

            migrationBuilder.DropIndex(
                name: "IX_SugestoesMatch_GrupoTccId_Ranking",
                table: "SugestoesMatch");

            migrationBuilder.CreateIndex(
                name: "IX_SugestoesMatch_GrupoTccId_ProfessorId",
                table: "SugestoesMatch",
                columns: new[] { "GrupoTccId", "ProfessorId" },
                unique: true,
                filter: "[Status] = 1");

            migrationBuilder.CreateIndex(
                name: "IX_SugestoesMatch_GrupoTccId_Ranking",
                table: "SugestoesMatch",
                columns: new[] { "GrupoTccId", "Ranking" },
                unique: true,
                filter: "[Status] = 1");
        }

        /// <inheritdoc />
        protected override void Down(MigrationBuilder migrationBuilder)
        {
            migrationBuilder.DropIndex(
                name: "IX_SugestoesMatch_GrupoTccId_ProfessorId",
                table: "SugestoesMatch");

            migrationBuilder.DropIndex(
                name: "IX_SugestoesMatch_GrupoTccId_Ranking",
                table: "SugestoesMatch");

            migrationBuilder.CreateIndex(
                name: "IX_SugestoesMatch_GrupoTccId_ProfessorId",
                table: "SugestoesMatch",
                columns: new[] { "GrupoTccId", "ProfessorId" },
                unique: true);

            migrationBuilder.CreateIndex(
                name: "IX_SugestoesMatch_GrupoTccId_Ranking",
                table: "SugestoesMatch",
                columns: new[] { "GrupoTccId", "Ranking" },
                unique: true);
        }
    }
}
