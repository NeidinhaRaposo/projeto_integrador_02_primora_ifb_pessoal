"""Cadastro comercial e histórico das decisões do ETL de Neidiman."""
from unicodedata import combining, normalize

from django.db import models


def chave_geografica(nome):
    """Forma uma chave de consulta sem alterar a grafia exibida nos relatórios."""
    texto = " ".join((nome or "").casefold().split())
    return "".join(letra for letra in normalize("NFD", texto) if not combining(letra))


class Vendedor(models.Model):
    """Responsável por uma carteira, inclusive quando ainda não há clientes."""

    id_vendedor = models.BigAutoField(primary_key=True)
    nome_vendedor = models.CharField("nome do vendedor", max_length=150)

    class Meta:
        """Ordena homônimos pela chave e configura a lista administrativa."""

        ordering = ("nome_vendedor", "id_vendedor")
        verbose_name_plural = "vendedores"

    def __str__(self):
        """Distingue pessoas com o mesmo nome na seleção do responsável."""
        return f"{self.nome_vendedor} (nº {self.pk})"


class Cliente(models.Model):
    """O código da origem identifica o mesmo cliente na API, no ETL e no histórico."""

    id_cliente = models.SlugField("código do cliente", primary_key=True, max_length=20)
    vendedor = models.ForeignKey(
        Vendedor, on_delete=models.RESTRICT, related_name="carteira"
    )
    razao_social = models.CharField("razão social", max_length=255)
    data_cadastro_normalizado = models.DateField("data de cadastro")
    cnpj_normalizado = models.CharField("CNPJ", max_length=14, db_index=True)
    email = models.EmailField("e-mail", blank=True, null=True)
    telefone_normalizado = models.CharField("telefone", max_length=32, blank=True, null=True)
    cep_normalizado = models.CharField("CEP", max_length=8, blank=True, null=True)
    bairro_normalizado = models.CharField("bairro", max_length=160, blank=True, null=True)
    # Campo interno para igualdade e busca por trecho nas duas bases suportadas.
    chave_bairro = models.TextField(editable=False, default="")

    class Meta:
        """Mantém a ordem dos códigos estável nas consultas da carteira."""

        ordering = ("id_cliente",)

    def save(self, *args, **kwargs):
        """Sincroniza a chave de busca também nas edições parciais do bairro."""
        self.chave_bairro = chave_geografica(self.bairro_normalizado)
        campos = kwargs.get("update_fields")
        if campos is not None and "bairro_normalizado" in campos:
            kwargs["update_fields"] = set(campos) | {"chave_bairro"}
        super().save(*args, **kwargs)

    def __str__(self):
        """Mostra o código de origem junto da razão social."""
        return f"{self.pk} · {self.razao_social}"


class Auditoria(models.Model):
    """Transformação aplicada no CSV, retida mesmo após exclusão do cadastro."""

    # A referência é textual porque o histórico tem vida própria.
    id_cliente = models.CharField("código na origem", max_length=20, db_index=True)
    campo_alterado = models.CharField("coluna", max_length=64)
    motivo_alteracao = models.TextField("critério aplicado")
    valor_original = models.TextField("antes", blank=True, null=True)
    valor_tratado = models.TextField("depois", blank=True, null=True)
    data_registro = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        """Relaciona a transformação ao cadastro de origem."""
        return f"{self.campo_alterado} em {self.id_cliente}"


# Complementos do ETL de Neidiman, registrados em 1548efa.
# Armazena os registros originais da distribuidora antes do tratamento
class ClienteOriginal(models.Model):
    """Preserva a primeira versão recebida em JSON."""
    id_cliente = models.CharField(max_length=20, unique=True)
    dados_originais = models.JSONField()
    data_importacao = models.DateTimeField(auto_now_add=True)

    class Meta:
        """Flexiona as duas palavras do rótulo exibido no painel administrativo."""
        verbose_name_plural = "clientes originais"

    def __str__(self):
        """Exibe uma identificação legível do registro no painel administrativo."""
        return self.id_cliente


# Armazena inconsistências identificadas durante a validação dos dados
class Inconsistencia(models.Model):
    """Registra pendências para revisão sem alterar o cadastro."""
    id_cliente = models.CharField(max_length=20, db_index=True)
    campo = models.CharField(max_length=100)
    valor_original = models.TextField(null=True, blank=True)
    valor_tratado = models.TextField(null=True, blank=True)
    tipo_inconsistencia = models.TextField()
    data_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Exibe uma identificação legível do registro no painel administrativo."""
        return f"{self.id_cliente} - {self.campo}"
