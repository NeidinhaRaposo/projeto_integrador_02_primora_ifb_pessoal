"""Recursos de manutenção e leitura da carteira da Distribuidora Vetor."""
from django.db.models import Count, F
from django.db.models.deletion import RestrictedError
from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema
from rest_framework import generics
from rest_framework.exceptions import APIException

from scripts.tratamento_dados import padronizar_bairro
from .contratos import Criterios, DadosComerciais, DadosResponsavel, LinhaRegional
from .models import Cliente, Vendedor, chave_geografica


class ListaComercial(generics.ListCreateAPIView):
    """Registra um cliente ou consulta a carteira com filtros cumulativos."""

    serializer_class = DadosComerciais
    queryset = Cliente.objects.all()

    def get_queryset(self):
        """Combina parâmetros validados sem interpretar expressões SQL do usuário."""
        selecao = Criterios(data=self.request.query_params)
        selecao.is_valid(raise_exception=True)
        campos = dict(selecao.validated_data)
        if "bairro_normalizado" in campos:
            nome = padronizar_bairro(campos.pop("bairro_normalizado"))
            campos["chave_bairro"] = chave_geografica(nome)
        return super().get_queryset().filter(**campos)

    @extend_schema(parameters=[Criterios], summary="Consultar clientes da carteira")
    def get(self, request, *args, **kwargs):
        """Documenta os filtros disponíveis somente no método de consulta."""
        return self.list(request, *args, **kwargs)


class FichaComercial(generics.RetrieveUpdateDestroyAPIView):
    """Consulta, edita ou exclui o cliente pelo código fornecido no cadastro."""

    queryset = Cliente.objects.all()
    serializer_class = DadosComerciais
    lookup_field = "id_cliente"


class EquipeComercial(generics.ListCreateAPIView):
    """Lista os responsáveis comerciais ou registra um novo vendedor."""

    queryset = Vendedor.objects.all()
    serializer_class = DadosResponsavel


class CarteiraPendente(APIException):
    """Sinaliza que o responsável ainda atende clientes."""

    status_code = 409
    default_detail = "Transfira os clientes antes de retirar o vendedor da equipe."
    default_code = "carteira_ocupada"


class FichaResponsavel(generics.RetrieveUpdateDestroyAPIView):
    """Gerencia um vendedor sem deixar cadastros sem responsável."""

    queryset = Vendedor.objects.all()
    serializer_class = DadosResponsavel
    lookup_field = "id_vendedor"

    def perform_destroy(self, instance):
        """Converte a restrição relacional em uma resposta de conflito."""
        try:
            instance.delete()
        except RestrictedError as erro:
            raise CarteiraPendente() from erro


class CarteiraIndividual(generics.ListAPIView):
    """Serve as duas rotas de clientes de um vendedor com a mesma regra."""

    serializer_class = DadosComerciais
    queryset = Cliente.objects.all()

    def get_queryset(self):
        """Distingue um vendedor sem clientes de um número inexistente."""
        if getattr(self, "swagger_fake_view", False):
            return self.queryset.none()
        responsavel = get_object_or_404(Vendedor, pk=self.kwargs["id_vendedor"])
        return responsavel.carteira.all()


class Localidades(generics.ListAPIView):
    """Encontra um trecho do bairro sem distinguir acentos e caixa."""

    serializer_class = DadosComerciais
    queryset = Cliente.objects.all()

    def get_queryset(self):
        """Evita uma consulta geral quando o texto não contém termo pesquisável."""
        termo = chave_geografica(self.kwargs.get("nome"))
        if not termo:
            return self.queryset.none()
        return super().get_queryset().filter(chave_bairro__contains=termo)


class DistribuicaoRegional(generics.ListAPIView):
    """Totaliza a carteira por bairro integral, mantendo subdivisões distintas."""

    serializer_class = LinhaRegional
    # A contagem da chave do cliente inclui o grupo sem bairro declarado.
    queryset = (
        Cliente.objects.values(bairro=F("bairro_normalizado"))
        .annotate(quantidade=Count("id_cliente"))
        .order_by("-quantidade", "bairro")
    )
