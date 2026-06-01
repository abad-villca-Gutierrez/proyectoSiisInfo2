import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
from unittest.mock import MagicMock
from modelo.revision import Revision
from servicio.revision_servicio import RevisionServicio

def revision_pendiente():
    return Revision("id-001", "Fix login", "Descripción del fix")

def revision_aprobada():
    r = revision_pendiente()
    r.estado = "Aprobada"
    return r

def revision_rechazada():
    r = revision_pendiente()
    r.estado = "Rechazada"
    return r

class TestRevisionServicio(unittest.TestCase):

    def setUp(self):
        self.repo = MagicMock()
        self.servicio = RevisionServicio(self.repo)

    # ══════════════════════════════════════════════
    # TESTS VERDES
    # ══════════════════════════════════════════════

    def test_TC01_aprobar_correctamente_revision_pendiente(self):
        """TC-01: Aprobar correctamente una revisión pendiente"""
        r = revision_pendiente()
        self.repo.obtener_por_id.return_value = r
        resultado = self.servicio.aprobar("id-001")
        self.assertEqual(resultado.estado, "Aprobada")

    def test_TC02_rechazar_correctamente_revision_pendiente(self):
        """TC-02: Rechazar correctamente una revisión pendiente"""
        r = revision_pendiente()
        self.repo.obtener_por_id.return_value = r
        resultado = self.servicio.rechazar("id-001")
        self.assertEqual(resultado.estado, "Rechazada")

    def test_TC03_mostrar_estado_aprobada_en_listado(self):
        """TC-03: Mostrar estado 'Aprobada' en el listado"""
        self.repo.obtener_todas.return_value = [revision_aprobada()]
        revisiones = self.servicio.obtener_todas()
        self.assertEqual(revisiones[0].estado, "Aprobada")

    def test_TC04_mostrar_estado_rechazada_en_listado(self):
        """TC-04: Mostrar estado 'Rechazada' en el listado"""
        self.repo.obtener_todas.return_value = [revision_rechazada()]
        revisiones = self.servicio.obtener_todas()
        self.assertEqual(revisiones[0].estado, "Rechazada")

    def test_TC05_identificar_revision_pendiente(self):
        """TC-05: Identificar correctamente una revisión pendiente"""
        r = revision_pendiente()
        self.assertFalse(r.ya_fue_procesada())

    def test_TC06_identificar_revision_procesada(self):
        """TC-06: Identificar correctamente una revisión procesada"""
        r = revision_aprobada()
        self.assertTrue(r.ya_fue_procesada())

    # ══════════════════════════════════════════════
    # TESTS ROJOS
    # ══════════════════════════════════════════════

    def test_TC07_error_aprobar_revision_ya_procesada(self):
        """TC-07: Error al intentar aprobar una revisión ya procesada"""
        r = revision_aprobada()
        self.repo.obtener_por_id.return_value = r
        with self.assertRaises(Exception) as ctx:
            self.servicio.aprobar("id-001")
        self.assertIn("ya fue procesada", str(ctx.exception))

    def test_TC08_error_rechazar_revision_ya_procesada(self):
        """TC-08: Error al intentar rechazar una revisión ya procesada"""
        r = revision_rechazada()
        self.repo.obtener_por_id.return_value = r
        with self.assertRaises(Exception) as ctx:
            self.servicio.rechazar("id-001")
        self.assertIn("ya fue procesada", str(ctx.exception))

if __name__ == "__main__":
    unittest.main()
