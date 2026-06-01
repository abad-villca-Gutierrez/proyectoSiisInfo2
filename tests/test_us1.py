import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
from unittest.mock import MagicMock
from servicio.registro_revision_servicio import RegistroRevisionServicio

class TestRegistroRevision(unittest.TestCase):

    def setUp(self):
        self.repositorio = MagicMock()
        self.repositorio.obtener_todas.return_value = []
        self.servicio = RegistroRevisionServicio(self.repositorio)

    # ---- TESTS VERDES ----

    def test_TC01_registro_exitoso(self):
        """TC-01: Registro exitoso con título y descripción válidos"""
        revision = self.servicio.registrar("Fix bug login", "Se corrigió el flujo de autenticación")
        self.assertEqual(revision.titulo, "Fix bug login")
        self.assertEqual(revision.descripcion, "Se corrigió el flujo de autenticación")
        self.repositorio.guardar.assert_called_once()

    def test_TC06_revision_aparece_en_listado(self):
        """TC-06: La revisión registrada aparece en el listado"""
        from modelo.revision import Revision
        r = Revision("1", "Fix bug login", "Descripción")
        self.repositorio.obtener_todas.return_value = [r]
        resultado = self.servicio.obtener_todas()
        self.assertEqual(len(resultado), 1)

    def test_TC07_multiples_revisiones_en_listado(self):
        """TC-07: Múltiples revisiones se muestran todas"""
        from modelo.revision import Revision
        self.repositorio.obtener_todas.return_value = [
            Revision("1", "Titulo 1", "Desc 1"),
            Revision("2", "Titulo 2", "Desc 2"),
        ]
        resultado = self.servicio.obtener_todas()
        self.assertEqual(len(resultado), 2)

    def test_TC08_estado_inicial_pendiente(self):
        """TC-08: Toda revisión registrada tiene estado Pendiente"""
        revision = self.servicio.registrar("Titulo", "Descripción válida")
        self.assertEqual(revision.estado, "Pendiente")

    # ---- TESTS ROJOS ----

    def test_TC02_error_titulo_vacio(self):
        """TC-02: Error al registrar con título vacío"""
        with self.assertRaises(ValueError) as ctx:
            self.servicio.registrar("", "Descripción válida")
        self.assertIn("título", str(ctx.exception).lower())

    def test_TC03_bloqueo_con_titulo_vacio(self):
        """TC-03: El registro se bloquea con título vacío"""
        with self.assertRaises(ValueError):
            self.servicio.registrar("   ", "Descripción válida")
        self.repositorio.guardar.assert_not_called()

    def test_TC04_error_descripcion_vacia(self):
        """TC-04: Error al registrar con descripción vacía"""
        with self.assertRaises(ValueError) as ctx:
            self.servicio.registrar("Titulo válido", "")
        self.assertIn("descripción", str(ctx.exception).lower())

    def test_TC05_bloqueo_con_descripcion_vacia(self):
        """TC-05: El registro se bloquea con descripción vacía"""
        with self.assertRaises(ValueError):
            self.servicio.registrar("Titulo válido", "   ")
        self.repositorio.guardar.assert_not_called()

if __name__ == "__main__":
    unittest.main()
