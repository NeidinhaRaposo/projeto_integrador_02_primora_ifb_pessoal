import pandas as pd
from pathlib import Path

# Define a pasta principal do projeto
pasta_projeto = Path(__file__).resolve().parent.parent

# Define os caminhos dos arquivos utilizados na comparação
arquivo_clientes = pasta_projeto / "dados" / "tratados" / "clientes_tratados.csv"
arquivo_ceps = pasta_projeto / "dados" / "tratados" / "validacao_ceps.csv"

# Classifica a situação do CEP de cada cliente
def classificar_cep(linha):
    """Distingue ausência, formato inválido e resultado da consulta postal."""
    cep = linha["cep_limpo"]
    status = linha["status"]

    if not cep:
        return "cep_ausente"

    if len(cep) != 8 or cep == "00000000":
        return "cep_invalido"

    if status == "nao_encontrado":
        return "cep_nao_encontrado"

    if status == "encontrado":
        return "cep_encontrado"

    return "consulta_pendente"


def main():
    """Relaciona clientes e consultas por CEP e grava a auditoria de endereços."""
    # Carrega os dados dos clientes e os resultados das consultas
    clientes = pd.read_csv(arquivo_clientes, sep=";", dtype=str)
    validacao_ceps = pd.read_csv(arquivo_ceps, sep=";", dtype=str)

    # Exibe a quantidade de registros carregados
    print(f"Clientes carregados: {len(clientes)}")
    print(f"CEPs consultados: {len(validacao_ceps)}")

    # Cria uma coluna auxiliar com os CEPs dos clientes contendo apenas números
    clientes["cep_limpo"] = clientes["cep"].fillna("").str.replace(r"\D", "", regex=True)

    # Exibe a quantidade de clientes com CEP válido para o cruzamento
    ceps_validos = clientes["cep_limpo"].str.fullmatch(r"\d{8}") & clientes["cep_limpo"].ne("00000000")

    print(f"Clientes com CEP para comparação: {ceps_validos.sum()}")

    # Relaciona cada cliente ao resultado da consulta do seu CEP
    comparacao = clientes.merge(
        validacao_ceps,
        left_on="cep_limpo",
        right_on="cep_consultado",
        how="left",
        suffixes=("_cliente", "_viacep")
    )

    # Confere se todos os clientes foram preservados
    print(f"Clientes após o cruzamento: {len(comparacao)}")

    # Aplica a classificação a todos os clientes
    comparacao["situacao_cep"] = comparacao.apply(classificar_cep, axis=1)

    # Apresenta o resumo das classificações
    print(comparacao["situacao_cep"].value_counts().to_string())

    # Identifica diferenças entre o bairro informado e o bairro consultado
    comparacao["bairro_divergente"] = (
        comparacao["situacao_cep"].eq("cep_encontrado")
        & comparacao["bairro_informado"].fillna("").str.strip().str.casefold().ne(
            comparacao["bairro"].fillna("").str.strip().str.casefold()
        )
    )

    # Exibe a quantidade de bairros com escrita diferente
    print(f"Bairros com diferenças de escrita: {comparacao['bairro_divergente'].sum()}")

    # Seleciona os clientes com diferenças entre os bairros
    bairros_para_analise = comparacao.loc[
        comparacao["bairro_divergente"],
        ["id_cliente", "cep", "bairro_informado", "bairro"]
    ]

    # Exibe os bairros para análise
    print("\nBairros que precisam de análise:")
    print(bairros_para_analise.to_string(index=False))

    # Identifica divergências entre Taguatinga Sul e Taguatinga Norte
    conflito_taguatinga = (
        comparacao["bairro_informado"].fillna("").str.casefold().str.contains("taguatinga sul")
        & comparacao["bairro"].fillna("").str.casefold().str.contains("taguatinga norte")
    )

    # Identifica divergências entre Águas Claras e Taguatinga Norte
    conflito_aguas_claras = (
        comparacao["bairro_informado"].fillna("").str.casefold().str.contains("águas claras")
        & comparacao["bairro"].fillna("").str.casefold().str.contains("taguatinga norte")
    )

    # Reúne os possíveis conflitos de localização
    conflitos_localizacao = conflito_taguatinga | conflito_aguas_claras

    # Identifica registros de Águas Claras associados ao Areal
    diferenca_areal = (
        comparacao["bairro_informado"].fillna("").str.casefold().str.contains("aguas claras|águas claras")
        & comparacao["bairro"].fillna("").str.casefold().eq("areal")
    )

    # Cria uma classificação inicial para as diferenças encontradas
    comparacao["analise_bairro"] = "sem_divergencia_textual"

    # Separa os clientes cujo CEP não teve endereço confirmado
    comparacao.loc[
        comparacao["situacao_cep"].ne("cep_encontrado"),
        "analise_bairro"
    ] = "endereco_nao_verificado"

    # Marca diferenças que precisam de avaliação
    comparacao.loc[
        comparacao["bairro_divergente"],
        "analise_bairro"
    ] = "verificar_nomenclatura_ou_detalhamento"

    # Destaca os possíveis conflitos de localização
    comparacao.loc[
        conflitos_localizacao,
        "analise_bairro"
    ] = "possivel_conflito_localizacao"

    # Classifica separadamente os registros associados ao Areal
    comparacao.loc[
        diferenca_areal,
        "analise_bairro"
    ] = "verificar_regiao_areal"

    # Apresenta o resumo da classificação inicial
    print("\nClassificação inicial dos bairros:")
    print(comparacao["analise_bairro"].value_counts().to_string())

    # Seleciona os clientes com possível conflito de localização
    conflitos = comparacao.loc[
        comparacao["analise_bairro"].eq("possivel_conflito_localizacao"),
        ["id_cliente", "cep", "bairro_informado", "bairro"]
    ]

    # Exibe os possíveis conflitos para conferência
    print("\nPossíveis conflitos de localização:")
    print(conflitos.to_string(index=False))

    # Define os motivos das classificações dos endereços
    motivos_analise = {
        "endereco_nao_verificado": "CEP ausente, inválido ou não encontrado na consulta",
        "sem_divergencia_textual": "Bairro informado igual ao bairro retornado pelo ViaCEP",
        "verificar_nomenclatura_ou_detalhamento": "Diferença de escrita ou detalhamento entre os bairros",
        "possivel_conflito_localizacao": "Bairro informado aponta para região diferente da consulta",
        "verificar_regiao_areal": "Bairro informado como Águas Claras e retornado como Areal"
    }

    # Registra o motivo correspondente à classificação
    comparacao["motivo_analise"] = comparacao["analise_bairro"].map(motivos_analise)

    # Detalha o motivo dos endereços que não puderam ser verificados
    motivos_cep = {
        "cep_ausente": "Cliente não informou o CEP",
        "cep_invalido": "CEP inválido ou composto apenas por zeros",
        "cep_nao_encontrado": "CEP não encontrado na base consultada"
    }

    # Registra a justificativa específica para cada CEP não verificado
    comparacao.loc[
        comparacao["analise_bairro"].eq("endereco_nao_verificado"),
        "motivo_analise"
    ] = comparacao["situacao_cep"].map(motivos_cep)

    # Seleciona os campos necessários para a auditoria dos endereços
    auditoria_enderecos = comparacao[[
        "id_cliente",
        "cep",
        "bairro_informado",
        "cep_consultado",
        "bairro",
        "situacao_cep",
        "analise_bairro",
        "motivo_analise"
    ]].copy()

    # Define o caminho do arquivo de auditoria
    arquivo_auditoria = pasta_projeto / "dados" / "tratados" / "auditoria_enderecos.csv"

    # Grava a auditoria sem modificar os arquivos utilizados na comparação
    auditoria_enderecos.to_csv(
        arquivo_auditoria,
        index=False,
        encoding="utf-8-sig",
        sep=";"
    )

    # Confirma a criação do arquivo
    print(f"\nArquivo de auditoria criado: {arquivo_auditoria}")
    print(f"Clientes registrados na auditoria: {len(auditoria_enderecos)}")


if __name__ == "__main__":
    main()
