"""Rotas comerciais com chaves explícitas e uma consulta de carteira compartilhada."""
from django.urls import path

from . import views

app_name = "carteira"
por_responsavel = views.CarteiraIndividual.as_view()
urlpatterns = [
    path("clientes/", views.ListaComercial.as_view(), name="clientes"),
    path("clientes/bairro/<str:nome>/", views.Localidades.as_view(), name="localidade"),
    path("clientes/vendedor/<int:id_vendedor>/", por_responsavel, name="responsavel"),
    path("clientes/<slug:id_cliente>/", views.FichaComercial.as_view(), name="ficha"),
    path("vendedores/", views.EquipeComercial.as_view(), name="equipe"),
    path("vendedores/<int:id_vendedor>/clientes/", por_responsavel, name="carteira"),
    path("vendedores/<int:id_vendedor>/", views.FichaResponsavel.as_view(), name="vendedor"),
    path("relatorios/bairros/", views.DistribuicaoRegional.as_view(), name="regioes"),
]
