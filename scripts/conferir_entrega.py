"""Confere a carga individual sem gravar dados, via manage.py shell."""

from django.db import connection
from django.test import Client

from carteira.models import Auditoria, Cliente, ClienteOriginal, Inconsistencia, Vendedor


def conferir(condicao, mensagem):
    """Interrompe a conferência também quando Python usa otimizações."""
    if not condicao:
        raise ValueError(mensagem)


def consultar(rota):
    """Lê uma rota pública usando o mesmo host permitido no servidor local."""
    resposta = Client(HTTP_HOST="127.0.0.1").get("/api/" + rota)
    conferir(resposta.status_code == 200, rota)
    return resposta.json()


def main():
    """Compara o catálogo, as cinco contagens e as consultas da entrega."""
    nome = "vetor_estagio_individual"
    modelos = (Vendedor, ClienteOriginal, Cliente, Auditoria, Inconsistencia)
    conferir(connection.vendor == "postgresql", "Use o perfil PostgreSQL.")
    with connection.cursor() as cursor:
        cursor.execute("SELECT current_database(), current_user, inet_server_port()")
        destino = cursor.fetchone()
        print("Destino", destino)
        conferir(destino[:2] == (nome, nome), "Banco ou papel inesperado.")
        # Compara as colunas físicas de cada tabela com o modelo individual.
        for modelo in modelos:
            tabela = modelo._meta.db_table
            campos = connection.introspection.get_table_description(cursor, tabela)
            conferir({c.name for c in campos} == {f.column for f in modelo._meta.fields}, tabela)
            print(tabela, len(campos))
        chaves = connection.introspection.get_constraints(cursor, Cliente._meta.db_table)
        conferir(any(c["foreign_key"] == (Vendedor._meta.db_table, Vendedor._meta.pk.column)
                     and c["columns"] == [Cliente._meta.get_field("vendedor").column]
                     for c in chaves.values()), "Vínculo físico do vendedor ausente.")

    totais = [modelo.objects.count() for modelo in modelos]
    print("Totais", totais)
    conferir(totais == [5, 47, 47, 91, 109], "Totais divergentes.")
    alertas = Inconsistencia.objects.filter(tipo_inconsistencia__startswith="verificar_regiao_areal")
    areal = set(alertas.values_list("id_cliente", flat=True))
    conferir(areal == {"CLI0010", "CLI0012", "CLI0032"}, "Revisar alertas do Areal.")
    print("Areal", sorted(areal))

    # O relatório inclui o cadastro sem bairro e a busca aceita grafia sem acentos.
    grupos = consultar("relatorios/bairros/")
    soma = sum(g["quantidade"] for g in grupos)
    ausentes = sum(g["quantidade"] for g in grupos if g["bairro"] is None)
    trecho = consultar("clientes/bairro/Aguas%20Claras/")
    print("Grupos, soma, sem bairro, Águas Claras", len(grupos), soma, ausentes, len(trecho))
    conferir((len(grupos), soma, ausentes, len(trecho)) == (10, 47, 1, 22), "Revisar bairros.")

    # Cada cliente deve aparecer uma única vez no conjunto das cinco carteiras.
    codigos = []
    for vendedor in Vendedor.objects.all():
        fichas = consultar(f"vendedores/{vendedor.pk}/clientes/")
        conferir(fichas == consultar(f"clientes/vendedor/{vendedor.pk}/"), "Rotas divergentes.")
        codigos.extend(f["id_cliente"] for f in fichas)
    conferir(sorted(codigos) == sorted(Cliente.objects.values_list("pk", flat=True)), "Vínculos inválidos.")
    print("Vínculos conferidos", len(codigos))


if __name__ == "__main__":
    main()
