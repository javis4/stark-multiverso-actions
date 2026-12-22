import unittest

from multiverso import (
    obtener_heroes,
    contar_heroes,
    agregar_heroe,
    existe_heroe,
    transferir_heroe,
    universos
)


class TestMultiverso(unittest.TestCase):

    def setUp(self):
        """Restaurar los datos antes de cada prueba."""
        universos.clear()
        universos.update({
            "Tierra-616": ["Iron Man", "Thor", "Hulk"],
            "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
            "Tierra-199999": ["Spider-Man", "Ant-Man"]
        })

    def test_contar_heroes(self):
        self.assertEqual(
            contar_heroes("Tierra-616"), 3
        )

    def test_obtener_heroes(self):
        self.assertIn(
            "Thor",
            obtener_heroes("Tierra-616")
        )

    def test_agregar_heroe(self):
        agregar_heroe("Tierra-616", "Hawkeye")

        self.assertTrue(
            existe_heroe("Tierra-616", "Hawkeye")
        )

    def test_evitar_duplicados(self):
        agregar_heroe("Tierra-616", "Thor")

        self.assertEqual(
            contar_heroes("Tierra-616"), 3
        )

    def test_universo_inexistente(self):
        self.assertEqual(
            obtener_heroes("Tierra-999"), []
        )

    def test_transferir_heroe(self):
    resultado = transferir_heroe(
        "Tierra-616",
        "Tierra-838",
        "Hulk"
    )

    self.assertTrue(resultado)
    self.assertNotIn("Hulk", obtener_heroes("Tierra-616"))
    self.assertIn("Hulk", obtener_heroes("Tierra-838"))


    def test_transferir_a_universo_nuevo(self):
    resultado = transferir_heroe(
        "Tierra-616",
        "Tierra-999",
        "Hulk"
    )

    self.assertTrue(resultado)
    self.assertIn("Hulk", obtener_heroes("Tierra-999"))

    def test_transferir_heroe_inexistente(self):
    resultado = transferir_heroe(
        "Tierra-616",
        "Tierra-838",
        "Loki"
    )

    self.assertFalse(resultado)
    self.assertNotIn("Loki", obtener_heroes("Tierra-838"))


    def test_evitar_duplicado_al_transferir(self):
    universos["Tierra-838"].append("Thor")

    resultado = transferir_heroe(
        "Tierra-616",
        "Tierra-838",
        "Thor"
    )

    self.assertFalse(resultado)
    self.assertIn("Thor", obtener_heroes("Tierra-616"))
    self.assertEqual(
        obtener_heroes("Tierra-838").count("Thor"), 1
    )



if __name__ == "__main__":
    unittest.main()

