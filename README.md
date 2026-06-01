# Sistema de Revisión de Código
**Materia:** Sistemas de Información 2 | **Metodología:** TDD + XP

## Integrantes
- Estudiante 1 — US1: Registrar revisión de código
- Estudiante 2 — US2: Aprobar / Rechazar revisión de código

---

## Estructura del proyecto

```
revision_codigo/
├── modelo/
│   └── revision.py                        ← Entidad compartida (US1 + US2)
├── servicio/
│   ├── registro_revision_servicio.py      ← Lógica de negocio US1
│   └── revision_servicio.py               ← Lógica de negocio US2
├── repositorio/
│   └── repositorio_revision.py            ← Persistencia JSON (compartida)
├── interfaz/
│   └── app.py                             ← UI Tkinter (FormularioRevision + FormularioGestionRevision)
├── tests/
│   ├── test_us1.py                        ← 8 tests US1
│   └── test_us2.py                        ← 8 tests US2
├── main.py                                ← Punto de entrada (doble clic)
├── revisiones.json                        ← Se genera automáticamente
└── README.md
```

---

## Cómo ejecutar

### ▶ Iniciar la aplicación
```bash
python main.py
```
> En Windows también puedes hacer **doble clic** en `main.py`

### 🧪 Correr los tests
```bash
# Todos los tests
python -m pytest tests/ -v

# Solo US1
python -m pytest tests/test_us1.py -v

# Solo US2
python -m pytest tests/test_us2.py -v
```

---

## User Stories

### US1 — Registrar revisión de código
> Como **desarrollador** quiero registrar una revisión de código ingresando un título y una descripción para evaluar y documentar los cambios realizados en el proyecto.

| # | Test | Tipo |
|---|------|------|
| TC-01 | Registro exitoso con título y descripción válidos | 🟢 Verde |
| TC-02 | Error al registrar con título vacío | 🔴 Rojo |
| TC-03 | El registro se bloquea mientras el título esté vacío | 🔴 Rojo |
| TC-04 | Error al registrar con descripción vacía | 🔴 Rojo |
| TC-05 | El registro se bloquea mientras la descripción esté vacía | 🔴 Rojo |
| TC-06 | La revisión registrada aparece en el listado | 🟢 Verde |
| TC-07 | Múltiples revisiones se muestran todas en el listado | 🟢 Verde |
| TC-08 | Toda revisión registrada tiene estado "Pendiente" por defecto | 🟢 Verde |

### US2 — Aprobar o rechazar revisión de código
> Como **revisor** quiero aprobar o rechazar revisiones de código registradas para controlar la calidad de los cambios realizados en el proyecto.

| # | Test | Tipo |
|---|------|------|
| TC-01 | Aprobar correctamente una revisión pendiente | 🟢 Verde |
| TC-02 | Rechazar correctamente una revisión pendiente | 🟢 Verde |
| TC-03 | Mostrar estado "Aprobada" en el listado | 🟢 Verde |
| TC-04 | Mostrar estado "Rechazada" en el listado | 🟢 Verde |
| TC-05 | Identificar correctamente una revisión pendiente | 🟢 Verde |
| TC-06 | Identificar correctamente una revisión procesada | 🟢 Verde |
| TC-07 | Error al intentar aprobar una revisión ya procesada | 🔴 Rojo |
| TC-08 | Error al intentar rechazar una revisión ya procesada | 🔴 Rojo |

---

## Flujo del sistema

```
[US1] FormularioRevision → RegistroRevisionServicio → Revision (estado: Pendiente)
                                                              ↓
                                                   RepositorioRevision (JSON)
                                                              ↓
[US2] FormularioGestionRevision → RevisionServicio → Revision.aprobar() / .rechazar()
```

## Tarjetas CRC resumidas

| Clase | Tipo | US |
|---|---|---|
| Revision | Entidad / Modelo | US1 + US2 |
| RegistroRevisionServicio | Negocio | US1 |
| RevisionServicio | Negocio | US2 |
| RepositorioRevision | Persistencia | US1 + US2 |
| FormularioRevision | Interfaz | US1 |
| FormularioGestionRevision | Interfaz | US2 |
