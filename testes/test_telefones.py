import unittest
from scripts.tratamento_dados import padronizar_telefone


class TestPadronizacaoTelefones(unittest.TestCase):

    def test_celular(self):
        self.assertEqual(
            padronizar_telefone("61970855700"),
            "(61) 97085-5700"
        )

    def test_celular_com_codigo_brasil(self):
        self.assertEqual(
            padronizar_telefone("+55 61 95386-2084"),
            "(61) 95386-2084"
        )

    def test_telefone_fixo(self):
        self.assertEqual(
            padronizar_telefone("6139702193"),
            "(61) 3970-2193"
        )

    def test_telefone_invalido(self):
        self.assertEqual(
            padronizar_telefone("12345"),
            "12345"
        )

    def test_valor_ausente(self):
        self.assertIsNone(padronizar_telefone(None))


if __name__ == "__main__":
    unittest.main()