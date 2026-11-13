#Importa a biblioteca Pandas para leitura e tratamento dos dados
import pandas as pd

#Importa Path para localizar arquivos independentemente da pasta de execução
from pathlib import Path

#Importa unicodedata para trabalhar com a normalização de acentos
import unicodedata

#Identifica a pasta principal do projeto a partir da localização deste script
pasta_projeto = Path(__file__).resolve().parent.parent

#Define o caminho do CSV original, que será preservado sem alterações
caminho_csv_original = pasta_projeto / "dados" / "02-clientes_distribuidora_vetor.csv"

#Lê o CSV original, preservando todos os campos como texto
dados_originais = pd.read_csv(
    caminho_csv_original,
    sep=";",
    dtype=str
)

#Cria uma cópia independente dos dados para realizar o tratamento
dados_tratados = dados_originais.copy()

#Define as grafias padronizadas dos bairros identificados no diagnóstico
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

#Padroniza a grafia dos bairros conforme as regras definidas
def padronizar_bairro(bairro):
    #Preserva valores ausentes
    if pd.isna(bairro):
        return bairro

    #Converte o valor para minúsculas apenas para consultar o dicionário
    bairro_comparacao = bairro.lower()

    #Retorna a grafia padronizada ou preserva o valor original
    return padronizacao_bairros.get(bairro_comparacao, bairro)

#Aplica a padronização dos bairros somente na cópia dos dados
dados_tratados["bairro_informado"] = dados_tratados["bairro_informado"].apply(
    padronizar_bairro
)

#Identifica os registros cujos bairros foram modificados
bairros_alterados = (
    dados_originais["bairro_informado"].fillna("")
    != dados_tratados["bairro_informado"].fillna("")
)

#Exibe a quantidade de bairros que tiveram a grafia alterada
print(f"Quantidade de bairros padronizados: {bairros_alterados.sum()}")

#Exibe os valores originais e padronizados para conferência
for indice in dados_originais.index[bairros_alterados]:
    print(
        f"{dados_originais.loc[indice, 'bairro_informado']}"
        f" -> {dados_tratados.loc[indice, 'bairro_informado']}"
    )

#Padroniza telefones brasileiros, preservando valores ausentes
def padronizar_telefone(telefone):
    #Preserva valores ausentes
    if pd.isna(telefone):
        return telefone

    #Remove espaços, parênteses, hífens e outros caracteres não numéricos
    numeros = "".join(caractere for caractere in telefone if caractere.isdigit())

    #Remove o código do Brasil quando presente
    if len(numeros) in (12, 13) and numeros.startswith("55"):
        numeros = numeros[2:]

    #Preserva números que não correspondem ao formato esperado
    if len(numeros) not in (10, 11):
        return telefone

    #Separa o DDD do número
    ddd = numeros[:2]
    numero = numeros[2:]

    #Formata celulares e telefones fixos
    return f"({ddd}) {numero[:-4]}-{numero[-4:]}"

#Aplica a padronização dos telefones somente na cópia dos dados
dados_tratados["telefone"] = dados_tratados["telefone"].apply(
    padronizar_telefone
)

#Identifica os registros cujos telefones foram modificados
telefones_alterados = (
    dados_originais["telefone"].fillna("")
    != dados_tratados["telefone"].fillna("")
)

#Exibe a quantidade de telefones padronizados
print(f"\nQuantidade de telefones padronizados: {telefones_alterados.sum()}")

#Padroniza as datas de cadastro para o formato AAAA-MM-DD
def padronizar_data(data):
    #Preserva valores ausentes
    if pd.isna(data) or not str(data).strip():
        return data

    data = str(data).strip()

    #Formatos encontrados no arquivo original
    formatos = [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%d-%m-%Y",
        "%b %d, %Y"
    ]

    #Tenta converter a data utilizando os formatos conhecidos
    for formato in formatos:
        try:
            return pd.to_datetime(data, format=formato).strftime("%Y-%m-%d")
        except (ValueError, TypeError):
            continue

    #Preserva valores que não puderam ser interpretados
    return data


#Aplica a padronização das datas na cópia dos dados
dados_tratados["data_cadastro"] = dados_tratados["data_cadastro"].apply(
    padronizar_data
)

#Identifica as datas que foram modificadas
datas_alteradas = (
    dados_originais["data_cadastro"].fillna("")
    != dados_tratados["data_cadastro"].fillna("")
)

#Exibe a quantidade de datas padronizadas
print(f"\nQuantidade de datas padronizadas: {datas_alteradas.sum()}")

#Padroniza a apresentação dos CNPJs, preservando valores ausentes
def padronizar_cnpj(cnpj):
    #Preserva valores ausentes
    if pd.isna(cnpj) or not str(cnpj).strip():
        return cnpj

    #Mantém apenas os dígitos numéricos
    numeros = "".join(caractere for caractere in str(cnpj) if caractere.isdigit())

    #Preserva valores que não possuem exatamente 14 dígitos
    if len(numeros) != 14:
        return cnpj

    #Aplica a máscara padrão do CNPJ
    return f"{numeros[:2]}.{numeros[2:5]}.{numeros[5:8]}/{numeros[8:12]}-{numeros[12:]}"


#Aplica a padronização dos CNPJs na cópia dos dados
dados_tratados["cnpj"] = dados_tratados["cnpj"].apply(
    padronizar_cnpj
)

#Identifica os CNPJs cuja apresentação foi modificada
cnpjs_alterados = (
    dados_originais["cnpj"].fillna("")
    != dados_tratados["cnpj"].fillna("")
)

#Exibe a quantidade de CNPJs padronizados
print(f"\nQuantidade de CNPJs padronizados: {cnpjs_alterados.sum()}")

#Cria uma lista para armazenar os registros de auditoria
registros_auditoria = []

#Percorre os registros que tiveram o bairro modificado
for indice in dados_originais.index[bairros_alterados]:

    #Obtém o identificador do cliente
    id_cliente = dados_originais.loc[indice, "id_cliente"]

    #Obtém o valor original do bairro
    valor_original = dados_originais.loc[indice, "bairro_informado"]

    #Obtém o valor padronizado do bairro
    valor_tratado = dados_tratados.loc[indice, "bairro_informado"]

    #Registra a alteração e sua justificativa
    registros_auditoria.append({
        "id_cliente": id_cliente,
        "campo_alterado": "bairro_informado",
        "valor_original": valor_original,
        "valor_tratado": valor_tratado,
        "motivo_alteracao": "Padronização de grafia e acentuação do bairro"
    })

#Percorre os registros que tiveram o telefone modificado
for indice in dados_originais.index[telefones_alterados]:

    #Obtém o identificador do cliente
    id_cliente = dados_originais.loc[indice, "id_cliente"]

    #Obtém o telefone original
    valor_original = dados_originais.loc[indice, "telefone"]

    #Obtém o telefone padronizado
    valor_tratado = dados_tratados.loc[indice, "telefone"]

    #Registra a alteração e sua justificativa
    registros_auditoria.append({
        "id_cliente": id_cliente,
        "campo_alterado": "telefone",
        "valor_original": valor_original,
        "valor_tratado": valor_tratado,
        "motivo_alteracao": "Padronização do formato do telefone"
    })

#Registra na auditoria as datas de cadastro modificadas
for indice in dados_originais.index[datas_alteradas]:
    registros_auditoria.append({
        "id_cliente": dados_originais.loc[indice, "id_cliente"],
        "campo_alterado": "data_cadastro",
        "valor_original": dados_originais.loc[indice, "data_cadastro"],
        "valor_tratado": dados_tratados.loc[indice, "data_cadastro"],
        "motivo_alteracao": "Padronização do formato da data de cadastro"
    })

#Registra na auditoria os CNPJs padronizados
for indice in dados_originais.index[cnpjs_alterados]:
    registros_auditoria.append({
        "id_cliente": dados_originais.loc[indice, "id_cliente"],
        "campo_alterado": "cnpj",
        "valor_original": dados_originais.loc[indice, "cnpj"],
        "valor_tratado": dados_tratados.loc[indice, "cnpj"],
        "motivo_alteracao": "Padronização do formato do CNPJ"
    })

#Identifica e-mails compartilhados por mais de um cliente
emails_duplicados = dados_tratados["email"].duplicated(keep=False)

#Identifica e-mails que contêm caracteres não ASCII
emails_nao_ascii = dados_tratados["email"].fillna("").apply(
    lambda email: any(ord(caractere) > 127 for caractere in email)
)

#Cria uma lista independente para auditar inconsistências dos e-mails
registros_auditoria_emails = []

#Percorre os clientes que apresentam alguma das inconsistências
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

#Converte os registros de auditoria em um DataFrame
dados_auditoria = pd.DataFrame(registros_auditoria)

#Exibe a quantidade de alterações registradas na auditoria
print(f"\nQuantidade de registros de auditoria: {len(dados_auditoria)}")

#Exibe os registros de auditoria para conferência
print(dados_auditoria.to_string(index=False))

#Define o caminho do arquivo que receberá os dados tratados
caminho_csv_tratado = pasta_projeto / "dados" / "tratados" / "clientes_tratados.csv"

#Exporta os dados tratados para um novo CSV sem modificar o arquivo original
dados_tratados.to_csv(
    caminho_csv_tratado,
    sep=";",
    index=False,
    encoding="utf-8-sig"
)

#Confirma a geração do arquivo de dados tratados
print(f"\nArquivo de dados tratados gerado em: {caminho_csv_tratado}")

#Define o caminho do arquivo que armazenará a auditoria
caminho_csv_auditoria = pasta_projeto / "dados" / "tratados" / "auditoria_tratamento.csv"

#Exporta os registros de auditoria para um arquivo CSV
dados_auditoria.to_csv(
    caminho_csv_auditoria,
    sep=";",
    index=False,
    encoding="utf-8-sig"
)

#Confirma a geração do arquivo de auditoria
print(f"\nArquivo de auditoria gerado em: {caminho_csv_auditoria}")

#Converte as inconsistências dos e-mails em um DataFrame
dados_auditoria_emails = pd.DataFrame(
    registros_auditoria_emails,
    columns=["id_cliente", "email", "tipo_inconsistencia", "observacao"]
)

#Define o caminho do arquivo de auditoria dos e-mails
caminho_csv_auditoria_emails = (
    pasta_projeto / "dados" / "tratados" / "auditoria_emails.csv"
)

#Exporta as inconsistências sem modificar os dados originais
dados_auditoria_emails.to_csv(
    caminho_csv_auditoria_emails,
    sep=";",
    index=False,
    encoding="utf-8-sig"
)

#Confirma a geração do arquivo
print(f"\nArquivo de auditoria dos e-mails gerado em: {caminho_csv_auditoria_emails}")
print(f"Quantidade de inconsistências de e-mail: {len(dados_auditoria_emails)}")






