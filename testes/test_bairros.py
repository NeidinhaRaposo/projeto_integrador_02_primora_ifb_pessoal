import unittest
from scripts.tratamento_dados import padronizar_bairro


class TestPadronizacaoBairros(unittest.TestCase):
    """Verifica casos usuais e exceções do tratamento de bairros."""

    def test_vicente_pires(self):
        """Reconhece a abreviação de Vicente Pires."""
        self.assertEqual(padronizar_bairro("vte pires"), "Vicente Pires")

    def test_aguas_claras(self):
        """Recupera a grafia acentuada de Águas Claras."""
        self.assertEqual(padronizar_bairro("aguas claras - df"), "Águas Claras")

    def test_bairro_desconhecido(self):
        """Preserva o nome ausente do dicionário."""
        self.assertEqual(padronizar_bairro("Bairro Teste"), "Bairro Teste")

    def test_valor_ausente(self):
        """Mantém a ausência de bairro."""
        self.assertIsNone(padronizar_bairro(None))


if __name__ == "__main__":
    unittest.main()
