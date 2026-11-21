import unittest
from scripts.tratamento_dados import padronizar_data


class TestPadronizacaoDatas(unittest.TestCase):

    def test_data_com_barras(self):
        self.assertEqual(
            padronizar_data("28/02/2022"),
            "2022-02-28"
        )

    def test_data_com_hifens(self):
        self.assertEqual(
            padronizar_data("08-01-2022"),
            "2022-01-08"
        )

    def test_data_em_ingles(self):
        self.assertEqual(
            padronizar_data("Dec 24, 2023"),
            "2023-12-24"
        )

    def test_data_padronizada(self):
        self.assertEqual(
            padronizar_data("2022-02-28"),
            "2022-02-28"
        )

    def test_data_invalida(self):
        self.assertEqual(
            padronizar_data("31/02/2024"),
            "31/02/2024"
        )

    def test_valor_ausente(self):
        self.assertIsNone(padronizar_data(None))

    def test_string_vazia(self):
        self.assertEqual(padronizar_data(""), "")


if __name__ == "__main__":
    unittest.main()