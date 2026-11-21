import unittest
from scripts.tratamento_dados import padronizar_cnpj


class TestPadronizacaoCNPJs(unittest.TestCase):

    def test_cnpj_sem_mascara(self):
        self.assertEqual(
            padronizar_cnpj("27868011280598"),
            "27.868.011/2805-98"
        )

    def test_cnpj_ja_formatado(self):
        self.assertEqual(
            padronizar_cnpj("27.868.011/2805-98"),
            "27.868.011/2805-98"
        )

    def test_cnpj_com_pontuacao_diferente(self):
        self.assertEqual(
            padronizar_cnpj("27-868-011-2805-98"),
            "27.868.011/2805-98"
        )

    def test_cnpj_invalido(self):
        self.assertEqual(
            padronizar_cnpj("12345"),
            "12345"
        )

    def test_valor_ausente(self):
        self.assertIsNone(padronizar_cnpj(None))


if __name__ == "__main__":
    unittest.main()