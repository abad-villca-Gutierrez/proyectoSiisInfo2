class RevisionServicio:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def aprobar(self, id_revision):
        revision = self.repositorio.obtener_por_id(id_revision)
        if revision is None:
            raise Exception("Revisión no encontrada.")
        revision.aprobar()          # la entidad valida el doble procesamiento
        self.repositorio.guardar(revision)
        return revision

    def rechazar(self, id_revision):
        revision = self.repositorio.obtener_por_id(id_revision)
        if revision is None:
            raise Exception("Revisión no encontrada.")
        revision.rechazar()
        self.repositorio.guardar(revision)
        return revision

    def obtener_todas(self):
        return self.repositorio.obtener_todas()
