import unittest

from pedido import fechar_pedido

CASOS = [
    ([(25, 2)], 2, "", "R$ 55,00"),
    ([(12.5, 1), (8, 2)], 5, "", "R$ 37,50"),
    ([(15, 1)], 1, "", "ERRO: pedido mínimo de R$ 20,00"),
    ([(40, 3)], 6, "", "R$ 120,00"),
    ([(30, 2)], 2, "LINCE10", "R$ 59,00"),
    ([(90, 2)], 4, "LINCE10", "R$ 165,00"),
    ([(22, 1)], 9, "", "ERRO: fora da área de entrega"),
    ([(22, 1)], 3, "  fretegratis ", "R$ 22,00"),
    ([(10, 0)], 2, "", "ERRO: item inválido"),
    ([(25, 1)], 8, "CUPOMFAKE", "R$ 34,00"),
]


class TestFecharPedido(unittest.TestCase):
    def test_casos_do_teste_tecnico(self):
        for itens, km, cupom, esperado in CASOS:
            with self.subTest(itens=itens, km=km, cupom=cupom):
                self.assertEqual(fechar_pedido(itens, km, cupom), esperado)

    def test_distancia_negativa(self):
        self.assertEqual(fechar_pedido([(25, 1)], -4, ""), "ERRO: distância inválida")

    def test_quantidade_quebrada(self):
        self.assertEqual(fechar_pedido([(25, 1.5)], 2, ""), "ERRO: item inválido")


if __name__ == "__main__":
    unittest.main()
