import requests

import pandas as pd
from pathlib import Path

# ViaCEP é a referência de consulta. Os testes simulam o serviço.

def consultar_cep(cep):
    """Valida o formato local antes de encaminhar o CEP ao ViaCEP."""
    # Prepara o CEP para consulta, mantendo apenas os números
    cep_limpo = "".join(caractere for caractere in str(cep) if caractere.isdigit())

    # Verifica se o CEP possui oito dígitos e não está zerado
    if len(cep_limpo) != 8 or cep_limpo == "00000000":
        return {
            "cep": cep_limpo,
            "status": "invalido",
            "motivo": "CEP com formato inválido ou composto apenas por zeros"
        }

    # Consulta o CEP válido na API pública ViaCEP
    return consultar_viacep(cep_limpo)

# Consulta um CEP na API pública ViaCEP
def consultar_viacep(cep):
    """Consulta o ViaCEP e distingue falhas de comunicação de CEP inexistente."""
    # Define o endereço da API para o CEP informado
    url = f"https://viacep.com.br/ws/{cep}/json/"

    try:
        # Realiza a consulta com limite de dez segundos
        resposta = requests.get(url, timeout=10)

        # Verifica se a resposta HTTP indica sucesso
        resposta.raise_for_status()

        # Converte a resposta da API para um dicionário Python
        dados = resposta.json()

        # Verifica se o CEP não foi encontrado na base consultada
        if dados.get("erro") in (True, "true"):
            return {
                "cep": cep,
                "status": "nao_encontrado",
                "servico": "ViaCEP",
                "motivo": "CEP não encontrado na base consultada"
            }

        # Retorna os dados do endereço quando o CEP é encontrado
        return dados

    except (requests.exceptions.RequestException, ValueError) as erro:
        # Retorna uma mensagem caso a consulta apresente problemas
        return {
            "status": "erro_consulta",
            "servico": "ViaCEP",
            "motivo": str(erro)
        }

# Executa testes somente quando este arquivo é iniciado diretamente
if __name__ == "__main__":
    # Testa um CEP preenchido
    print(consultar_cep("71900-100"))

    # Testa um CEP composto apenas por zeros
    print(consultar_cep("00000-000"))

    # Testa um CEP incompleto
    print(consultar_cep("71900"))

    # Define o caminho do CSV original dos clientes
    caminho_clientes = Path(__file__).resolve().parent.parent / "dados" / "02-clientes_distribuidora_vetor.csv"

    # Lê os CEPs do CSV original, preservando os valores como texto
    clientes = pd.read_csv(caminho_clientes, sep=";", dtype=str)

    # Obtém os CEPs distintos, removendo pontuação e valores ausentes
    ceps_identificados = sorted({
        "".join(caractere for caractere in cep if caractere.isdigit())
        for cep in clientes["cep"].dropna()
        if str(cep).strip()
    })

    # Consulta cada CEP distinto uma única vez e guarda os resultados
    consultas_realizadas = {}

    for cep in ceps_identificados:
        consultas_realizadas[cep] = consultar_cep(cep)

    # Apresenta um resumo dos resultados já consultados
    for cep in ceps_identificados:
        resultado = consultas_realizadas[cep]

        if resultado.get("status") in ("invalido", "nao_encontrado", "erro_consulta"):
            print(f"CEP {cep}: {resultado['status']}")
        else:
            print(
                f"CEP {cep}: "
                f"{resultado.get('logradouro', '')} | "
                f"{resultado.get('bairro', '')} | "
                f"{resultado.get('localidade', '')}/{resultado.get('uf', '')}"
            )
    # Armazena os resultados das consultas para auditoria
    resultados_ceps = []

    # Consulta os CEPs distintos e registra os resultados
    for cep in ceps_identificados:
        # Reutiliza o resultado da consulta já realizada
        resultado = consultas_realizadas[cep]

        resultados_ceps.append({
            "cep_consultado": cep,
            "servico": "ViaCEP",
            "status": resultado.get("status", "encontrado"),
            "logradouro": resultado.get("logradouro", ""),
            "bairro": resultado.get("bairro", ""),
            "cidade": resultado.get("localidade", ""),
            "uf": resultado.get("uf", "")
        })

    # Exibe a quantidade de resultados registrados
    print(f"Total de resultados registrados: {len(resultados_ceps)}")

        # Define a pasta de destino dos resultados das consultas
    pasta_destino = Path(__file__).resolve().parent.parent / "dados" / "tratados"
    pasta_destino.mkdir(parents=True, exist_ok=True)

    # Transforma os resultados das consultas em uma tabela
    tabela_ceps = pd.DataFrame(resultados_ceps)

    # Define o caminho do arquivo de validação
    arquivo_destino = pasta_destino / "validacao_ceps.csv"

    # Grava os resultados sem incluir o índice do Pandas
    tabela_ceps.to_csv(arquivo_destino, sep=";", index=False, encoding="utf-8-sig")

    # Confirma a criação do arquivo
    print(f"Arquivo de validação criado: {arquivo_destino}")
    print(f"Total de CEPs registrados no CSV: {len(tabela_ceps)}")




