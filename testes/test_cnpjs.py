import unittest
from scripts.tratamento_dados import padronizar_cnpj


class TestPadronizacaoCNPJs(unittest.TestCase):
    """Verifica casos usuais e exceções do tratamento de cnpjs."""

    def test_cnpj_sem_mascara(self):
        """Aplica a máscara aos dígitos puros."""
        self.assertEqual(
            padronizar_cnpj("27868011280598"),
            "27.868.011/2805-98"
        )

    def test_cnpj_ja_formatado(self):
        """Evita duplicar a pontuação existente."""
        self.assertEqual(
            padronizar_cnpj("27.868.011/2805-98"),
            "27.868.011/2805-98"
        )

    def test_cnpj_com_pontuacao_diferente(self):
        """Uniformiza separadores alternativos."""
        self.assertEqual(
            padronizar_cnpj("27-868-011-2805-98"),
            "27.868.011/2805-98"
        )

    def test_cnpj_invalido(self):
        """Preserva a entrada fora do formato reconhecido."""
        self.assertEqual(
            padronizar_cnpj("12345"),
            "12345"
        )

    def test_valor_ausente(self):
        """Evita transformar ausência em texto."""
        self.assertIsNone(padronizar_cnpj(None))


if __name__ == "__main__":
    unittest.main()
