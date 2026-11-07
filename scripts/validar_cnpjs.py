#Importa Pandas para leitura dos dados
import pandas as pd

#Importa Path para localizar os arquivos do projeto
from pathlib import Path

#Identifica a pasta principal do projeto
pasta_projeto = Path(__file__).resolve().parent.parent

#Define o caminho dos dados tratados
caminho_csv = pasta_projeto / "dados" / "tratados" / "clientes_tratados.csv"

#Lê os dados preservando os campos como texto
dados = pd.read_csv(caminho_csv, sep=";", dtype=str)

#Verifica os dígitos verificadores de um CNPJ
def validar_cnpj(cnpj):
    if pd.isna(cnpj):
        return False

    numeros = "".join(caractere for caractere in str(cnpj) if caractere.isdigit())

    #Rejeita valores com tamanho incorreto ou dígitos repetidos
    if len(numeros) != 14 or len(set(numeros)) == 1:
        return False

    #Calcula um dígito verificador pelo módulo 11
    def calcular_digito(base, pesos):
        soma = sum(int(numero) * peso for numero, peso in zip(base, pesos))
        resto = soma % 11
        return "0" if resto < 2 else str(11 - resto)

    #Calcula o primeiro dígito verificador
    primeiro = calcular_digito(
        numeros[:12],
        [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    )

    #Calcula o segundo dígito verificador
    segundo = calcular_digito(
        numeros[:12] + primeiro,
        [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    )

    #Compara os dígitos calculados com os informados
    return numeros[-2:] == primeiro + segundo


#Verifica a validade matemática dos CNPJs
cnpjs_validos = dados["cnpj"].apply(validar_cnpj)

#Verifica se os CNPJs seguem a máscara esperada
formato_correto = dados["cnpj"].fillna("").str.fullmatch(
    r"\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}"
)

#Exibe o resultado da validação
print(f"Clientes analisados: {len(dados)}")
print(f"CNPJs matematicamente válidos: {cnpjs_validos.sum()}")
print(f"CNPJs matematicamente inválidos: {(~cnpjs_validos).sum()}")
print(f"CNPJs fora do formato: {(~formato_correto).sum()}")