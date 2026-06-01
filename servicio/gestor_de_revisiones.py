class GestorDeRevisiones:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def aprobar(self, id_revision, revisor):
        revision = self.repositorio.obtener_por_id(id_revision)
        if revision is None:
            raise Exception("Revisión no encontrada.")
        revision.aprobar(revisor)
        self.repositorio.guardar(revision)
        return revision

    def rechazar(self, id_revision, revisor):
        revision = self.repositorio.obtener_por_id(id_revision)
        if revision is None:
            raise Exception("Revisión no encontrada.")
        revision.rechazar(revisor)
        self.repositorio.guardar(revision)
        return revision

    def obtener_todas(self):
        return self.repositorio.obtener_todas()
