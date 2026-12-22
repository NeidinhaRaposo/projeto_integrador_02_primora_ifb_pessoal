# Importa a biblioteca Pandas para leitura e tratamento dos dados
import pandas as pd

# Importa Path para localizar arquivos independentemente da pasta de execução
from pathlib import Path

# Importa unicodedata para trabalhar com a normalização de acentos
import unicodedata
import re
from datetime import date

# Identifica a pasta principal do projeto a partir da localização deste script
pasta_projeto = Path(__file__).resolve().parent.parent

# Define o caminho do CSV original, que será preservado sem alterações
caminho_csv_original = pasta_projeto / "dados" / "02-clientes_distribuidora_vetor.csv"

# Define as grafias padronizadas dos bairros identificados no diagnóstico
padronizacao_bairros = {
    # Águas Claras
    "aguas claras": "Águas Claras",
    "águas claras": "Águas Claras",
    "aguas claras - df": "Águas Claras",
    "águas claras/df": "Águas Claras",

    # Águas Claras Norte
    "norte (aguas claras)": "Águas Claras Norte",
    "norte (águas claras)": "Águas Claras Norte",
    "águas claras norte": "Águas Claras Norte",

    # Águas Claras Sul
    "sul (aguas claras)": "Águas Claras Sul",
    "sul (águas claras)": "Águas Claras Sul",
    "águas claras sul": "Águas Claras Sul",

    # Taguatinga
    "taguatinga": "Taguatinga",
    "taguatinga - df": "Taguatinga",
    "taguatinga/df": "Taguatinga",
    "taguatinga sul": "Taguatinga Sul",

    # Vicente Pires
    "vicente pires": "Vicente Pires",
    "vicente pires - df": "Vicente Pires",
    "vte pires": "Vicente Pires",
    "v. pires": "Vicente Pires",

    # Guará
    "guara - df": "Guará",
    "guará": "Guará",
    "guará i": "Guará I",
    "guará ii": "Guará II"
}

# Padroniza a grafia dos bairros conforme as regras definidas
def padronizar_bairro(bairro):
    """Aplica grafias conhecidas e conserva a identidade dos demais bairros."""
    # Preserva valores ausentes
    if pd.isna(bairro):
        return bairro

    # Converte o valor para minúsculas apenas para consultar o dicionário
    bairro_limpo = " ".join(unicodedata.normalize("NFC", bairro).split())
    bairro_comparacao = bairro_limpo.lower()

    # Retorna a grafia padronizada ou preserva o valor original
    return padronizacao_bairros.get(bairro_comparacao, bairro_limpo)

DDDS_VALIDOS = set("11 12 13 14 15 16 17 18 19 21 22 24 27 28 31 32 33 34 35 37 38 41 42 43 44 45 46 47 48 49 51 53 54 55 61 62 63 64 65 66 67 68 69 71 73 74 75 77 79 81 82 83 84 85 86 87 88 89 91 92 93 94 95 96 97 98 99".split())

# Padroniza telefones brasileiros, preservando valores ausentes
def padronizar_telefone(telefone):
    """Formata números brasileiros com DDD reconhecido e preserva exceções."""
    # Preserva valores ausentes
    if pd.isna(telefone):
        return telefone

    # Remove espaços, parênteses, hífens e outros caracteres não numéricos
    if not re.fullmatch(r"[+0-9()\s-]+", telefone):
        return telefone
    numeros = re.sub(r"[^0-9]", "", telefone)

    # Remove o código do Brasil quando presente
    if len(numeros) in (12, 13) and numeros.startswith("55"):
        numeros = numeros[2:]

    # Preserva números que não correspondem ao formato esperado
    if len(numeros) not in (10, 11):
        return telefone

    # Separa o DDD do número
    ddd = numeros[:2]
    if ddd not in DDDS_VALIDOS:
        return telefone
    numero = numeros[2:]

    # Formata celulares e telefones fixos
    return f"({ddd}) {numero[:-4]}-{numero[-4:]}"

# Padroniza as datas de cadastro para o formato AAAA-MM-DD
def padronizar_data(data):
    """Converte datas reconhecidas em ISO e mantém entradas inválidas."""
    # Preserva valores ausentes
    if pd.isna(data) or not str(data).strip():
        return data

    data = str(data).strip()

    # Formatos encontrados no arquivo original
    formatos = [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%d-%m-%Y"
    ]

    # Converte meses ingleses sem depender do idioma do sistema
    meses = dict(zip("jan feb mar apr may jun jul aug sep oct nov dec".split(), range(1, 13)))
    texto = re.fullmatch(r"([A-Za-z]{3})\s+(\d{1,2}),\s*(\d{4})", data)
    if texto and texto[1].lower() in meses:
        try:
            return date(int(texto[3]), meses[texto[1].lower()], int(texto[2])).isoformat()
        except ValueError:
            return data

    # Tenta converter a data utilizando os formatos conhecidos
    for formato in formatos:
        try:
            return pd.to_datetime(data, format=formato).strftime("%Y-%m-%d")
        except (ValueError, TypeError):
            continue

    # Preserva valores que não puderam ser interpretados
    return data

# Padroniza a apresentação dos CNPJs, preservando valores ausentes
def padronizar_cnpj(cnpj):
    """Formata os 14 dígitos sem corrigir os verificadores."""
    # Preserva valores ausentes
    if pd.isna(cnpj) or not str(cnpj).strip():
        return cnpj

    # Mantém apenas os dígitos numéricos
    if not re.fullmatch(r"[0-9./\s-]+", str(cnpj)):
        return cnpj
    numeros = re.sub(r"[^0-9]", "", str(cnpj))

    # Preserva valores que não possuem exatamente 14 dígitos
    if len(numeros) != 14:
        return cnpj

    # Aplica a máscara padrão do CNPJ
    return f"{numeros[:2]}.{numeros[2:5]}.{numeros[5:8]}/{numeros[8:12]}-{numeros[12:]}"


def cnpj_para_banco(valor):
    """Retira a máscara de um CNPJ reconhecido sem inventar dígitos."""
    formatado = padronizar_cnpj(valor)
    if formatado and re.fullmatch(r"[0-9]{2}\.[0-9]{3}\.[0-9]{3}/[0-9]{4}-[0-9]{2}", formatado):
        return re.sub(r"[^0-9]", "", formatado)
    return valor


def cep_para_banco(valor):
    """Mantém zeros iniciais e preserva entradas desconhecidas para conferência."""
    if not valor:
        return None
    if re.fullmatch(r"[0-9]{5}-?[0-9]{3}", valor):
        return valor.replace("-", "")
    return valor


def main():
    """Trata cadastros e grava os arquivos de saída e auditoria."""
    (pasta_projeto / "dados" / "tratados").mkdir(parents=True, exist_ok=True)
    # Lê o CSV original, preservando todos os campos como texto
    dados_originais = pd.read_csv(
        caminho_csv_original,
        sep=";",
        dtype=str
    )

    # Cria uma cópia independente dos dados para realizar o tratamento
    dados_tratados = dados_originais.copy()

    # Aplica a padronização dos bairros somente na cópia dos dados
    dados_tratados["bairro_informado"] = dados_tratados["bairro_informado"].apply(
        padronizar_bairro
    )

    # Identifica os registros cujos bairros foram modificados
    bairros_alterados = (
        dados_originais["bairro_informado"].fillna("")
        != dados_tratados["bairro_informado"].fillna("")
    )

    # Exibe a quantidade de bairros que tiveram a grafia alterada
    print(f"Quantidade de bairros padronizados: {bairros_alterados.sum()}")

    # Exibe os valores originais e padronizados para conferência
    for indice in dados_originais.index[bairros_alterados]:
        print(
            f"{dados_originais.loc[indice, 'bairro_informado']}"
            f" -> {dados_tratados.loc[indice, 'bairro_informado']}"
        )

    # Aplica a padronização dos telefones somente na cópia dos dados
    dados_tratados["telefone"] = dados_tratados["telefone"].apply(
        padronizar_telefone
    )

    # Identifica os registros cujos telefones foram modificados
    telefones_alterados = (
        dados_originais["telefone"].fillna("")
        != dados_tratados["telefone"].fillna("")
    )

    # Exibe a quantidade de telefones padronizados
    print(f"\nQuantidade de telefones padronizados: {telefones_alterados.sum()}")


    # Aplica a padronização das datas na cópia dos dados
    dados_tratados["data_cadastro"] = dados_tratados["data_cadastro"].apply(
        padronizar_data
    )

    # Identifica as datas que foram modificadas
    datas_alteradas = (
        dados_originais["data_cadastro"].fillna("")
        != dados_tratados["data_cadastro"].fillna("")
    )

    # Exibe a quantidade de datas padronizadas
    print(f"\nQuantidade de datas padronizadas: {datas_alteradas.sum()}")


    # Aplica a padronização dos CNPJs na cópia dos dados
    dados_tratados["cnpj"] = dados_tratados["cnpj"].apply(
        padronizar_cnpj
    )

    # Identifica os CNPJs cuja apresentação foi modificada
    cnpjs_alterados = (
        dados_originais["cnpj"].fillna("")
        != dados_tratados["cnpj"].fillna("")
    )

    # Exibe a quantidade de CNPJs padronizados
    print(f"\nQuantidade de CNPJs padronizados: {cnpjs_alterados.sum()}")

    # Cria uma lista para armazenar os registros de auditoria
    registros_auditoria = []

    # Percorre os registros que tiveram o bairro modificado
    for indice in dados_originais.index[bairros_alterados]:

        # Obtém o identificador do cliente
        id_cliente = dados_originais.loc[indice, "id_cliente"]

        # Obtém o valor original do bairro
        valor_original = dados_originais.loc[indice, "bairro_informado"]

        # Obtém o valor padronizado do bairro
        valor_tratado = dados_tratados.loc[indice, "bairro_informado"]

        # Registra a alteração e sua justificativa
        registros_auditoria.append({
            "id_cliente": id_cliente,
            "campo_alterado": "bairro_informado",
            "valor_original": valor_original,
            "valor_tratado": valor_tratado,
            "motivo_alteracao": "Padronização de grafia e acentuação do bairro"
        })

    # Percorre os registros que tiveram o telefone modificado
    for indice in dados_originais.index[telefones_alterados]:

        # Obtém o identificador do cliente
        id_cliente = dados_originais.loc[indice, "id_cliente"]

        # Obtém o telefone original
        valor_original = dados_originais.loc[indice, "telefone"]

        # Obtém o telefone padronizado
        valor_tratado = dados_tratados.loc[indice, "telefone"]

        # Registra a alteração e sua justificativa
        registros_auditoria.append({
            "id_cliente": id_cliente,
            "campo_alterado": "telefone",
            "valor_original": valor_original,
            "valor_tratado": valor_tratado,
            "motivo_alteracao": "Padronização do formato do telefone"
        })

    # Registra na auditoria as datas de cadastro modificadas
    for indice in dados_originais.index[datas_alteradas]:
        registros_auditoria.append({
            "id_cliente": dados_originais.loc[indice, "id_cliente"],
            "campo_alterado": "data_cadastro",
            "valor_original": dados_originais.loc[indice, "data_cadastro"],
            "valor_tratado": dados_tratados.loc[indice, "data_cadastro"],
            "motivo_alteracao": "Padronização do formato da data de cadastro"
        })

    # Registra na auditoria os CNPJs padronizados
    for indice in dados_originais.index[cnpjs_alterados]:
        registros_auditoria.append({
            "id_cliente": dados_originais.loc[indice, "id_cliente"],
            "campo_alterado": "cnpj",
            "valor_original": dados_originais.loc[indice, "cnpj"],
            "valor_tratado": dados_tratados.loc[indice, "cnpj"],
            "motivo_alteracao": "Padronização do formato do CNPJ"
        })

    # Identifica e-mails compartilhados por mais de um cliente
    emails_comparacao = dados_tratados["email"].fillna("").str.strip()
    emails_duplicados = emails_comparacao.ne("") & emails_comparacao.duplicated(keep=False)

    # Identifica e-mails que contêm caracteres não ASCII
    emails_nao_ascii = dados_tratados["email"].fillna("").apply(
        lambda email: any(ord(caractere) > 127 for caractere in email)
    )

    # Cria uma lista independente para auditar inconsistências dos e-mails
    registros_auditoria_emails = []

    # Percorre os clientes que apresentam alguma das inconsistências
    for indice in dados_tratados.index[emails_duplicados | emails_nao_ascii]:

        id_cliente = dados_tratados.loc[indice, "id_cliente"]
        email = dados_tratados.loc[indice, "email"]

        if emails_duplicados.loc[indice]:
            registros_auditoria_emails.append({
                "id_cliente": id_cliente,
                "email": email,
                "tipo_inconsistencia": "E-mail compartilhado",
                "observacao": "Endereço utilizado por mais de um cliente"
            })

        if emails_nao_ascii.loc[indice]:
            registros_auditoria_emails.append({
                "id_cliente": id_cliente,
                "email": email,
                "tipo_inconsistencia": "Caracteres não ASCII",
                "observacao": "Verificar compatibilidade do endereço com os sistemas de destino"
            })

    # Converte os registros de auditoria em um DataFrame
    dados_auditoria = pd.DataFrame(registros_auditoria, columns=["id_cliente", "campo_alterado", "valor_original", "valor_tratado", "motivo_alteracao"])

    # Exibe a quantidade de alterações registradas na auditoria
    print(f"\nQuantidade de registros de auditoria: {len(dados_auditoria)}")

    # Exibe os registros de auditoria para conferência
    print(dados_auditoria.to_string(index=False))

    # Define o caminho do arquivo que receberá os dados tratados
    caminho_csv_tratado = pasta_projeto / "dados" / "tratados" / "clientes_tratados.csv"

    # Exporta os dados tratados para um novo CSV sem modificar o arquivo original
    dados_tratados.to_csv(
        caminho_csv_tratado,
        sep=";",
        index=False,
        encoding="utf-8-sig"
    )

    # Confirma a geração do arquivo de dados tratados
    print(f"\nArquivo de dados tratados gerado em: {caminho_csv_tratado}")

    # Define o caminho do arquivo que armazenará a auditoria
    caminho_csv_auditoria = pasta_projeto / "dados" / "tratados" / "auditoria_tratamento.csv"

    # Exporta os registros de auditoria para um arquivo CSV
    dados_auditoria.to_csv(
        caminho_csv_auditoria,
        sep=";",
        index=False,
        encoding="utf-8-sig"
    )

    # Confirma a geração do arquivo de auditoria
    print(f"\nArquivo de auditoria gerado em: {caminho_csv_auditoria}")

    # Converte as inconsistências dos e-mails em um DataFrame
    dados_auditoria_emails = pd.DataFrame(
        registros_auditoria_emails,
        columns=["id_cliente", "email", "tipo_inconsistencia", "observacao"]
    )

    # Define o caminho do arquivo de auditoria dos e-mails
    caminho_csv_auditoria_emails = (
        pasta_projeto / "dados" / "tratados" / "auditoria_emails.csv"
    )

    # Exporta as inconsistências sem modificar os dados originais
    dados_auditoria_emails.to_csv(
        caminho_csv_auditoria_emails,
        sep=";",
        index=False,
        encoding="utf-8-sig"
    )

    # Confirma a geração do arquivo
    print(f"\nArquivo de auditoria dos e-mails gerado em: {caminho_csv_auditoria_emails}")
    print(f"Quantidade de inconsistências de e-mail: {len(dados_auditoria_emails)}")







    # Audita inconsistências sem inventar valores substitutos
    registros_inconsistencias = []
    for indice, linha in dados_tratados.iterrows():
        def registrar(campo, motivo):
            """Associa o alerta aos valores antes e depois do tratamento da linha."""
            registros_inconsistencias.append({
                "id_cliente": linha["id_cliente"],
                "campo": campo,
                "valor_original": dados_originais.loc[indice, campo],
                "valor_tratado": linha[campo],
                "tipo_inconsistencia": motivo
            })

        telefone = linha["telefone"]
        if pd.isna(telefone) or not str(telefone).strip():
            registrar("telefone", "Telefone ausente")
        else:
            formato = re.fullmatch(r"\(([0-9]{2})\) [0-9]{4,5}-[0-9]{4}", telefone)
            if not formato:
                registrar("telefone", "Telefone fora do formato ou DDD inválido")
            elif formato[1] not in DDDS_VALIDOS:
                registrar("telefone", "DDD inexistente")

        cadastro = linha["data_cadastro"]
        if pd.isna(cadastro) or not str(cadastro).strip():
            registrar("data_cadastro", "Data ausente")
        else:
            try:
                data_convertida = date.fromisoformat(cadastro)
                if data_convertida > date.today():
                    registrar("data_cadastro", "Data de cadastro futura")
            except (ValueError, TypeError):
                registrar("data_cadastro", "Data inválida")

        email = linha["email"]
        if pd.isna(email) or not str(email).strip():
            registrar("email", "E-mail ausente")
        elif not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            registrar("email", "Estrutura de e-mail inconsistente")

        cnpj = linha["cnpj"]
        if pd.isna(cnpj) or not re.fullmatch(r"[0-9]{2}\.[0-9]{3}\.[0-9]{3}/[0-9]{4}-[0-9]{2}", str(cnpj)):
            registrar("cnpj", "CNPJ numérico ausente ou fora do formato")

        bairro = linha["bairro_informado"]
        if pd.isna(bairro) or not str(bairro).strip():
            registrar("bairro_informado", "Bairro ausente")
        elif bairro not in padronizacao_bairros.values():
            registrar("bairro_informado", "Bairro não contemplado no dicionário")

    auditoria_inconsistencias = pd.DataFrame(registros_inconsistencias, columns=[
        "id_cliente", "campo", "valor_original", "valor_tratado", "tipo_inconsistencia"
    ])
    auditoria_inconsistencias.to_csv(
        pasta_projeto / "dados" / "tratados" / "auditoria_inconsistencias.csv",
        sep=";", index=False, encoding="utf-8-sig"
    )
    print(f"Quantidade de inconsistências adicionais: {len(auditoria_inconsistencias)}")


if __name__ == "__main__":
    main()
