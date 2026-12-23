"""Cenários individuais de aceite do Projeto Primora."""
import io
from collections import Counter
from contextlib import redirect_stdout
from secrets import token_urlsafe
from unittest.mock import patch

from django.apps import apps
from django.contrib import admin
from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

from scripts import integracao_postgresql as carga
from .models import Auditoria, Cliente, ClienteOriginal, Inconsistencia, Vendedor


def credencial():
    """Cria um operador fictício com senha efêmera no banco de teste."""
    senha = token_urlsafe()
    pessoa = get_user_model().objects.create_user(username="operador-local", password=senha)
    return {"username": pessoa.username, "password": senha}


def requisitar(navegador, metodo, rota, dados):
    """Envia JSON pelo cliente HTTP do Django e devolve a resposta integral."""
    return getattr(navegador, metodo)(rota, dados, content_type="application/json")


def executar_carga():
    """Executa o carregador real com arquivos locais e captura o relatório."""
    saida = io.StringIO()
    with redirect_stdout(saida):
        carga.main()
    return saida.getvalue()


class AcessoHTTP(TestCase):
    """Verifica a fronteira entre usuários públicos, operadores e equipe do admin."""

    def test_login_invalido_nao_emite_chave(self):
        """Recusa segredo incorreto mesmo quando o usuário existe."""
        entrada = credencial()
        entrada["password"] = token_urlsafe()
        resultado = requisitar(self.client, "post", "/api/auth/token/", entrada)
        self.assertEqual(resultado.status_code, 400)
        self.assertNotIn("token", resultado.json())

    def test_sem_identificacao_so_pode_consultar(self):
        """Recusa todos os verbos de escrita nas duas coleções antes da consulta."""
        for entidade in ("vendedores", "clientes"):
            raiz = f"/api/{entidade}/"
            self.assertEqual(self.client.get(raiz).status_code, 200)
            for verbo in ("post", "put", "patch", "delete"):
                with self.subTest(entidade=entidade, verbo=verbo):
                    rota = raiz if verbo == "post" else raiz + "77/"
                    self.assertEqual(requisitar(self.client, verbo, rota, {}).status_code, 401)

    def test_chave_inventada_nao_autoriza_operacoes(self):
        """Não confunde a mera presença de cabeçalho com autenticação válida."""
        falso = Client(HTTP_AUTHORIZATION="Token " + token_urlsafe())
        self.assertEqual(requisitar(falso, "post", "/api/vendedores/", {}).status_code, 401)

    def test_documentacao_publica_e_historico_reservado(self):
        """Confere contrato publicado, interfaces e ausência de rotas de auditoria."""
        # Confere a identidade nas páginas HTML e no contrato consumido por elas.
        titulo = "API REST — Projeto Primora"
        for tela in ("docs", "redoc", "clientes", "vendedores"):
            pagina = self.client.get(f"/api/{tela}/", HTTP_ACCEPT="text/html")
            self.assertContains(pagina, titulo)
        resposta = self.client.get("/api/schema/", HTTP_ACCEPT="application/vnd.oai.openapi+json")
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.data["info"]["title"], titulo)
        caminhos = resposta.data["paths"]
        seguranca = caminhos["/api/auth/token/"]["post"].get("security", [])
        self.assertFalse(any(seguranca))
        self.assertIn("/api/clientes/bairro/{nome}/", caminhos)
        self.assertIn("/api/relatorios/bairros/", caminhos)
        for recurso in ("auditoria", "inconsistencias", "originais"):
            self.assertNotIn(recurso, str(caminhos).lower())
            self.assertEqual(self.client.get(f"/api/{recurso}/").status_code, 404)

    def test_administracao_interna_das_cinco_entidades(self):
        """Exige acesso de equipe para as tabelas e protege a trilha histórica."""
        # A página pública de entrada deve identificar o painel do projeto.
        self.assertContains(self.client.get(reverse("admin:login")), "Administração do Projeto Primora")
        modelos = list(apps.get_app_config("carteira").get_models())
        self.assertEqual(len(modelos), 5)
        for modelo in modelos:
            self.assertTrue(admin.site.is_registered(modelo))
            tela = reverse(f"admin:carteira_{modelo._meta.model_name}_changelist")
            self.assertEqual(self.client.get(tela).status_code, 302)
        gestora = get_user_model().objects.create_superuser(
            username="gestora", password=token_urlsafe()
        )
        self.client.force_login(gestora)
        # Confere o plural que aparece no menu e na lista de registros de origem.
        for pagina in ("admin:index", "admin:carteira_clienteoriginal_changelist"):
            self.assertContains(self.client.get(reverse(pagina)), "Clientes originais")
        for modelo in (ClienteOriginal, Auditoria, Inconsistencia):
            prefixo = f"admin:carteira_{modelo._meta.model_name}"
            self.assertEqual(self.client.get(reverse(prefixo + "_changelist")).status_code, 200)
            self.assertEqual(self.client.get(reverse(prefixo + "_add")).status_code, 403)


class Atendimento(TestCase):
    """Acompanha a abertura, transferência e encerramento de um cadastro."""

    @classmethod
    def setUpTestData(cls):
        """Obtém token pelo endpoint e prepara um responsável pelo atendimento."""
        login = requisitar(Client(), "post", "/api/auth/token/", credencial())
        cls.chave = login.json()["token"]
        cls.origem = Vendedor.objects.create(nome_vendedor="Lia do Cerrado")
        cls.entrada = {
            "id_cliente": "LOJA-52", "razao_social": "Papelaria Horizonte",
            "vendedor_id": cls.origem.pk, "data_cadastro_normalizado": "09/04/2024",
            "cnpj_normalizado": "01.234.567/0001-89",
        }

    def setUp(self):
        """Separa o operador das consultas anônimas de conferência."""
        self.operador = Client(HTTP_AUTHORIZATION=f"Token {self.chave}")
        self.rota = "/api/clientes/LOJA-52/"

    def abrir(self, **opcionais):
        """Registra o cliente com os complementos escolhidos para o cenário."""
        resposta = requisitar(self.operador, "post", "/api/clientes/", self.entrada | opcionais)
        self.assertEqual(resposta.status_code, 201, resposta.content)
        return resposta.json()

    def test_registro_minimo_e_leitura_por_codigo(self):
        """Usa o código externo no endereço e preserva campos opcionais nulos."""
        recebido = self.abrir()
        self.assertEqual(self.client.get(self.rota).json(), recebido)
        self.assertEqual(recebido["cnpj_normalizado"], "01234567000189")
        self.assertEqual(recebido["data_cadastro_normalizado"], "2024-04-09")
        self.assertIsNone(recebido["cep_normalizado"])
        self.assertNotIn("chave_bairro", recebido)

    def test_validacao_de_entrada(self):
        """Rejeita formatos inválidos, vendedor inexistente e ausência de obrigatórios."""
        for campo, ruim in (
            ("data_cadastro_normalizado", "2024-02-31"), ("cnpj_normalizado", "A123"),
            ("email", "sem-arroba"), ("cep_normalizado", "7A000000"),
            ("vendedor_id", self.origem.pk + 999), ("razao_social", ""),
        ):
            with self.subTest(campo=campo):
                r = requisitar(self.operador, "post", "/api/clientes/", self.entrada | {campo: ruim})
                self.assertEqual(r.status_code, 400)
                self.assertIn(campo, r.json())
        vazio = requisitar(self.operador, "post", "/api/clientes/", {})
        self.assertTrue(set(self.entrada).issubset(vazio.json()))
        self.assertFalse(Cliente.objects.exists())

    def test_codigo_permanece_unico_e_estavel(self):
        """Não duplica um código nem troca a identidade em atualização parcial."""
        self.abrir()
        repetida = requisitar(self.operador, "post", "/api/clientes/", self.entrada)
        troca = requisitar(self.operador, "patch", self.rota, {"id_cliente": "OUTRO"})
        self.assertEqual((repetida.status_code, troca.status_code), (400, 400))
        self.assertEqual(Cliente.objects.get().pk, "LOJA-52")

    def test_transferencia_entre_carteiras(self):
        """Exige realocação antes de remover o responsável anterior."""
        self.abrir()
        origem = f"/api/vendedores/{self.origem.pk}/"
        self.assertEqual(self.operador.delete(origem).status_code, 409)
        novo = requisitar(self.operador, "post", "/api/vendedores/", {"nome_vendedor": "Ivo"})
        self.assertEqual(novo.status_code, 201)
        destino = novo.json()["id_vendedor"]
        r = requisitar(self.operador, "patch", self.rota, {"vendedor_id": destino})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(self.client.get(origem + "clientes/").json(), [])
        self.assertEqual(self.operador.delete(origem).status_code, 204)
        self.assertEqual(self.client.get(origem).status_code, 404)
        self.assertEqual(self.client.get(f"/api/clientes/vendedor/{destino}/").json(), [r.json()])

    def test_revisao_do_nome_comercial_do_vendedor(self):
        """Confere atualização integral e parcial no registro consultável."""
        url = f"/api/vendedores/{self.origem.pk}/"
        for metodo in ("put", "patch"):
            alteracao = {"nome_vendedor": f"Equipe {metodo}"}
            self.assertEqual(requisitar(self.operador, metodo, url, alteracao).status_code, 200)
            self.assertEqual(self.client.get(url).json()["nome_vendedor"], alteracao["nome_vendedor"])

    def test_correcao_e_encerramento_da_ficha(self):
        """Atualiza todos os campos, confere o resultado e remove a ficha."""
        self.abrir()
        revisao = self.entrada | {"razao_social": "Nova Papelaria", "cep_normalizado": "01400-012"}
        r = requisitar(self.operador, "put", self.rota, revisao)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["cep_normalizado"], "01400012")
        self.assertEqual(self.client.get(self.rota).json()["razao_social"], "Nova Papelaria")
        self.assertEqual(self.operador.delete(self.rota).status_code, 204)
        self.assertEqual(self.client.get(self.rota).status_code, 404)

    def test_edicao_parcial_atualiza_busca_e_preserva_identidade(self):
        """Confere a máscara de telefone e atualização da chave geográfica após PATCH."""
        self.abrir(bairro_normalizado="Vte Pires")
        dados = {"bairro_normalizado": "GUARÁ II", "telefone_normalizado": "+55 61 98888-4200"}
        r = requisitar(self.operador, "patch", self.rota, dados)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["telefone_normalizado"], "(61) 98888-4200")
        self.assertEqual(self.client.get("/api/clientes/bairro/pires/").json(), [])
        self.assertEqual(self.client.get("/api/clientes/bairro/guara/").json(), [r.json()])

    def test_carteira_inexistente(self):
        """As duas formas de consultar a mesma carteira sinalizam ausência."""
        for url in ("/api/vendedores/0/clientes/", "/api/clientes/vendedor/0/"):
            self.assertEqual(self.client.get(url).status_code, 404)


class AceiteDaAmostra(TestCase):
    """Confronta a API com a amostra fictícia real do enunciado, sem rede."""

    @classmethod
    def setUpTestData(cls):
        """Carrega o lote local apenas uma vez para os casos independentes."""
        executar_carga()

    def test_balanco_da_carga(self):
        """Conta os cinco conjuntos e identifica as três revisões do Areal."""
        modelos = (Vendedor, ClienteOriginal, Cliente, Auditoria, Inconsistencia)
        self.assertEqual([m.objects.count() for m in modelos], [5, 47, 47, 91, 109])
        revisoes = Inconsistencia.objects.filter(tipo_inconsistencia__startswith="verificar_regiao_areal")
        self.assertSetEqual(set(revisoes.values_list("id_cliente", flat=True)),
                            {"CLI0010", "CLI0012", "CLI0032"})

    def test_total_regional_conserva_a_populacao(self):
        """Compara a agregação SQL com uma contagem independente em Python."""
        fichas = self.client.get("/api/clientes/").json()
        esperado = Counter(x["bairro_normalizado"] for x in fichas)
        saida = self.client.get("/api/relatorios/bairros/").json()
        self.assertEqual(len(saida), 10)
        self.assertEqual(esperado[None], 1)
        self.assertEqual({x["bairro"]: x["quantidade"] for x in saida}, esperado)

    def test_consulta_regional_tolera_acentos(self):
        """Pesquisa a mesma região com grafias distintas e abreviação por trecho."""
        for termo in ("Águas Claras", "AGUAS CLARAS", "claras", "ÁgUaS"):
            with self.subTest(termo=termo):
                url = reverse("carteira:localidade", kwargs={"nome": termo})
                self.assertEqual(len(self.client.get(url).json()), 22)
        self.assertEqual(self.client.get("/api/clientes/bairro/xyz/").json(), [])

    def test_selecao_exata_de_subdivisao(self):
        """A busca livre inclui as subdivisões e o filtro as separa."""
        base = "/api/clientes/"
        self.assertEqual(len(self.client.get(base + "bairro/guara/").json()), 6)
        exata = self.client.get(base, {"bairro_normalizado": "guara"}).json()
        self.assertEqual([x["bairro_normalizado"] for x in exata], ["Guará"])

    def test_carteiras_particionam_os_clientes(self):
        """Confere reciprocidade de rotas, filtro e cardinalidade de responsáveis."""
        encontrados = []
        for pessoa in Vendedor.objects.all():
            a = self.client.get(f"/api/clientes/vendedor/{pessoa.pk}/").json()
            b = self.client.get(f"/api/vendedores/{pessoa.pk}/clientes/").json()
            self.assertEqual(a, b)
            self.assertEqual(a, self.client.get("/api/clientes/", {"vendedor_id": pessoa.pk}).json())
            encontrados.extend(item["id_cliente"] for item in a)
        self.assertCountEqual(encontrados, Cliente.objects.values_list("pk", flat=True))

    def test_busca_combinada_com_documento_formatado(self):
        """Localiza um código com máscara e rejeita a combinação contraditória."""
        filtros = {"cnpj_normalizado": "84.959.310/3413-16", "id_cliente": "CLI0001"}
        self.assertEqual(len(self.client.get("/api/clientes/", filtros).json()), 1)
        filtros["id_cliente"] = "CLI0002"
        self.assertEqual(self.client.get("/api/clientes/", filtros).json(), [])

    def test_reimportacao_respeita_edicao_e_exclusao(self):
        """Repete a carga após manutenção e verifica a retenção do original."""
        login = requisitar(self.client, "post", "/api/auth/token/", credencial())
        operador = Client(HTTP_AUTHORIZATION="Token " + login.json()["token"])
        url = "/api/clientes/CLI0001/"
        self.assertEqual(requisitar(operador, "patch", url, {"razao_social": "Editada"}).status_code, 200)
        self.assertEqual(operador.delete("/api/clientes/CLI0002/").status_code, 204)
        executar_carga()
        self.assertEqual(self.client.get(url).json()["razao_social"], "Editada")
        self.assertFalse(Cliente.objects.filter(pk="CLI0002").exists())
        self.assertEqual(ClienteOriginal.objects.count(), 47)
        self.assertEqual(Auditoria.objects.count(), 91)
        self.assertEqual(Inconsistencia.objects.count(), 109)


class FalhaDeLote(TestCase):
    """Verifica o isolamento da carga antes de qualquer cadastro persistido."""

    def test_erro_no_ultimo_arquivo_reverte_o_lote(self):
        """A indisponibilidade da última auditoria desfaz inclusive os originais."""
        with patch.object(carga, "importar_auditoria_enderecos", side_effect=OSError("ensaio")):
            with self.assertRaises(OSError):
                executar_carga()
        for modelo in apps.get_app_config("carteira").get_models():
            self.assertFalse(modelo.objects.exists())
