# Importa Pandas para leitura dos dados
import pandas as pd

# Importa Path para localizar os arquivos do projeto
from pathlib import Path

# Identifica a pasta principal do projeto
pasta_projeto = Path(__file__).resolve().parent.parent

# Define o caminho dos dados tratados
caminho_csv = pasta_projeto / "dados" / "tratados" / "clientes_tratados.csv"

# Verifica os dígitos verificadores de um CNPJ
def validar_cnpj(cnpj):
    """Confere os dígitos verificadores sem consultar a situação cadastral."""
    if pd.isna(cnpj):
        return False

    numeros = "".join(caractere for caractere in str(cnpj) if caractere.isdigit())

    # Rejeita valores com tamanho incorreto ou dígitos repetidos
    if len(numeros) != 14 or len(set(numeros)) == 1:
        return False

    # Calcula um dígito verificador pelo módulo 11
    def calcular_digito(base, pesos):
        """Obtém um dígito pelo módulo 11 usando os pesos da etapa."""
        soma = sum(int(numero) * peso for numero, peso in zip(base, pesos))
        resto = soma % 11
        return "0" if resto < 2 else str(11 - resto)

    # Calcula o primeiro dígito verificador
    primeiro = calcular_digito(
        numeros[:12],
        [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    )

    # Calcula o segundo dígito verificador
    segundo = calcular_digito(
        numeros[:12] + primeiro,
        [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    )

    # Compara os dígitos calculados com os informados
    return numeros[-2:] == primeiro + segundo


def main():
    """Avalia os CNPJs tratados e grava as ocorrências por cliente."""
    # Lê os dados preservando os campos como texto
    dados = pd.read_csv(caminho_csv, sep=";", dtype=str)


    # Verifica a validade matemática dos CNPJs
    cnpjs_validos = dados["cnpj"].apply(validar_cnpj)

    # Verifica se os CNPJs seguem a máscara esperada
    formato_correto = dados["cnpj"].fillna("").str.fullmatch(
        r"\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}"
    )

    # Exibe o resultado da validação
    print(f"Clientes analisados: {len(dados)}")
    print(f"CNPJs matematicamente válidos: {cnpjs_validos.sum()}")
    print(f"CNPJs matematicamente inválidos: {(~cnpjs_validos).sum()}")
    print(f"CNPJs fora do formato: {(~formato_correto).sum()}")

    # Identifica CNPJs duplicados
    cnpjs_duplicados = dados["cnpj"].duplicated(keep=False)

    print(f"CNPJs duplicados: {cnpjs_duplicados.sum()}")

    # Registra individualmente as inconsistências dos CNPJs
    registros_auditoria = []

    for indice in dados.index:
        inconsistencias = []

        if not cnpjs_validos.loc[indice]:
            inconsistencias.append("CNPJ matematicamente inválido")

        if not formato_correto.loc[indice]:
            inconsistencias.append("CNPJ fora do formato")

        if cnpjs_duplicados.loc[indice]:
            inconsistencias.append("CNPJ duplicado")

        for inconsistencia in inconsistencias:
            registros_auditoria.append({
                "id_cliente": dados.loc[indice, "id_cliente"],
                "cnpj": dados.loc[indice, "cnpj"],
                "tipo_inconsistencia": inconsistencia
            })

    # Cria o DataFrame de auditoria
    auditoria_cnpjs = pd.DataFrame(
        registros_auditoria,
        columns=["id_cliente", "cnpj", "tipo_inconsistencia"]
    )

    # Exporta a auditoria
    caminho_auditoria = (
        pasta_projeto / "dados" / "tratados" / "auditoria_cnpjs.csv"
    )

    auditoria_cnpjs.to_csv(
        caminho_auditoria,
        sep=";",
        index=False,
        encoding="utf-8-sig"
    )

    print(f"Inconsistências registradas: {len(auditoria_cnpjs)}")
    print(f"Auditoria gerada: {caminho_auditoria}")


if __name__ == "__main__":
    main()
