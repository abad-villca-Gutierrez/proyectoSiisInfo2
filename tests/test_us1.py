import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
from unittest.mock import MagicMock
from servicio.registro_revision_servicio import RegistroRevisionServicio
from modelo.revision import Revision

class TestRegistroRevision(unittest.TestCase):

    def setUp(self):
        self.repo = MagicMock()
        self.repo.obtener_todas.return_value = []
        self.servicio = RegistroRevisionServicio(self.repo)

    # ══════════════════════════════════════════════
    # TESTS VERDES
    # ══════════════════════════════════════════════

    def test_TC01_registro_exitoso_titulo_y_descripcion_validos(self):
        """TC-01: Registro exitoso con título y descripción válidos"""
        revision = self.servicio.registrar("Fix bug en login", "Se corrigió el flujo de auth")
        self.assertEqual(revision.titulo, "Fix bug en login")
        self.assertEqual(revision.descripcion, "Se corrigió el flujo de auth")
        self.repo.guardar.assert_called_once_with(revision)

    def test_TC06_revision_registrada_aparece_en_listado(self):
        """TC-06: La revisión registrada aparece en el listado"""
        r = Revision("1", "Titulo", "Desc")
        self.repo.obtener_todas.return_value = [r]
        resultado = self.servicio.obtener_todas()
        self.assertIn(r, resultado)

    def test_TC07_multiples_revisiones_en_listado(self):
        """TC-07: Múltiples revisiones se muestran todas en el listado"""
        self.repo.obtener_todas.return_value = [
            Revision("1", "Titulo 1", "Desc 1"),
            Revision("2", "Titulo 2", "Desc 2"),
            Revision("3", "Titulo 3", "Desc 3"),
        ]
        resultado = self.servicio.obtener_todas()
        self.assertEqual(len(resultado), 3)

    def test_TC08_estado_inicial_es_pendiente(self):
        """TC-08: Toda revisión registrada tiene estado 'Pendiente' por defecto"""
        revision = self.servicio.registrar("Titulo", "Descripción válida")
        self.assertEqual(revision.estado, "Pendiente")

    # ══════════════════════════════════════════════
    # TESTS ROJOS
    # ══════════════════════════════════════════════

    def test_TC02_error_al_registrar_con_titulo_vacio(self):
        """TC-02: Error al registrar con título vacío"""
        with self.assertRaises(ValueError) as ctx:
            self.servicio.registrar("", "Descripción válida")
        self.assertIn("título", str(ctx.exception).lower())

    def test_TC03_registro_bloqueado_con_titulo_vacio(self):
        """TC-03: El registro se bloquea mientras el título esté vacío"""
        with self.assertRaises(ValueError):
            self.servicio.registrar("   ", "Descripción válida")
        self.repo.guardar.assert_not_called()

    def test_TC04_error_al_registrar_con_descripcion_vacia(self):
        """TC-04: Error al registrar con descripción vacía"""
        with self.assertRaises(ValueError) as ctx:
            self.servicio.registrar("Titulo válido", "")
        self.assertIn("descripción", str(ctx.exception).lower())

    def test_TC05_registro_bloqueado_con_descripcion_vacia(self):
        """TC-05: El registro se bloquea mientras la descripción esté vacía"""
        with self.assertRaises(ValueError):
            self.servicio.registrar("Titulo válido", "   ")
        self.repo.guardar.assert_not_called()

if __name__ == "__main__":
    unittest.main()
