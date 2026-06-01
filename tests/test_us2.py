import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
from modelo.revision import Revision
from unittest.mock import MagicMock
from servicio.gestor_de_revisiones import GestorDeRevisiones

def hacer_revision(estado="Pendiente"):
    r = Revision("abc123", "Fix login", "Descripción")
    r.estado = estado
    return r

class TestGestorDeRevisiones(unittest.TestCase):

    def setUp(self):
        self.repositorio = MagicMock()
        self.gestor = GestorDeRevisiones(self.repositorio)

    # ---- TESTS VERDES ----

    def test_TC01_estado_inicial_pendiente(self):
        """TC-01: Estado inicial de la revisión es Pendiente"""
        r = Revision("1", "Titulo", "Desc")
        self.assertEqual(r.estado, "Pendiente")

    def test_TC02_aprobacion_correcta(self):
        """TC-02: Aprobación correcta de una revisión"""
        r = hacer_revision()
        self.repositorio.obtener_por_id.return_value = r
        resultado = self.gestor.aprobar("abc123", "Maria")
        self.assertEqual(resultado.estado, "Aprobada")

    def test_TC03_rechazo_correcto(self):
        """TC-03: Rechazo correcto de una revisión"""
        r = hacer_revision()
        self.repositorio.obtener_por_id.return_value = r
        resultado = self.gestor.rechazar("abc123", "Juan")
        self.assertEqual(resultado.estado, "Rechazada")

    def test_TC04_se_guarda_revisor_al_aprobar(self):
        """TC-04: Se guarda el revisor al aprobar"""
        r = hacer_revision()
        self.repositorio.obtener_por_id.return_value = r
        resultado = self.gestor.aprobar("abc123", "Maria")
        self.assertEqual(resultado.revisor, "Maria")

    def test_TC05_se_guarda_revisor_al_rechazar(self):
        """TC-05: Se guarda el revisor al rechazar"""
        r = hacer_revision()
        self.repositorio.obtener_por_id.return_value = r
        resultado = self.gestor.rechazar("abc123", "Juan")
        self.assertEqual(resultado.revisor, "Juan")

    def test_TC06_revision_pendiente_identificada(self):
        """TC-06: La revisión pendiente es identificada correctamente"""
        r = hacer_revision("Pendiente")
        self.assertTrue(r.puede_procesarse())

    def test_TC07_revision_aprobada_identificada(self):
        """TC-07: La revisión aprobada es identificada correctamente"""
        r = hacer_revision("Aprobada")
        self.assertFalse(r.puede_procesarse())

    def test_TC08_revision_rechazada_identificada(self):
        """TC-08: La revisión rechazada es identificada correctamente"""
        r = hacer_revision("Rechazada")
        self.assertFalse(r.puede_procesarse())

    # ---- TESTS ROJOS ----

    def test_TC09_error_aprobar_revision_ya_procesada(self):
        """TC-09: Error al intentar aprobar una revisión ya procesada"""
        r = hacer_revision("Aprobada")
        self.repositorio.obtener_por_id.return_value = r
        with self.assertRaises(Exception) as ctx:
            self.gestor.aprobar("abc123", "Luis")
        self.assertIn("ya fue procesada", str(ctx.exception))

    def test_TC10_error_rechazar_revision_ya_procesada(self):
        """TC-10: Error al intentar rechazar una revisión ya procesada"""
        r = hacer_revision("Rechazada")
        self.repositorio.obtener_por_id.return_value = r
        with self.assertRaises(Exception) as ctx:
            self.gestor.rechazar("abc123", "Luis")
        self.assertIn("ya fue procesada", str(ctx.exception))

if __name__ == "__main__":
    unittest.main()
