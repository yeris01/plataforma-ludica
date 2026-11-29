# Plan técnico

## Arquitectura

La aplicación usa FastAPI y separa responsabilidades en estas capas:

- `app/rutas/`: endpoints de la API y páginas HTML.
- `app/servicios/`: lógica de aplicación.
- `app/modelos/`: entidades persistentes definidas con SQLModel.
- `app/templates/` y `app/static/`: interfaz web y recursos de la PWA.
- `app/db.py`: motor, sesiones y creación de tablas.

Al iniciar FastAPI, el `lifespan` de `app/main.py` llama a `crear_tablas()`.
La conexión se configura con `DATABASE_URL`; si no está definida, usa
`sqlite:///./plataforma.db`.

El curso del proyecto es **Lectura** y su mecánica es **Memoria de parejas**.

## Modelo de datos

El esquema contiene las cinco entidades del contrato. Cada pregunta forma una
pareja entre su enunciado y la respuesta correcta; el tablero de la mecánica
presenta 6 parejas (12 cartas).

```mermaid
erDiagram
    CLASE ||--o{ NINO : tiene
    ACTIVIDAD ||--o{ PREGUNTA : contiene
    NINO ||--o{ INTENTO : realiza
    ACTIVIDAD ||--o{ INTENTO : registra

    CLASE {
        int id PK
        string nombre
        string codigo UK
    }
    NINO {
        int id PK
        string alias
        string avatar
        int clase_id FK
    }
    ACTIVIDAD {
        int id PK
        string titulo
        string descripcion
        int orden
    }
    PREGUNTA {
        int id PK
        string enunciado
        json opciones
        string respuesta_correcta
        int actividad_id FK
    }
    INTENTO {
        int id PK
        int nino_id FK
        int actividad_id FK
        int aciertos
        int total
        int duracion_segundos
        datetime fecha "Fecha y hora en UTC"
    }
```

`CLASE.codigo` tiene 6 caracteres y es único. `NINO.clase_id` referencia a
`CLASE`; cada pregunta y cada intento pertenecen a una actividad. `INTENTO`
también referencia al niño que lo realizó.

`ACTIVIDAD.descripcion` es opcional y vacía por defecto; `ACTIVIDAD.orden` es
un entero desde 1. `PREGUNTA.opciones` es una lista de textos almacenada en una
columna JSON. `INTENTO.fecha` guarda fecha y hora en UTC.

El contrato persistente actual se limita a estas cinco entidades; no define
una tabla para guardar el contador de fallos por niño y pareja.

## Contrato de API

| Método | Ruta | Descripción | Respuesta |
| --- | --- | --- | --- |
| GET | /salud | Estado del servicio | `{"estado":"ok"}` |
| GET | /api/version | Versión de la aplicación | `{"version":"0.1.0"}` |
| GET | /api/proyecto | Datos del proyecto: aprendiz, curso, mecánica y versión | Objeto JSON |

La página de inicio está disponible en `GET /`; `GET /sw.js` sirve el service
worker de la PWA. FastAPI publica la documentación interactiva en `/docs`.

## Decisiones

- Usar SQLModel para definir las tablas del contrato.
- Leer la URL de conexión de `DATABASE_URL`, con SQLite local como valor por
  defecto.
- Crear las tablas registradas al iniciar la aplicación.
- Registrar cada decisión importante como ADR en `specs/adr/`.
