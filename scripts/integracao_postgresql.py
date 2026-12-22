import os
import sys
from pathlib import Path

import django
import pandas as pd

# Configuração independente do computador utilizado
BASE_DIR = Path(__file__).resolve().parent.parent
# A inicialização do Django ocorre apenas na chamada pela linha de comando.
DADOS = BASE_DIR / "dados"
TRATADOS = DADOS / "tratados"


def ler_csv(caminho):
    """Lê valores textuais preservando zeros iniciais e campos vazios."""
    return pd.read_csv(
        caminho,
        sep=";",
        dtype=str,
        encoding="utf-8-sig",
        keep_default_na=False,
    )


def importar_originais():
    """Preserva a primeira versão e devolve os códigos já conhecidos."""
    from carteira.models import ClienteOriginal

    dados = ler_csv(
        DADOS / "02-clientes_distribuidora_vetor.csv"
    )

    anteriores = set()
    for registro in dados.to_dict("records"):
        _, criado = ClienteOriginal.objects.get_or_create(
            id_cliente=registro["id_cliente"],
            defaults={"dados_originais": registro},
        )
        if not criado:
            anteriores.add(registro["id_cliente"])
    return anteriores


def importar_clientes(anteriores):
    """Insere novos clientes sem substituir edições ou restaurar exclusões."""
    from carteira.models import Cliente, Vendedor

    from datetime import date
    from scripts.tratamento_dados import (
        cep_para_banco, cnpj_para_banco, padronizar_bairro,
        padronizar_data, padronizar_telefone,
    )

    dados = ler_csv(TRATADOS / "clientes_tratados.csv")

    for registro in dados.to_dict("records"):
        # Uma edição pela API pode ter trocado até o vendedor. Não recriar
        # o vínculo antigo nem criar um vendedor órfão durante a reimportação.
        codigo = registro["id_cliente"]
        if Cliente.objects.filter(id_cliente=codigo).exists():
            print(f"{codigo} já cadastrado. Mantido o registro atual.")
            continue

        # Um histórico sem cadastro ativo pode ser exclusão ou troca de código.
        # A restauração depende de decisão humana, inclusive em banco legado.
        if codigo in anteriores:
            print(f"{codigo} tem histórico sem cadastro ativo. Revisar manualmente.")
            continue

        vendedor, _ = Vendedor.objects.get_or_create(
            nome_vendedor=registro["vendedor_responsavel"]
        )
        Cliente.objects.get_or_create(
            id_cliente=codigo,
            defaults={
                "razao_social": registro["razao_social"],
                "cnpj_normalizado": cnpj_para_banco(registro["cnpj"]),
                "telefone_normalizado": padronizar_telefone(registro["telefone"]) or None,
                "email": registro["email"] or None,
                "bairro_normalizado": padronizar_bairro(registro["bairro_informado"]) or None,
                "cep_normalizado": cep_para_banco(registro["cep"]),
                "data_cadastro_normalizado": date.fromisoformat(
                    padronizar_data(registro["data_cadastro"])
                ),
                "vendedor": vendedor,
            },
        )


def importar_auditoria():
    """Registra transformações distintas com o motivo da mudança."""
    from carteira.models import Auditoria

    dados = ler_csv(TRATADOS / "auditoria_tratamento.csv")

    for registro in dados.to_dict("records"):
        Auditoria.objects.get_or_create(
            id_cliente=registro["id_cliente"],
            campo_alterado=registro["campo_alterado"],
            valor_original=registro["valor_original"] or None,
            valor_tratado=registro["valor_tratado"] or None,
            motivo_alteracao=registro["motivo_alteracao"],
        )


def registrar_inconsistencia(
    id_cliente,
    campo,
    valor_original,
    valor_tratado,
    tipo,
):
    """Reutiliza a ocorrência quando cliente, campo, valores e motivo coincidem."""
    from carteira.models import Inconsistencia

    Inconsistencia.objects.get_or_create(
        id_cliente=id_cliente,
        campo=campo,
        valor_original=valor_original or None,
        valor_tratado=valor_tratado or None,
        tipo_inconsistencia=tipo,
    )


def importar_inconsistencias():
    """Consolida alertas cadastrais, fiscais e de e-mail."""
    dados = ler_csv(TRATADOS / "auditoria_inconsistencias.csv")

    for registro in dados.to_dict("records"):
        registrar_inconsistencia(
            registro["id_cliente"],
            registro["campo"],
            registro["valor_original"],
            registro["valor_tratado"],
            registro["tipo_inconsistencia"],
        )

    dados = ler_csv(TRATADOS / "auditoria_cnpjs.csv")

    for registro in dados.to_dict("records"):
        registrar_inconsistencia(
            registro["id_cliente"],
            "cnpj",
            registro["cnpj"],
            None,
            registro["tipo_inconsistencia"],
        )

    dados = ler_csv(TRATADOS / "auditoria_emails.csv")

    for registro in dados.to_dict("records"):
        registrar_inconsistencia(
            registro["id_cliente"],
            "email",
            registro["email"],
            None,
            registro["tipo_inconsistencia"]
            + " - "
            + registro["observacao"],
        )

def importar_auditoria_enderecos():
    """Registra pendências postais sem substituir o bairro."""
    dados = ler_csv(TRATADOS / "auditoria_enderecos.csv")

    for registro in dados.to_dict("records"):
        if registro["situacao_cep"] != "cep_encontrado":
            registrar_inconsistencia(
                registro["id_cliente"],
                "cep",
                registro["cep"],
                None,
                registro["situacao_cep"]
                + " - "
                + registro["motivo_analise"],
            )

        elif registro["analise_bairro"] in (
            # A referência postal do Areal não autoriza corrigir o cadastro.
            "verificar_regiao_areal",
            "possivel_conflito_localizacao",
            "verificar_nomenclatura_ou_detalhamento",
        ):
            registrar_inconsistencia(
                registro["id_cliente"],
                "bairro",
                registro["bairro_informado"],
                registro["bairro"],
                registro["analise_bairro"]
                + " - "
                + registro["motivo_analise"],
            )

def main():
    """Executa as cinco etapas em uma transação e informa os totais."""
    from django.db import connection, transaction
    from carteira.models import Auditoria, Cliente, ClienteOriginal, Inconsistencia, Vendedor

    with transaction.atomic():
        anteriores = importar_originais()
        importar_clientes(anteriores)
        importar_auditoria()
        importar_inconsistencias()
        importar_auditoria_enderecos()

        # Diferencia o ensaio em memória da carga no servidor definitivo.
        print(f"\n=== INTEGRAÇÃO {connection.vendor.upper()} ===")
        print(f"Vendedores: {Vendedor.objects.count()}")
        print(f"Clientes originais: {ClienteOriginal.objects.count()}")
        print(f"Clientes tratados: {Cliente.objects.count()}")
        print(f"Transformações: {Auditoria.objects.count()}")
        print(f"Inconsistências: {Inconsistencia.objects.count()}")
    print("\nIntegração concluída com sucesso!")


if __name__ == "__main__":
    sys.path.insert(0, str(BASE_DIR))
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "estagio.settings")
    django.setup()
    main()
