# AGENTS.md

Contexto del proyecto para los agentes de IA. Léalo antes de cualquier cambio.

## Proyecto

Plataforma web lúdica de cursos para niños. Curso: (Lectura). Mecánica: (Memoria de parejas).
Roles: docente y niño. El niño entra con código de clase y avatar, sin correo.

## Stack

- Python 3.11 o superior, FastAPI, plantillas Jinja2
- SQLModel con SQLite en desarrollo y PostgreSQL al publicar
- pytest con TestClient, Ruff
- GitHub Actions para el CI y Render para el despliegue

## Comandos

- Instalar: `pip install -r requirements-dev.txt`
- Ejecutar: `uvicorn app.main:app --reload`
- Pruebas: `pytest -v`
- Estilo: `ruff check .`

## Estructura

- `app/rutas/`: reciben la petición y llaman a los servicios; sin regla de negocio
- `app/servicios/`: regla de negocio, con pruebas propias
- `app/modelos/`: tablas de SQLModel
- `app/templates/` y `app/static/`: interfaz y PWA
- `tests/`: pruebas; `tests/aceptacion/`: criterios de la especificación

## Convenciones

- Nombres en español, claros y completos.
- Cambios pequeños, una tarea por rama y prueba antes del código.

## Qué no hacer

- No escribir claves ni contraseñas en el código: se leen de variables de entorno.
- No instalar dependencias sin verificar que existen en pypi.org.
- No modificar ni borrar pruebas para que pasen.
- No usar datos personales reales.

## Lecciones aprendidas

Cada vez que el agente se equivoque, escriba aquí la regla que evita repetir el error.
 taller-8/actividades
- Antes de ejecutar Git o iniciar la aplicación, confirma que estás en la raíz del clon correcto; una carpeta extraída o un servidor antiguo puede causar errores de Git o respuestas 404.

- Antes de ejecutar Git o iniciar la aplicación, confirma que estás en la raíz del clon correcto; una carpeta extraída o un servidor antiguo puede causar errores de Git o respuestas 404.
 main
## Lecciones aprendidas

Cada vez que el agente se equivoque, escriba aquí la regla que evita repetir el error.
- Antes de ejecutar Git o iniciar la aplicación, confirma que estás en la raíz del clon correcto; una carpeta extraída o un servidor antiguo puede causar errores de Git o respuestas 404.
- Los campos `datetime` se declaran con `sa_column=Column(DateTime)` y se guardan en hora de Colombia (`ahora_colombia()`), porque SQLModel rechaza fechas sin zona horaria en otras columnas.
- Las pruebas de `tests/aceptacion` no se modifican; cuando una prueba antigua de `tests/` choca con el contrato nuevo (por ejemplo, fechas con zona horaria), se deja constancia y se ajusta solo ese caso.
- Los campos de formulario se reciben con `Annotated[str, Form()]` para evitar el aviso B008 de Ruff.
- El registro de los hooks de la mecánica (`al_registrar_intento`, `progreso`) vive solo en `app/servicios/mecanica.py`; las rutas no contienen la regla.
