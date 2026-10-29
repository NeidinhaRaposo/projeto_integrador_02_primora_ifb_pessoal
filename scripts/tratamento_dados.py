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
    "aguas claras": "Águas Claras",
    "águas claras": "Águas Claras",
    "norte (aguas claras)": "Norte (Águas Claras)",
    "norte (águas claras)": "Norte (Águas Claras)",
    "sul (aguas claras)": "Sul (Águas Claras)",
    "sul (águas claras)": "Sul (Águas Claras)",
    "taguatinga": "Taguatinga",
    "vicente pires": "Vicente Pires"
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






