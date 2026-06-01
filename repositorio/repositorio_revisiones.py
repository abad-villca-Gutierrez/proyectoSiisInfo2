import json
import os
from modelo.revision import Revision

ARCHIVO = "revisiones.json"

class RepositorioRevisiones:
    def guardar(self, revision):
        revisiones = self._cargar_todas()
        revisiones = [r for r in revisiones if r.id != revision.id]
        revisiones.append(revision)
        self._escribir(revisiones)

    def obtener_todas(self):
        return self._cargar_todas()

    def obtener_por_id(self, id):
        for r in self._cargar_todas():
            if r.id == id:
                return r
        return None

    def _cargar_todas(self):
        if not os.path.exists(ARCHIVO):
            return []
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            datos = json.load(f)
        return [Revision.from_dict(d) for d in datos]

    def _escribir(self, revisiones):
        with open(ARCHIVO, "w", encoding="utf-8") as f:
            json.dump([r.to_dict() for r in revisiones], f, ensure_ascii=False, indent=2)
