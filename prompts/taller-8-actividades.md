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
