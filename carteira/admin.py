"""Administração dos dados comerciais e consulta da trilha do ETL."""
from django.contrib import admin

from .models import Auditoria, Cliente, ClienteOriginal, Inconsistencia, Vendedor

# O cabeçalho identifica a administração. A aba mantém o contexto de cada tela.
admin.site.site_header = "Administração do Projeto Primora"
admin.site.site_title = "Projeto Primora"
admin.site.index_title = "Administração do Projeto Primora"


@admin.register(Vendedor)
class Responsaveis(admin.ModelAdmin):
    """Localiza o responsável pelo nome ou pelo número de cadastro."""

    list_display = ("nome_vendedor", "id_vendedor")
    search_fields = ("nome_vendedor", "=id_vendedor")


@admin.register(Cliente)
class Cadastros(admin.ModelAdmin):
    """Facilita a conferência dos clientes por vendedor e data de cadastro."""

    list_display = ("razao_social", "id_cliente", "vendedor", "bairro_normalizado")
    list_select_related = ("vendedor",)
    list_filter = ("vendedor", "data_cadastro_normalizado")
    search_fields = ("razao_social", "id_cliente", "cnpj_normalizado")
    autocomplete_fields = ("vendedor",)

    def get_readonly_fields(self, request, obj=None):
        """Impede que a troca de chave do cliente crie outro registro."""
        return ("id_cliente",) if obj else ()


class HistoricoProtegido(admin.ModelAdmin):
    """Reserva a escrita do histórico às rotinas de importação."""

    def has_add_permission(self, request):
        """Bloqueia inclusão manual de eventos do ETL."""
        return False

    def has_change_permission(self, request, obj=None):
        """Preserva os valores e motivos da origem."""
        return False

    def has_delete_permission(self, request, obj=None):
        """Mantém a trilha disponível para conferência posterior."""
        return False


@admin.register(Auditoria)
class Transformacoes(HistoricoProtegido):
    """Permite conferir as mudanças em ordem cronológica inversa."""

    list_display = ("data_registro", "id_cliente", "campo_alterado", "motivo_alteracao")
    ordering = ("-data_registro",)
    search_fields = ("id_cliente", "motivo_alteracao")


# Complementos do ETL de Neidiman, registrados em 1548efa.
# Registra os dados originais no painel administrativo
@admin.register(ClienteOriginal)
class ClienteOriginalAdmin(HistoricoProtegido):
    """Configura a consulta de registros de ClienteOriginal no painel administrativo."""
    list_display = ['id_cliente', 'data_importacao']
    search_fields = ['id_cliente']
    readonly_fields = ['id_cliente', 'dados_originais', 'data_importacao']

# Registra as inconsistências no painel administrativo
@admin.register(Inconsistencia)
class InconsistenciaAdmin(HistoricoProtegido):
    """Configura a consulta de registros de Inconsistencia no painel administrativo."""
    list_display = ['id_cliente', 'campo', 'tipo_inconsistencia', 'data_registro']
    search_fields = ['id_cliente', 'campo', 'tipo_inconsistencia']
    list_filter = ['campo']
