# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

MVP completo, versión 1.0.0 (curso Lectura, mecánica Memoria de parejas). Funcionan la entrada
del niño con sesión firmada, el tablero de juego, la regla de la mecánica en
`app/servicios/mecanica.py`, el acceso del docente con contraseña en hash y el reporte de
progreso. Todas las pruebas de `tests/aceptacion` y Ruff pasan en el equipo local. Aplicación
publicada en https://plataforma-ludica-j1ux.onrender.com/ (el recorrido de aceptación en Render
lo hace el desarrollador). La URL responde, pero `/api/version` informa `0.1.0`, no la versión
local `1.0.0`; esta copia no contiene metadatos Git para publicar la actualización.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-10 | Usar FastAPI para la aplicación web | Es el stack definido para el proyecto |
| 2026-11-10 | Exponer GET /api/version con la versión de app/proyecto.py | Permite consultar la versión desplegada |
| 2026-12-03 | La revisión de las respuestas y la selección de parejas se hacen en el servidor | El navegador está en manos del usuario y no se debe poder manipular |
| 2026-12-03 | Contraseñas con PBKDF2-SHA256, 600 000 iteraciones y sal aleatoria; el docente inicial sale de DOCENTE_CONTRASENA | Nunca se guarda ni escribe una contraseña en claro |
| 2026-12-03 | Fechas de los intentos en hora de Colombia, sin zona horaria, con `sa_column=Column(DateTime)` | Render usa UTC y SQLModel rechaza fechas sin zona en otras columnas |
| 2026-12-03 | Cada actividad es un tablero y se repiten hasta 3 parejas con fallos (aclaración del cliente) | Permite registrar el intento de la actividad para el reporte |
| 2026-12-03 | El service worker no guarda en copia local `/api/` ni `/docente` | Evita conservar sesiones y datos del reporte en el navegador |

## Siguiente paso

Publicar la versión local `1.0.0` desde un clon Git con remoto configurado, hacer el recorrido de
aceptación en Render y marcar la etiqueta `v1.0`. Como extra, mostrar la mecánica en el reporte
del docente o exportar el reporte a CSV.
