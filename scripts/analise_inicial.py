# Importa a biblioteca Pandas para leitura e análise dos dados
import pandas as pd

# Importa Path para localizar arquivos independentemente da pasta de execução
from pathlib import Path

# Identifica a pasta principal do projeto
pasta_projeto = Path(__file__).resolve().parent.parent

# Define o caminho do CSV original, sem modificar seu conteúdo
caminho_csv = pasta_projeto / "dados" / "02-clientes_distribuidora_vetor.csv"

# Importa a biblioteca para analisar caracteres acentuados
import unicodedata

# Cria uma função auxiliar para comparar textos sem diferenças de acentuação
def normalizar_para_comparacao(texto):
    """Produz uma chave sem acentos para comparar grafias no diagnóstico."""

    # Converte o texto para minúsculas e separa letras dos acentos
    texto_normalizado = unicodedata.normalize("NFD", texto.strip().casefold())

    # Remove apenas os sinais de acentuação da versão temporária
    return "".join(
        caractere
        for caractere in texto_normalizado
        if unicodedata.category(caractere) != "Mn"
    )

# Importa a classe datetime para verificar se as datas existem no calendário
from datetime import datetime

# Define os formatos de data identificados no CSV original
formatos_datas = [
    "%Y-%m-%d",   #Ano-mês-dia
    "%d/%m/%Y",   #Dia/mês/ano
    "%d-%m-%Y",   #Dia-mês-ano
    "%b %d, %Y"   #Mês abreviado em inglês, dia e ano
]

# Cria uma função para verificar se uma data é válida
# A função não modifica o valor original
def validar_data(data):
    """Verifica se o calendário admite a data em um dos formatos conhecidos."""

    # Verifica se o valor está ausente
    if pd.isna(data):
        return False

    # Remove espaços nas extremidades apenas para a comparação
    data = str(data).strip()

    # Tenta interpretar a data utilizando cada formato identificado
    for formato in formatos_datas:

        try:
            # Verifica se a data corresponde ao formato e existe no calendário
            datetime.strptime(data, formato)

            # Retorna verdadeiro quando encontra uma interpretação válida
            return True

        except ValueError:
            # Se o formato não corresponder, tenta o próximo
            continue

    # Retorna falso quando nenhum formato permite interpretar a data
    return False

# Verifica se existem datas de cadastro posteriores à data atual
# Utiliza a função de validação já criada para interpretar os formatos

def converter_data_para_comparacao(data):
    """Converte datas reconhecidas para a análise cronológica."""

    # Percorre os formatos de data identificados anteriormente
    for formato in formatos_datas:

        try:
            # Converte a data para um objeto datetime sem alterar o CSV
            return datetime.strptime(str(data).strip(), formato)

        except ValueError:
            # Tenta o próximo formato quando não há correspondência
            continue

    # Retorna None se nenhum formato permitir a conversão
    return None

# Define uma função para validar matematicamente os dígitos verificadores do CNPJ
# A função utiliza somente os números, independentemente da máscara original
def validar_cnpj(cnpj):
    """Confere os dígitos verificadores sem consultar a situação cadastral."""

    # Verifica se o CNPJ está ausente
    if pd.isna(cnpj):
        return False

    # Remove todos os caracteres que não são números
    numeros = "".join(caractere for caractere in str(cnpj) if caractere.isdigit())

    # Verifica se existem exatamente 14 dígitos
    if len(numeros) != 14:
        return False

    # Rejeita sequências formadas pelo mesmo dígito repetido
    if numeros == numeros[0] * 14:
        return False

    # Define os pesos utilizados no cálculo do primeiro dígito verificador
    pesos_primeiro = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]

    # Calcula a soma ponderada dos 12 primeiros dígitos
    soma_primeiro = sum(
        int(numero) * peso
        for numero, peso in zip(numeros[:12], pesos_primeiro)
    )

    # Calcula o primeiro dígito verificador
    resto_primeiro = soma_primeiro % 11
    primeiro_digito = 0 if resto_primeiro < 2 else 11 - resto_primeiro

    # Define os pesos utilizados no cálculo do segundo dígito verificador
    pesos_segundo = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]

    # Calcula a soma ponderada dos 13 primeiros dígitos
    soma_segundo = sum(
        int(numero) * peso
        for numero, peso in zip(numeros[:13], pesos_segundo)
    )

    # Calcula o segundo dígito verificador
    resto_segundo = soma_segundo % 11
    segundo_digito = 0 if resto_segundo < 2 else 11 - resto_segundo

    # Compara os dígitos calculados com os dois últimos dígitos do CNPJ
    return (
        primeiro_digito == int(numeros[12])
        and segundo_digito == int(numeros[13])
    )

# Analisa a estrutura dos telefones brasileiros
# Utiliza os números já extraídos anteriormente, sem modificar o CSV

# Cria uma função para verificar a estrutura básica dos telefones
def validar_estrutura_telefone(telefone):
    """Verifica a estrutura do telefone sem confirmar sua titularidade."""

    # Verifica se o telefone está ausente
    if pd.isna(telefone):
        return False

    # Remove caracteres que não são números
    numeros = "".join(
        caractere for caractere in str(telefone)
        if caractere.isdigit()
    )

    # Remove o código internacional 55 quando presente em números de 13 dígitos
    if len(numeros) == 13 and numeros.startswith("55"):
        numeros = numeros[2:]

    # Verifica se o número possui 10 ou 11 dígitos após a normalização
    if len(numeros) not in (10, 11):
        return False

    # Verifica se o DDD está dentro da faixa numérica básica esperada
    ddd = numeros[:2]

    if not 11 <= int(ddd) <= 99:
        return False

    # Verifica a estrutura básica de um celular com DDD
    if len(numeros) == 11:
        return numeros[2] == "9"

    # Verifica a estrutura básica de um telefone fixo com DDD
    return numeros[2] in "2345"


def main():
    """Gera o diagnóstico em memória sem alterar o arquivo original."""
    # Lê o arquivo CSV, considerando que os campos são separados por ponto e vírgula
    # dtype=str preserva os dados como texto, incluindo zeros à esquerda (dtype = tipo de dado)
    dados = pd.read_csv(caminho_csv, sep=";", dtype=str)

    # Exibe a quantidade de registros e colunas encontrados
    print("\nQuantidade de linhas e colunas:")
    print(dados.shape)

    # Exibe os nomes das colunas presentes no arquivo
    print("\nColunas encontradas:")
    print(dados.columns.tolist())

    # Exibe os cinco primeiros registros para conhecer a estrutura dos dados
    print("\nPrimeiros cinco registros:")
    print(dados.head())

    # Verifica a quantidade de valores ausentes em cada coluna
    print("\nValores ausentes por coluna:")
    print(dados.isna().sum())

    # Verifica se existem identificadores de clientes repetidos
    print("\nQuantidade de IDs de clientes duplicados:")
    print(dados["id_cliente"].duplicated().sum())

    # Exibe os formatos encontrados na coluna de datas
    # Permite identificar padrões diferentes antes da padronização
    # Identifica os diferentes padrões de formatação das datas
    # Substitui números por 9 para agrupar datas com a mesma estrutura
    # Mostra quantos registros existem em cada padrão
    padroes_datas = dados["data_cadastro"].str.replace(r"\d", "9", regex=True)

    print("\nPadrões encontrados nas datas de cadastro:")
    print(padroes_datas.value_counts())

    # Verifica quantos CNPJs aparecem repetidos na base de clientes
    # Remove apenas os caracteres de formatação para comparar os números
    # Não modifica os CNPJs existentes no arquivo CSV original
    cnpjs_comparacao = dados["cnpj"].str.replace(r"\D", "", regex=True)

    # Conta as ocorrências repetidas após a remoção da pontuação
    print("\nQuantidade de CNPJs duplicados:")
    print(cnpjs_comparacao.duplicated().sum())

    # Verifica a quantidade de dígitos dos CNPJs após remover a pontuação
    # Um CNPJ deve conter exatamente 14 dígitos
    # Esta análise não altera os valores originais do CSV
    quantidade_digitos_cnpj = cnpjs_comparacao.str.len()

    # Mostra quantos CNPJs possuem cada quantidade de dígitos
    print("\nQuantidade de dígitos dos CNPJs:")
    print(quantidade_digitos_cnpj.value_counts().sort_index())

    # Conta os CNPJs que não possuem exatamente 14 dígitos
    print("\nCNPJs com quantidade incorreta de dígitos:")
    print((quantidade_digitos_cnpj != 14).sum())

    # Remove temporariamente os caracteres que não são números dos telefones
    # Preserva os valores originais do CSV
    telefones_comparacao = dados["telefone"].str.replace(r"\D", "", regex=True)

    # Conta quantos telefones possuem cada quantidade de dígitos
    # Ajuda a identificar números incompletos ou fora dos formatos esperados
    print("\nQuantidade de dígitos dos telefones:")
    print(telefones_comparacao.str.len().value_counts().sort_index())

    # Verifica quantos telefones aparecem repetidos após remover a formatação
    print("\nQuantidade de telefones duplicados:")
    print(telefones_comparacao.duplicated().sum())

    # Analisa os endereços de e-mail sem modificar os dados originais
    # Remove espaços nas extremidades e converte temporariamente para minúsculas
    emails_comparacao = dados["email"].str.strip().str.lower()

    # Verifica possíveis e-mails duplicados após a padronização temporária
    print("\nQuantidade de e-mails duplicados:")
    print(emails_comparacao.duplicated().sum())

    # Verifica e-mails que não seguem uma estrutura básica de endereço eletrônico
    # A expressão exige caracteres antes e depois do @ e um domínio com ponto
    emails_invalidos = ~emails_comparacao.str.fullmatch(
        r"[^@\s]+@[^@\s]+\.[^@\s]+",
        na=False
    )

    # Conta os e-mails que apresentam estrutura inválida
    print("\nQuantidade de e-mails com formato inválido:")
    print(emails_invalidos.sum())

    # Exibe os registros com e-mails de formato inválido para investigação
    print("\nRegistros com e-mails de formato inválido:")
    print(dados.loc[emails_invalidos, ["id_cliente", "email"]])

    # Exibe os registros com e-mails duplicados para investigação
    print("\nRegistros com e-mails duplicados:")
    print(dados.loc[dados["email"].duplicated(keep=False), ["id_cliente", "email"]].sort_values("email"))

    # Analisa os CEPs sem modificar os dados originais
    # Remove caracteres que não são números, preservando os zeros à esquerda
    ceps_comparacao = dados["cep"].fillna("").str.replace(r"\D", "", regex=True)

    # Conta a quantidade de dígitos dos CEPs preenchidos
    print("\nQuantidade de dígitos dos CEPs preenchidos:")
    print(ceps_comparacao[ceps_comparacao != ""].str.len().value_counts().sort_index())

    # Identifica CEPs preenchidos que não possuem exatamente 8 dígitos
    ceps_invalidos = (ceps_comparacao != "") & (ceps_comparacao.str.len() != 8)

    # Exibe a quantidade de CEPs com tamanho incorreto
    print("\nQuantidade de CEPs com tamanho inválido:")
    print(ceps_invalidos.sum())

    # Mostra os registros que precisam de investigação
    print("\nRegistros com CEP de tamanho inválido:")
    print(dados.loc[ceps_invalidos, ["id_cliente", "cep"]])

    # Conta quantas vezes cada CEP preenchido aparece no arquivo
    frequencia_ceps = ceps_comparacao[ceps_comparacao != ""].value_counts()

    # Identifica os CEPs que aparecem mais de uma vez
    ceps_repetidos = frequencia_ceps[frequencia_ceps > 1]

    # Exibe a quantidade de CEPs distintos que possuem repetições
    print("\nQuantidade de CEPs distintos repetidos:")
    print(len(ceps_repetidos))

    # Exibe os CEPs repetidos e suas respectivas frequências
    print("\nCEPs repetidos e quantidade de ocorrências:")
    print(ceps_repetidos.to_string())

    # Identifica registros que possuem CEP composto apenas por zeros
    ceps_zerados = ceps_comparacao == "00000000"

    # Exibe a quantidade de registros com CEP zerado
    print("\nQuantidade de registros com CEP zerado:")
    print(ceps_zerados.sum())

    # Exibe os clientes e bairros associados aos CEPs zerados
    print("\nClientes com CEP zerado:")
    print(dados.loc[ceps_zerados, ["id_cliente", "bairro_informado", "cep"]].to_string(index=False))

    # Seleciona os CEPs preenchidos que não são compostos apenas por zeros
    ceps_consultaveis = ceps_comparacao[
        (ceps_comparacao != "") &
        (ceps_comparacao != "00000000") &
        (ceps_comparacao.str.len() == 8)
    ]

    # Identifica os CEPs distintos disponíveis para consulta externa
    ceps_unicos_consultaveis = sorted(ceps_consultaveis.unique())

    # Exibe a quantidade de CEPs distintos disponíveis para consulta
    print("\nQuantidade de CEPs distintos disponíveis para consulta:")
    print(len(ceps_unicos_consultaveis))

    # Exibe a lista de CEPs que poderão ser consultados
    print("\nCEPs disponíveis para consulta:")
    for cep in ceps_unicos_consultaveis:
        print(cep)

    # Verifica espaços desnecessários no início ou no final dos valores
    # Analisa todas as colunas sem modificar o CSV original
    print("\nQuantidade de valores com espaços nas extremidades por coluna:")

    # Percorre todas as colunas do conjunto de dados
    for coluna in dados.columns:

        # Identifica valores preenchidos que possuem espaços nas extremidades
        valores_com_espacos = (
            dados[coluna].notna()
            & (dados[coluna] != dados[coluna].str.strip())
        )

        # Exibe a quantidade encontrada em cada coluna
        print(f"{coluna}: {valores_com_espacos.sum()}")

        # Verifica a variedade de escrita nos campos de localização
    # Não modifica os valores originais do CSV
    colunas_localizacao = ["bairro_informado", "cidade", "uf"]

    # Percorre os campos de localização
    for coluna in colunas_localizacao:

        # Conta quantas formas diferentes aparecem no arquivo original
        valores_originais = dados[coluna].dropna().nunique()

        # Padroniza temporariamente as letras para comparação
        valores_comparacao = dados[coluna].dropna().str.strip().str.casefold()

        # Conta quantas formas diferentes permanecem após a comparação
        valores_padronizados = valores_comparacao.nunique()

        # Exibe os resultados sem alterar os dados
        print(f"\nAnálise de escrita da coluna {coluna}:")
        print(f"Valores distintos no original: {valores_originais}")
        print(f"Valores distintos ignorando maiúsculas/minúsculas: {valores_padronizados}")

        # Identifica bairros que possuem diferentes formas de escrita
    # Ignora diferenças entre letras maiúsculas e minúsculas
    bairros_comparacao = dados["bairro_informado"].dropna()

    # Agrupa os bairros utilizando uma versão temporária em letras minúsculas
    grupos_bairros = bairros_comparacao.groupby(
        bairros_comparacao.str.casefold()
    )

    # Exibe somente os grupos que possuem mais de uma forma de escrita
    print("\nBairros com variações de maiúsculas e minúsculas:")

    for bairro_padronizado, grupo in grupos_bairros:

        # Obtém as diferentes formas originais encontradas no CSV
        formas_originais = grupo.unique()

        # Mostra apenas os bairros com grafias diferentes
        if len(formas_originais) > 1:
            print(f"{bairro_padronizado}: {list(formas_originais)}")


    # Seleciona os bairros preenchidos sem alterar os valores originais
    bairros_preenchidos = dados["bairro_informado"].dropna()

    # Aplica a normalização temporária para comparação
    bairros_sem_acentos = bairros_preenchidos.map(normalizar_para_comparacao)

    # Compara a quantidade de bairros distintos antes e depois da normalização
    print("\nAnálise de bairros ignorando maiúsculas, minúsculas e acentos:")
    print(f"Valores distintos no original: {bairros_preenchidos.nunique()}")
    print(f"Valores distintos após normalização: {bairros_sem_acentos.nunique()}")

    # Agrupa as diferentes grafias encontradas para cada bairro
    grupos_normalizados = bairros_preenchidos.groupby(bairros_sem_acentos)

    # Exibe os bairros que possuem mais de uma grafia
    print("\nBairros com variações de escrita ou acentuação:")

    for bairro_normalizado, grupo in grupos_normalizados:

        # Obtém as grafias originais existentes no CSV
        formas_originais = grupo.unique()

        # Mostra somente os grupos que apresentam variações
        if len(formas_originais) > 1:
            print(f"{bairro_normalizado}: {list(formas_originais)}")

    # Verifica os valores de cidade e UF encontrados no CSV
    # Permite conferir se os registros apresentam localidades coerentes
    print("\nValores encontrados na coluna cidade:")
    print(dados["cidade"].value_counts(dropna=False))

    # Exibe os estados informados e suas quantidades
    print("\nValores encontrados na coluna UF:")
    print(dados["uf"].value_counts(dropna=False))

    # Analisa os vendedores responsáveis cadastrados no CSV
    # Exibe os nomes originais e a quantidade de clientes de cada vendedor
    print("\nVendedores responsáveis e quantidade de clientes:")
    print(dados["vendedor_responsavel"].value_counts(dropna=False))

    # Compara os nomes ignorando diferenças entre maiúsculas e minúsculas
    # Não modifica os nomes originais do CSV
    vendedores_comparacao = (
        dados["vendedor_responsavel"]
        .dropna()
        .str.strip()
        .str.casefold()
    )

    # Exibe a quantidade de nomes distintos antes e depois da comparação
    print("\nAnálise de escrita dos vendedores:")
    print(f"Nomes distintos no original: {dados['vendedor_responsavel'].dropna().nunique()}")
    print(f"Nomes distintos ignorando maiúsculas/minúsculas: {vendedores_comparacao.nunique()}")

    # Analisa as razões sociais sem modificar os dados originais
    # Remove espaços nas extremidades e ignora diferenças de maiúsculas/minúsculas
    razoes_sociais_comparacao = (
        dados["razao_social"]
        .dropna()
        .str.strip()
        .str.casefold()
    )

    # Compara a quantidade de razões sociais distintas
    print("\nAnálise das razões sociais:")
    print(f"Valores distintos no original: {dados['razao_social'].dropna().nunique()}")
    print(f"Valores distintos ignorando maiúsculas/minúsculas: {razoes_sociais_comparacao.nunique()}")

    # Identifica possíveis razões sociais repetidas após a comparação
    razoes_duplicadas = razoes_sociais_comparacao.duplicated(keep=False)

    # Exibe a quantidade de registros envolvidos em possíveis duplicações
    print("\nQuantidade de registros com razões sociais repetidas:")
    print(razoes_duplicadas.sum())

    # Mostra os registros para investigação, preservando os valores originais
    print("\nRegistros com razões sociais repetidas:")
    print(dados.loc[razoes_duplicadas, ["id_cliente", "razao_social", "cnpj"]])

    # Identifica datas que contêm nomes de meses em vez de apenas números
    # Essa verificação ajuda a separar datas que exigem interpretação específica
    datas_com_meses_escritos = dados["data_cadastro"].str.contains(
        r"[A-Za-zÀ-ÿ]",
        regex=True,
        na=False
    )

    # Exibe a quantidade de datas que contêm nomes de meses
    print("\nQuantidade de datas com meses escritos por extenso ou abreviados:")
    print(datas_com_meses_escritos.sum())

    # Mostra os registros correspondentes para análise
    print("\nRegistros com nomes de meses nas datas:")
    print(dados.loc[datas_com_meses_escritos, ["id_cliente", "data_cadastro"]])


    # Aplica a validação a todas as datas de cadastro
    datas_validas = dados["data_cadastro"].apply(validar_data)

    # Conta quantas datas foram reconhecidas como válidas
    print("\nQuantidade de datas válidas:")
    print(datas_validas.sum())

    # Conta quantas datas não foram reconhecidas
    print("\nQuantidade de datas inválidas ou não reconhecidas:")
    print((~datas_validas).sum())

    # Exibe os registros que precisam de investigação
    print("\nRegistros com datas inválidas ou não reconhecidas:")
    print(dados.loc[~datas_validas, ["id_cliente", "data_cadastro"]])


    # Converte temporariamente as datas para permitir a comparação
    datas_convertidas = dados["data_cadastro"].apply(converter_data_para_comparacao)

    # Obtém a data atual para verificar possíveis cadastros futuros
    data_atual = datetime.now()

    # Identifica datas posteriores ao momento atual
    datas_futuras = datas_convertidas.apply(
        lambda data: data is not None and data > data_atual
    )

    # Exibe a quantidade de datas futuras encontradas
    print("\nQuantidade de datas de cadastro futuras:")
    print(datas_futuras.sum())

    # Mostra os registros correspondentes para investigação
    print("\nRegistros com datas de cadastro futuras:")
    print(dados.loc[datas_futuras, ["id_cliente", "data_cadastro"]])

    # Analisa a formatação original dos CNPJs
    # Identifica quantos estão com máscara e quantos possuem apenas números
    cnpjs_originais = dados["cnpj"].fillna("")

    # Verifica CNPJs escritos somente com 14 dígitos
    cnpjs_sem_mascara = cnpjs_originais.str.fullmatch(r"\d{14}")

    # Verifica CNPJs com a máscara tradicional XX.XXX.XXX/XXXX-XX
    cnpjs_com_mascara = cnpjs_originais.str.fullmatch(
        r"\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}"
    )

    # Identifica formatos diferentes dos dois padrões esperados
    cnpjs_outros_formatos = ~(cnpjs_sem_mascara | cnpjs_com_mascara)

    # Exibe as quantidades encontradas
    print("\nAnálise da formatação dos CNPJs:")
    print(f"CNPJs sem máscara: {cnpjs_sem_mascara.sum()}")
    print(f"CNPJs com máscara tradicional: {cnpjs_com_mascara.sum()}")
    print(f"CNPJs com outros formatos: {cnpjs_outros_formatos.sum()}")

    # Exibe os registros com formatos diferentes para investigação
    print("\nRegistros com CNPJs em outros formatos:")
    print(dados.loc[cnpjs_outros_formatos, ["id_cliente", "cnpj"]])


    # Aplica a validação matemática aos CNPJs do CSV
    cnpjs_validos = dados["cnpj"].apply(validar_cnpj)

    # Exibe a quantidade de CNPJs matematicamente válidos
    print("\nQuantidade de CNPJs matematicamente válidos:")
    print(cnpjs_validos.sum())

    # Exibe a quantidade de CNPJs matematicamente inválidos
    print("\nQuantidade de CNPJs matematicamente inválidos:")
    print((~cnpjs_validos).sum())

    # Mostra os registros com CNPJs inválidos para investigação
    print("\nRegistros com CNPJs matematicamente inválidos:")
    print(dados.loc[~cnpjs_validos, ["id_cliente", "cnpj"]])


    # Aplica a verificação aos telefones do CSV
    telefones_estrutura_valida = dados["telefone"].apply(
        validar_estrutura_telefone
    )

    # Exibe a quantidade de telefones com estrutura compatível
    print("\nQuantidade de telefones com estrutura brasileira compatível:")
    print(telefones_estrutura_valida.sum())

    # Exibe a quantidade de telefones com estrutura incompatível
    print("\nQuantidade de telefones com estrutura incompatível:")
    print((~telefones_estrutura_valida).sum())

    # Mostra os registros que precisam de investigação
    print("\nRegistros com estrutura de telefone incompatível:")
    print(
        dados.loc[
            ~telefones_estrutura_valida,
            ["id_cliente", "telefone"]
        ]
    )

    # Analisa a estrutura básica dos endereços de e-mail
    # A verificação não altera os valores originais do CSV

    # Identifica e-mails que seguem uma estrutura básica esperada
    # Exige texto antes do @, domínio e extensão após o ponto
    emails_estrutura_valida = dados["email"].fillna("").str.fullmatch(
        r"[^@\s]+@[^@\s.]+(?:\.[^@\s.]+)+"
    )

    # Exibe a quantidade de e-mails com estrutura compatível
    print("\nQuantidade de e-mails com estrutura compatível:")
    print(emails_estrutura_valida.sum())

    # Exibe a quantidade de e-mails com estrutura incompatível
    print("\nQuantidade de e-mails com estrutura incompatível:")
    print((~emails_estrutura_valida).sum())

    # Mostra os registros que precisam de investigação
    print("\nRegistros com estrutura de e-mail incompatível:")
    print(
        dados.loc[
            ~emails_estrutura_valida,
            ["id_cliente", "email"]
        ]
    )


if __name__ == "__main__":
    main()
