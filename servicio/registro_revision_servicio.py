import uuid
from modelo.revision import Revision

class RegistroRevisionServicio:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def registrar(self, titulo, descripcion):
        if not titulo or not titulo.strip():
            raise ValueError("El título no puede estar vacío.")
        if not descripcion or not descripcion.strip():
            raise ValueError("La descripción no puede estar vacía.")

        revision = Revision(
            id=str(uuid.uuid4()),
            titulo=titulo.strip(),
            descripcion=descripcion.strip()
        )
        # estado = "Pendiente" por defecto en el modelo
        self.repositorio.guardar(revision)
        return revision

    def obtener_todas(self):
        return self.repositorio.obtener_todas()
