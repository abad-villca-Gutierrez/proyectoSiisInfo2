class Revision:
    def __init__(self, id, titulo, descripcion):
        self.id = id
        self.titulo = titulo
        self.descripcion = descripcion
        self.estado = "Pendiente"
        self.revisor = None

    def puede_procesarse(self):
        return self.estado == "Pendiente"

    def aprobar(self, revisor):
        if not self.puede_procesarse():
            raise Exception("La revisión ya fue procesada.")
        self.estado = "Aprobada"
        self.revisor = revisor

    def rechazar(self, revisor):
        if not self.puede_procesarse():
            raise Exception("La revisión ya fue procesada.")
        self.estado = "Rechazada"
        self.revisor = revisor

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "descripcion": self.descripcion,
            "estado": self.estado,
            "revisor": self.revisor
        }

    @staticmethod
    def from_dict(data):
        r = Revision(data["id"], data["titulo"], data["descripcion"])
        r.estado = data["estado"]
        r.revisor = data.get("revisor")
        return r
