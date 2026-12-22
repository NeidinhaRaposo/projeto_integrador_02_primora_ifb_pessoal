import unittest
from scripts.tratamento_dados import padronizar_data


class TestPadronizacaoDatas(unittest.TestCase):
    """Verifica casos usuais e exceções do tratamento de datas."""

    def test_data_com_barras(self):
        """Converte dia, mês e ano separados por barras."""
        self.assertEqual(
            padronizar_data("28/02/2022"),
            "2022-02-28"
        )

    def test_data_com_hifens(self):
        """Interpreta o dia antes do mês no formato brasileiro."""
        self.assertEqual(
            padronizar_data("08-01-2022"),
            "2022-01-08"
        )

    def test_data_em_ingles(self):
        """Converte mês abreviado em inglês."""
        self.assertEqual(
            padronizar_data("Dec 24, 2023"),
            "2023-12-24"
        )

    def test_data_padronizada(self):
        """Mantém a data ISO inalterada."""
        self.assertEqual(
            padronizar_data("2022-02-28"),
            "2022-02-28"
        )

    def test_data_invalida(self):
        """Preserva a data impossível para revisão."""
        self.assertEqual(
            padronizar_data("31/02/2024"),
            "31/02/2024"
        )

    def test_valor_ausente(self):
        """Mantém o valor nulo."""
        self.assertIsNone(padronizar_data(None))

    def test_string_vazia(self):
        """Preserva a entrada vazia."""
        self.assertEqual(padronizar_data(""), "")


if __name__ == "__main__":
    unittest.main()
