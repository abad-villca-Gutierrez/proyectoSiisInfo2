# Sistema de Revisión de Código
**Materia:** Sistemas de Información 2 | **Metodología:** TDD + XP

## Integrantes
- Estudiante 1 (US1 — Registrar revisión)
- Estudiante 2 (US2 — Aprobar / Rechazar revisión)

## Estructura del proyecto
```
revision_codigo/
├── modelo/
│   └── revision.py               ← Entidad compartida
├── servicio/
│   ├── registro_revision_servicio.py   ← Lógica US1
│   └── gestor_de_revisiones.py         ← Lógica US2
├── repositorio/
│   └── repositorio_revisiones.py ← Persistencia JSON
├── interfaz/
│   └── app.py                    ← UI Tkinter (ambas US)
├── tests/
│   ├── test_us1.py               ← Tests US1
│   └── test_us2.py               ← Tests US2
├── main.py                       ← Punto de entrada
└── revisiones.json               ← Se crea automáticamente
```

## Cómo ejecutar

### Iniciar la aplicación
```bash
python main.py
```

### Correr los tests
```bash
# Todos los tests
python -m pytest tests/ -v

# Solo US1
python -m pytest tests/test_us1.py -v

# Solo US2
python -m pytest tests/test_us2.py -v
```

## User Stories

### US1 — Registrar revisión de código
> Como desarrollador quiero registrar una revisión de código ingresando un título y una descripción para evaluar y documentar los cambios realizados en el proyecto.

### US2 — Aprobar o rechazar revisión de código
> Como revisor quiero aprobar o rechazar revisiones de código registradas para controlar la calidad de los cambios realizados en el proyecto.

## Flujo del sistema
```
[US1] Formulario → Registrar → Estado: Pendiente
                                      ↓
[US2] Listado    → Aprobar/Rechazar → Estado: Aprobada / Rechazada
```
