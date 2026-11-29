# Taller 8: Actividades

## Especificación

### Objetivo

Redactar en `specs/spec.md` la especificación del MVP de la plataforma, respetando la estructura existente y las respuestas del cliente.

### Herramienta y modelo

Copilot SDK en VS Code. El modelo no quedó indicado.

### Prompt

```text
Actúa como analista de requisitos de software.

Redacta en specs/spec.md la especificación del MVP de la plataforma, con la estructura que ya tiene ese archivo.

Lee AGENTS.md, specs/encargo.md, specs/ficha-mecanica.md, specs/dudas-encargo.md y specs/respuestas-cliente.md. Cuando una respuesta del cliente contradiga un supuesto de dudas-encargo.md, prevalece la respuesta del cliente.

Incluye exactamente estas seis historias de usuario:
H1. El docente gestiona las actividades del curso.
H2. La plataforma inicia con contenido del curso.
H3. El niño entra con el código de la clase, su alias y un avatar.
H4. El niño resuelve una actividad y sabe de inmediato si acertó.
H5. La plataforma aplica la regla de la mecánica.
H6. El docente consulta el progreso de cada niño.

Cada historia debe tener al menos dos criterios Dado/Cuando/Entonces, con los valores exactos de specs/respuestas-cliente.md. Todas las actividades son preguntas con 3 o 4 opciones y una respuesta correcta; los demás tipos de actividad del encargo van en Fuera de alcance. Las dudas que no responde el cliente van en Dudas abiertas, con el supuesto de dudas-encargo.md. No agregues funcionalidades que no estén en los documentos. En la tabla de Dudas abiertas, renombra la columna Respuesta del cliente como Supuesto.

Antes de escribir, muestra la lista de historias con sus criterios resumidos en una línea cada uno y espera mi aprobación.

El criterio de éxito es que las seis historias tengan al menos dos criterios cada una y ningún criterio use términos vagos como rápido, fácil o adecuado. La mecánica propia es Memoria de parejas: cada pregunta forma pareja con su respuesta correcta; el tablero tiene 6 parejas (12 cartas); los fallos se cuentan por niño y pareja, y la siguiente partida usa las 6 parejas con más fallos, resolviendo empates por orden de creación.
```

### Resultado

Se presentó un plan provisional con seis historias y sus criterios, que fue aprobado. Se actualizó `specs/spec.md` con seis historias y 14 criterios de aceptación.

No estaban disponibles `specs/encargo.md`, `specs/ficha-mecanica.md` ni `specs/dudas-encargo.md`; por ello, el alcance concreto de H1, los tipos de actividad excluidos y los supuestos de dudas abiertas quedaron señalados como pendientes de confirmar. La revisión de la especificación no se puede dar por terminada hasta contrastarla con esos documentos.

## Modelo de datos (Lectura)

### Objetivo

Crear los modelos SQLModel del MVP, la conexión configurable a la base de datos y su inicialización durante el ciclo de vida de FastAPI.

### Herramienta y modelo

Copilot SDK en VS Code. El modelo no quedó indicado.

### Prompt

```text
Prompt que Utilicé — Actividad 2: Modelo de Datos (Lectura)

## Rol
Actúa como desarrollador backend con experiencia en FastAPI y SQLModel.

## Objetivo
Crear el modelo de datos del MVP y la conexión con la base de datos:

1. En app/modelos/__init__.py, los modelos de tabla Clase, Nino, Actividad, Pregunta e Intento, con los campos del contrato.
2. En app/db.py, la variable motor, la función crear_tablas() y la dependencia obtener_sesion(), que entrega una sesión por petición.
3. En app/main.py, un ciclo de vida (lifespan) que llame a crear_tablas() al iniciar la aplicación.
4. En specs/plan.md, el diagrama entidad-relación en Mermaid, dentro de la sección Modelo de datos.

## Contexto
Lee AGENTS.md, specs/spec.md, specs/plan.md y app/main.py.

Contrato de datos:
- Clase: id, nombre, codigo (texto de 6 caracteres, único).
- Nino: id, alias, avatar, clase_id (clave foránea a Clase).
- Actividad: id, titulo, descripcion (texto opcional, vacío por defecto), orden (entero).
- Pregunta: id, enunciado, opciones (lista de textos), respuesta_correcta, actividad_id (clave foránea a Actividad).
- Intento: id, nino_id, actividad_id, aciertos, total, duracion_segundos, fecha (fecha y hora).

## Restricciones
- Usa exactamente los nombres de clases y campos del contrato.
- Guarda opciones en una columna JSON.
- La URL de la base de datos se lee de la variable de entorno DATABASE_URL, con el valor por defecto sqlite:///./plataforma.db.
- No agregues dependencias: sqlmodel ya está en requirements.txt.
- No crees endpoints ni modifiques las pruebas.

## Formato de salida
Antes de escribir código, muestra el plan con las rutas completas de los archivos y espera mi aprobación.

## Ejemplo
Pregunta(enunciado="¿Cuál es la enseñanza principal del cuento «La tortuga y la liebre»?", opciones=["La constancia vence al exceso de confianza", "Correr rápido siempre gana", "Dormir en medio de una carrera"], respuesta_correcta="La constancia vence al exceso de confianza", actividad_id=1)

## Criterio de éxito
python -m pytest -v pasa todas las pruebas existentes, ruff check . no reporta errores y el comando python -c "import app.main" termina sin errores. No dejes ningún servidor en ejecución. Si después de 3 intentos no se cumple, detente y explica el problema.
```

### Resultado

Se presentó el plan con las rutas completas y se esperó la aprobación antes de modificar código. Se definieron las cinco entidades en `app/modelos/__init__.py`, se creó `app/db.py` con `DATABASE_URL`, `motor`, `crear_tablas()` y `obtener_sesion()`, y se configuró el `lifespan` de `app/main.py`. El diagrama ER de `specs/plan.md` ya reflejaba el contrato.

No se crearon endpoints ni se editaron pruebas durante esta solicitud. La suite pasó con Python 3.12 (10 pruebas), Ruff pasó y `import app.main` terminó correctamente. También se comprobó el inicio con una base SQLite en memoria; no quedó ningún servidor activo. El `python` predeterminado del entorno apunta a Python 3.14, donde falta FastAPI, por lo que las verificaciones se ejecutaron con `py -3.12`.
