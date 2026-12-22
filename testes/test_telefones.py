import unittest
from scripts.tratamento_dados import padronizar_telefone


class TestPadronizacaoTelefones(unittest.TestCase):
    """Verifica casos usuais e exceções do tratamento de telefones."""

    def test_celular(self):
        """Formata o celular com DDD."""
        self.assertEqual(
            padronizar_telefone("61970855700"),
            "(61) 97085-5700"
        )

    def test_celular_com_codigo_brasil(self):
        """Retira o código brasileiro antes de aplicar a máscara."""
        self.assertEqual(
            padronizar_telefone("+55 61 95386-2084"),
            "(61) 95386-2084"
        )

    def test_telefone_fixo(self):
        """Distingue a quantidade de dígitos do telefone fixo."""
        self.assertEqual(
            padronizar_telefone("6139702193"),
            "(61) 3970-2193"
        )

    def test_telefone_invalido(self):
        """Conserva o telefone inválido para revisão."""
        self.assertEqual(
            padronizar_telefone("12345"),
            "12345"
        )

    def test_valor_ausente(self):
        """Mantém o valor ausente sem criar um número."""
        self.assertIsNone(padronizar_telefone(None))


if __name__ == "__main__":
    unittest.main()
