# Plataforma lúdica de cursos para niños

## Descripción

Plataforma web lúdica del curso de **Lectura**, con la mecánica **Memoria de parejas**. Está
dirigida a niños, que juegan actividades de comprensión lectora con un tablero de cartas, y a
docentes, que consultan el progreso de cada niño.

- Aprendiz: Eleanyeris del Valle Hernandez Hernandez
- Versión: 1.0.0

En cada actividad, el niño lee una historia y voltea cartas para unir cada pregunta con su
respuesta correcta. Las parejas en las que falla se repiten en la siguiente partida de esa
actividad.

## Funcionalidades

- H1: el docente crea, modifica y elimina actividades (mínimo 5 preguntas con 3 o 4 opciones y una respuesta correcta) después de ingresar con usuario y contraseña.
- H2: al iniciar con la base de datos vacía se carga una clase de ejemplo, 3 actividades de 5 preguntas y 3 niños ficticios.
- H3: el niño escribe el código de su clase, elige su alias y uno de 6 avatares.
- H4: el niño sabe de inmediato si las dos cartas que voltea forman pareja.
- H5: Memoria de parejas: cada actividad es un tablero; cada fallo suma 1 al contador de la pareja, descubrirla al primer intento resta 1 (sin bajar de 0) y la siguiente partida repite hasta 3 parejas con fallos.
- H6: el docente consulta, por niño, los intentos, las actividades completadas y el tiempo de juego, con un buscador por alias.

## Requisitos

- Python 3.11 o superior
- Git
- Una cuenta de GitHub y otra de Render para publicar

## Ejecución local

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
$env:SECRET_KEY = "[clave local de desarrollo]"
$env:DOCENTE_CONTRASENA = "[contraseña del docente]"
uvicorn app.main:app --reload
```

En Linux o macOS, el entorno se crea con `python3 -m venv .venv`, se activa con
`source .venv/bin/activate` y las variables se definen con `export SECRET_KEY="[clave]"`.

La aplicación queda en http://127.0.0.1:8000. El niño entra por `/entrar` (código de la clase de
ejemplo: `LECT26`) y el docente por `/docente/ingreso` con el usuario `docente` y la contraseña
definida en `DOCENTE_CONTRASENA`. La documentación de la API está en `/docs`.

Si el modelo de datos cambia, se elimina la base local `plataforma.db` antes de iniciar de nuevo.

## Pruebas

```bash
python -m pytest -v
ruff check .
```

Las pruebas de `tests/aceptacion` son el contrato del cliente y no se modifican.

## Despliegue

La aplicación se publica en Render con `render.yaml`. El servicio genera `SECRET_KEY`
automáticamente. La contraseña del docente se configura en la pestaña Environment del servicio:

```text
DOCENTE_CONTRASENA=[contraseña del docente]
```

El CI de GitHub Actions ejecuta Ruff, las pruebas y una comprobación de arranque en cada pull
request y en `main`; Render despliega cuando el CI termina en verde.

## Dirección pública

https://plataforma-ludica-j1ux.onrender.com/

## Limitaciones conocidas

- En Render la base de datos es SQLite en un disco temporal. En el plan gratuito ese disco se borra con cada despliegue y cada vez que el servicio se reactiva después de una suspensión por inactividad; con él se pierden los intentos, y el contenido inicial y el docente se crean de nuevo al iniciar.
- `GET /api/actividades` permite consultar el catálogo sin ingresar, pero solo incluye las respuestas correctas para un docente autenticado. `GET /api/actividades/{id}` requiere autenticación docente.
- Los aciertos de cada intento los envía el navegador al terminar; el servidor solo comprueba que sean posibles (no negativos y no mayores que el total).
- La sesión del niño y la del docente comparten la misma cookie del navegador; para usar ambas a la vez se necesitan ventanas distintas (una normal y una privada).
