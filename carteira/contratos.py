"""Representações públicas e conversão de entradas segundo o ETL."""
from rest_framework import serializers

from scripts.tratamento_dados import (
    cep_para_banco, cnpj_para_banco, padronizar_bairro, padronizar_data,
    padronizar_telefone,
)
from .models import Cliente, Vendedor


class DataDeEntrada(serializers.DateField):
    """Aceita as grafias do arquivo de origem antes da validação de calendário."""

    def to_internal_value(self, data):
        """Conserva a validação de datas impossíveis do Django REST Framework."""
        if isinstance(data, str):
            data = padronizar_data(data)
        return super().to_internal_value(data)


class DocumentoNumerico(serializers.CharField):
    """Valida a estrutura do documento sem descartar os CNPJs fictícios."""

    def to_internal_value(self, data):
        """Trata os separadores como apresentação e conserva os zeros iniciais."""
        valor = super().to_internal_value(data)
        numero = cnpj_para_banco(valor)
        if len(numero) != 14 or not numero.isascii() or not numero.isdecimal():
            raise serializers.ValidationError("O CNPJ precisa de 14 dígitos.")
        return numero


class EnderecoPostal(serializers.CharField):
    """Aceita CEP ausente, oito dígitos ou a máscara postal convencional."""

    def to_internal_value(self, data):
        """Verifica o formato sem fazer requisição a um serviço externo."""
        valor = cep_para_banco(super().to_internal_value(data))
        if not valor or len(valor) != 8 or not valor.isascii() or not valor.isdecimal():
            raise serializers.ValidationError("Use oito dígitos, com hífen opcional.")
        return valor


class DadosComerciais(serializers.ModelSerializer):
    """Contrato público do cliente sem os campos internos do mecanismo de busca."""

    vendedor_id = serializers.PrimaryKeyRelatedField(
        source="vendedor", queryset=Vendedor.objects.all()
    )
    data_cadastro_normalizado = DataDeEntrada()
    cnpj_normalizado = DocumentoNumerico()
    cep_normalizado = EnderecoPostal(required=False, allow_blank=True, allow_null=True)

    class Meta:
        """Publica somente o conjunto de informações previsto no enunciado."""

        model = Cliente
        fields = (
            "id_cliente", "razao_social", "cnpj_normalizado", "telefone_normalizado",
            "email", "bairro_normalizado", "cep_normalizado",
            "data_cadastro_normalizado", "vendedor_id",
        )

    def validate(self, attrs):
        """Preserva a identidade e padroniza apenas os valores enviados."""
        if self.instance and attrs.get("id_cliente", self.instance.pk) != self.instance.pk:
            raise serializers.ValidationError({"id_cliente": "O código é permanente."})
        for campo, regra in (
            ("bairro_normalizado", padronizar_bairro),
            ("telefone_normalizado", padronizar_telefone),
        ):
            if campo in attrs:
                attrs[campo] = regra(attrs[campo]) or None
        for campo in ("cep_normalizado", "email"):
            if attrs.get(campo) == "":
                attrs[campo] = None
        return attrs


class DadosResponsavel(serializers.ModelSerializer):
    """Expõe a identificação comercial do vendedor."""

    class Meta:
        """Atribui ao banco a geração do número de vendedor."""

        model = Vendedor
        fields = ("id_vendedor", "nome_vendedor")


class Criterios(serializers.Serializer):
    """Parâmetros opcionais de seleção da coleção de clientes."""

    id_cliente = serializers.SlugField(required=False)
    vendedor_id = serializers.IntegerField(min_value=1, required=False)
    bairro_normalizado = serializers.CharField(required=False)
    cnpj_normalizado = DocumentoNumerico(required=False)


class LinhaRegional(serializers.Serializer):
    """Total de cadastros por nome canônico, inclusive o grupo sem informação."""

    bairro = serializers.CharField(allow_null=True)
    quantidade = serializers.IntegerField(min_value=1)
