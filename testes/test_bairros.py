import unittest
from scripts.tratamento_dados import padronizar_bairro


class TestPadronizacaoBairros(unittest.TestCase):

    def test_vicente_pires(self):
        self.assertEqual(padronizar_bairro("vte pires"), "Vicente Pires")

    def test_aguas_claras(self):
        self.assertEqual(padronizar_bairro("aguas claras - df"), "Águas Claras")

    def test_bairro_desconhecido(self):
        self.assertEqual(padronizar_bairro("Bairro Teste"), "Bairro Teste")

    def test_valor_ausente(self):
        self.assertIsNone(padronizar_bairro(None))


if __name__ == "__main__":
    unittest.main()