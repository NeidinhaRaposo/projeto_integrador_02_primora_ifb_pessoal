import unittest
from unittest.mock import patch, Mock

from scripts.consulta_cep import consultar_cep, consultar_viacep


class TestConsultaCEP(unittest.TestCase):
    """Verifica casos usuais e exceções do tratamento de ceps."""

    def test_cep_incompleto(self):
        """Evita consulta com menos de oito dígitos."""
        resultado = consultar_cep("71900")
        self.assertEqual(resultado["status"], "invalido")

    def test_cep_zerado(self):
        """Impede consultar o código composto só de zeros."""
        resultado = consultar_cep("00000-000")
        self.assertEqual(resultado["status"], "invalido")

    @patch("scripts.consulta_cep.consultar_viacep")
    def test_cep_valido(self, mock_consulta):
        """Encaminha o CEP sem hífen ao serviço simulado."""
        mock_consulta.return_value = {"cep": "71900-100"}

        resultado = consultar_cep("71900-100")

        mock_consulta.assert_called_once_with("71900100")
        self.assertEqual(resultado["cep"], "71900-100")

    @patch("scripts.consulta_cep.requests.get")
    def test_cep_nao_encontrado(self, mock_get):
        """Trata o indicador de endereço inexistente."""
        resposta = Mock()
        resposta.json.return_value = {"erro": True}
        mock_get.return_value = resposta

        resultado = consultar_viacep("99999999")

        self.assertEqual(resultado["status"], "nao_encontrado")

    @patch("scripts.consulta_cep.requests.get")
    def test_cep_encontrado(self, mock_get):
        """Preserva os dados de endereço da resposta simulada."""
        resposta = Mock()
        resposta.json.return_value = {
            "cep": "71900-100",
            "logradouro": "Rua Exemplo",
            "bairro": "Centro",
            "localidade": "Brasília",
            "uf": "DF"
        }
        mock_get.return_value = resposta

        resultado = consultar_viacep("71900100")

        self.assertEqual(resultado["bairro"], "Centro")
        self.assertEqual(resultado["uf"], "DF")


if __name__ == "__main__":
    unittest.main()
