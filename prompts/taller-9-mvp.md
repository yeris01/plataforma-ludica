# Taller 9: producto mínimo viable
Curso: Lectura. Mecánica: Memoria de parejas.

Nota: este trabajo lo ejecutó Claude Code a partir de la guía del taller 9 y del paquete del taller; no se usó Copilot.
Cada sección conserva el pedido original y el resultado.

## Entrada del niño
**Objetivo:** sesión firmada, `/api/clases/{codigo}/ninos`, `/api/ingreso`, `/api/yo`, `/api/salida` y las páginas `/entrar`.
**Herramienta y modelo:** Claude Code con el modelo Claude Sonnet 5.5.
**Prompt:**
```text
Hazme ese proyecto (guía del taller 9, actividad 1: entrada del niño con SessionMiddleware, itsdangerous y 6 avatares).
```
**Resultado:** las 10 pruebas de `test_ingreso_nino.py` pasan. Lección: el código de la clase se normaliza a mayúsculas.

## Pantalla de juego
**Objetivo:** API de `jugar`, `respuestas` e `intentos`, con la revisión en el servidor y la fecha de Colombia.
**Herramienta y modelo:** Claude Code con el modelo Claude Sonnet 5.5.
**Prompt:**
```text
Actividad 2 de la guía: pantalla de juego, retroalimentación inmediata y registro del intento.
```
**Resultado:** las 15 pruebas de `test_juego.py` pasan. Lección: la fecha usa `sa_column=Column(DateTime)`; una prueba antigua de `tests/test_modelos.py` usaba hora con zona y se ajustó.

## Regla de la mecánica
**Objetivo:** `app/servicios/mecanica.py`, modelo `FalloPareja`, endpoints del tablero y `/api/memoria/resultado`, y tablero de cartas en `juego.js`.
**Herramienta y modelo:** Claude Code con el modelo Claude Sonnet 5.5.
**Prompt:**
```text
Actividad 3 de la guía con contrato-memoria.md y la aclaración del cliente (cada actividad es un tablero).
```
**Resultado:** las 7 pruebas de `test_mecanica_memoria.py` pasan. Se probó el tablero en un navegador real.

## Acceso del docente
**Objetivo:** hash PBKDF2, docente inicial desde `DOCENTE_CONTRASENA` y protección de POST, PUT y DELETE de actividades.
**Herramienta y modelo:** Claude Code con el modelo Claude Sonnet 5.5.
**Prompt:**
```text
Actividad 4 de la guía: acceso del docente con contraseña en hash y secretos en variables de entorno.
```
**Resultado:** las pruebas de `test_docente.py` y la nueva `test_actividades.py` pasan. Sin contraseñas en el código.

## Reporte de progreso
**Objetivo:** `GET /api/reporte`, filtro por alias y página `/docente/reporte`.
**Herramienta y modelo:** Claude Code con el modelo Claude Sonnet 5.5.
**Prompt:**
```text
Actividad 5 de la guía: reporte de intentos, actividades completadas y tiempo de juego por niño.
```
**Resultado:** las 5 pruebas de `test_reporte.py` pasan; el tiempo se convierte a minutos solo en la página.

## Versión 1.0
**Objetivo:** README de ocho secciones, `VERSION = "1.0.0"`, STATE.md, AGENTS.md y spec.md alineada con la aclaración del cliente.
**Herramienta y modelo:** Claude Code con el modelo Claude Sonnet 5.5.
**Prompt:**
```text
Actividad 6 de la guía: documentar el producto y marcar la versión 1.0.
```
**Resultado:** documentación actualizada; falta que el desarrollador haga el recorrido en Render y la etiqueta v1.0.
