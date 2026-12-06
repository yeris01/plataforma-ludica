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

- Antes de ejecutar Git o iniciar la aplicación, confirma que estás en la raíz del clon correcto; una carpeta extraída o un servidor antiguo puede causar errores de Git o respuestas 404.
- Para las fechas de los intentos, usa `sa_column=Column(DateTime)` y `ahora_colombia()` para guardar la hora de Colombia sin zona horaria; mantén consistente ese formato entre el modelo y sus pruebas.
- Trata `tests/aceptacion/` como el contrato del cliente y no modifiques esas pruebas. Si una prueba preexistente de `tests/` entra en conflicto con el contrato actualizado, documenta el motivo y ajusta únicamente el caso afectado.
- Declara los parámetros de formularios con `Annotated[str, Form()]` para evitar el aviso B008 de Ruff.
- Mantén la lógica de Memoria de parejas en `app/servicios/mecanica.py`; las rutas deben delegar las reglas de negocio al servicio.
