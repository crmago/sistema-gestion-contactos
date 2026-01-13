import unittest
from models import Contacto
from manager import GestionContactos

class TestSistemaContactos(unittest.TestCase):
    def setUp(self):
        """Prepara un gestor y un contacto de prueba antes de cada test."""
        self.gestion = GestionContactos()
        self.contacto = Contacto("Test User", "12345", "test@mail.com", "Calle Falsa 123")

    def test_registro_exitoso(self):
        """Prueba que el registro guarda el contacto en la lista."""
        self.gestion.registrar(self.contacto)
        self.assertEqual(len(self.gestion.obtener_todos()), 1)

    def test_busqueda(self):
        """Prueba que la búsqueda encuentra coincidencias."""
        self.gestion.registrar(self.contacto)
        resultados = self.gestion.buscar("Test")
        self.assertEqual(len(resultados), 1)
        self.assertEqual(resultados[0]['nombre'], "Test User")

    def test_eliminar(self):
        """Prueba que se puede eliminar por nombre."""
        self.gestion.registrar(self.contacto)
        self.gestion.eliminar("Test User")
        self.assertEqual(len(self.gestion.obtener_todos()), 0)

if __name__ == "__main__":
    unittest.main()