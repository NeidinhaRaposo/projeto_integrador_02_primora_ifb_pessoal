"""Serviços de administração, emissão de credenciais e documentação da API."""
from django.contrib import admin
from django.urls import include, path
from drf_spectacular import views as documentos
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.permissions import AllowAny

# A documentação usa um único contrato para as duas interfaces de consulta.
urlpatterns = [
    path("admin/", admin.site.urls),
    # O primeiro acesso usa a senha do usuário e dispensa um token prévio.
    path("api/auth/token/", ObtainAuthToken.as_view(
        authentication_classes=(), permission_classes=(AllowAny,)
    ), name="emitir-token"),
    path("api/schema/", documentos.SpectacularAPIView.as_view(), name="contrato"),
    path("api/redoc/", documentos.SpectacularRedocView.as_view(url_name="contrato")),
    path("api/docs/", documentos.SpectacularSwaggerView.as_view(url_name="contrato")),
    path("api/", include("carteira.urls")),
]
