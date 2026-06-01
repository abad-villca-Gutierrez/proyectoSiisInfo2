class Revision:
    def __init__(self, id, titulo, descripcion):
        self.id = id
        self.titulo = titulo
        self.descripcion = descripcion
        self.estado = "Pendiente"

    # ── US2: cambios de estado ─────────────────────────────────────────────
    def aprobar(self):
        if self.ya_fue_procesada():
            raise Exception("La revisión ya fue procesada.")
        self.estado = "Aprobada"

    def rechazar(self):
        if self.ya_fue_procesada():
            raise Exception("La revisión ya fue procesada.")
        self.estado = "Rechazada"

    def ya_fue_procesada(self):
        return self.estado != "Pendiente"

    # ── Serialización JSON ─────────────────────────────────────────────────
    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "descripcion": self.descripcion,
            "estado": self.estado,
        }

    @staticmethod
    def from_dict(data):
        r = Revision(data["id"], data["titulo"], data["descripcion"])
        r.estado = data["estado"]
        return r
