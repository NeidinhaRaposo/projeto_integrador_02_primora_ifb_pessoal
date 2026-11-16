import os
import pandas as pd
import psycopg

# Configurações de conexão com o PostgreSQL
DB_CONFIG = {
    "dbname": os.getenv("PRIMORA_DB_NAME", "primora_db"),
    "user": os.getenv("PRIMORA_DB_USER", "primora_user"),
    "password": os.getenv("PRIMORA_DB_PASSWORD"),
    "host": os.getenv("PRIMORA_DB_HOST", "localhost"),
    "port": os.getenv("PRIMORA_DB_PORT", "5432"),
}

# Caminho do arquivo CSV tratado
CAMINHO_CSV = "dados/tratados/clientes_tratados.csv"


def carregar_clientes():
    """Carrega os dados tratados dos clientes."""

    df = pd.read_csv(
        CAMINHO_CSV,
        sep=";",
        dtype=str
    )

    print(f"Clientes carregados: {len(df)}")

    return df

def conectar_postgresql():
    """Estabelece conexão com o banco de dados PostgreSQL."""

    conexao = psycopg.connect(**DB_CONFIG)

    print("Conexão com PostgreSQL estabelecida com sucesso.")

    return conexao

def consultar_vendedores(conexao):
    """Consulta os vendedores cadastrados no PostgreSQL."""

    with conexao.cursor() as cursor:
        cursor.execute(
            "SELECT id_vendedor, nome_vendedor FROM vendas_vendedor"
        )
        vendedores = cursor.fetchall()

    # Relaciona cada nome de vendedor ao seu identificador no banco.
    return {
        nome: identificador
        for identificador, nome in vendedores
    }

def cadastrar_vendedores(conexao, df):
    """Cadastra os vendedores ausentes e retorna seus identificadores."""

    # Consulta os vendedores já existentes no banco.
    vendedores = consultar_vendedores(conexao)

    # Identifica os nomes únicos presentes no CSV tratado.
    nomes = df["vendedor_responsavel"].dropna().unique()

    with conexao.cursor() as cursor:
        for nome in nomes:
            if nome not in vendedores:
                cursor.execute(
                    """
                    INSERT INTO vendas_vendedor (nome_vendedor)
                    VALUES (%s)
                    RETURNING id_vendedor
                    """,
                    (nome,)
                )

                vendedores[nome] = cursor.fetchone()[0]

    return vendedores

def preparar_clientes(df, vendedores):
    """Prepara os campos dos clientes conforme a estrutura do PostgreSQL."""

    clientes = df.copy()

    # Remove a pontuação dos CNPJs, preservando os 14 dígitos.
    clientes["cnpj_normalizado"] = clientes["cnpj"].str.replace(
        r"\D", "", regex=True
    )

    # Associa cada cliente ao identificador do vendedor responsável.
    clientes["vendedor_id"] = clientes["vendedor_responsavel"].map(
        vendedores
    )

    # Organiza os campos normalizados utilizados pela API.
    clientes = clientes.rename(columns={
        "telefone": "telefone_normalizado",
        "bairro_informado": "bairro_normalizado",
        "cep": "cep_normalizado",
        "data_cadastro": "data_cadastro_normalizado"
    })
        # Remove a pontuação dos CEPs, mantendo somente os dígitos.
    # Valores ausentes permanecem ausentes.
    clientes["cep_normalizado"] = clientes["cep_normalizado"].str.replace(
        r"\D", "", regex=True
    )

    # CEPs incompletos ou inválidos não são corrigidos automaticamente.
    # A identificação dessas inconsistências permanece nas auditorias.

        # Converte valores ausentes do Pandas para NULL no PostgreSQL.
    clientes = clientes.astype(object).where(
        pd.notna(clientes), None
    )

    return clientes

def inserir_clientes(conexao, clientes):
    """Insere os clientes tratados no PostgreSQL sem duplicar registros."""

    inseridos = 0

    with conexao.cursor() as cursor:
        for _, cliente in clientes.iterrows():

            # Insere os dados normalizados e preserva registros existentes.
            cursor.execute(
                """
                INSERT INTO vendas_cliente (
                    id_cliente,
                    razao_social,
                    cnpj_normalizado,
                    telefone_normalizado,
                    email,
                    bairro_normalizado,
                    cep_normalizado,
                    data_cadastro_normalizado,
                    vendedor_id
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (id_cliente) DO NOTHING
                RETURNING id
                """,
                (
                    cliente["id_cliente"],
                    cliente["razao_social"],
                    cliente["cnpj_normalizado"],
                    cliente["telefone_normalizado"],
                    cliente["email"],
                    cliente["bairro_normalizado"],
                    cliente["cep_normalizado"],
                    cliente["data_cadastro_normalizado"],
                    int(cliente["vendedor_id"])
                )
            )

            if cursor.fetchone() is not None:
                inseridos += 1

    return inseridos

def main():
    """Executa a integração dos clientes tratados com o PostgreSQL."""
    clientes_csv = carregar_clientes()

    with conectar_postgresql() as conexao:
        vendedores = cadastrar_vendedores(conexao, clientes_csv)
        clientes = preparar_clientes(clientes_csv, vendedores)
        inseridos = inserir_clientes(conexao, clientes)

        print(f"Clientes inseridos no PostgreSQL: {inseridos}")
        print("Integração concluída com sucesso.")


if __name__ == "__main__":
    main()