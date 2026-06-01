import json
import os
from modelo.revision import Revision

ARCHIVO = "revisiones.json"

class RepositorioRevision:
    def guardar(self, revision):
        todas = self._cargar()
        todas = [r for r in todas if r.id != revision.id]
        todas.append(revision)
        self._escribir(todas)

    def obtener_todas(self):
        return self._cargar()

    def obtener_por_id(self, id):
        for r in self._cargar():
            if r.id == id:
                return r
        return None

    def _cargar(self):
        if not os.path.exists(ARCHIVO):
            return []
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return [Revision.from_dict(d) for d in json.load(f)]

    def _escribir(self, revisiones):
        with open(ARCHIVO, "w", encoding="utf-8") as f:
            json.dump([r.to_dict() for r in revisiones], f, ensure_ascii=False, indent=2)
