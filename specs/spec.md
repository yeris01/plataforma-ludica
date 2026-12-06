# Especificación

## Contexto

Plataforma web lúdica para el curso de Lectura, dirigida a docentes y niños. El niño entra con un código de clase y un avatar, sin correo. La mecánica del curso es Memoria de parejas.

## Historias de usuario

### H1. El docente gestiona las actividades del curso.

Como docente, quiero gestionar las actividades del curso, para mantener disponible su contenido para los niños.

**Criterios de aceptación**

- Dado que una actividad contiene preguntas, cuando se define su contenido, entonces incluye un mínimo de 5 preguntas.
- Dado que una pregunta pertenece a una actividad, cuando se define, entonces tiene un enunciado, de 3 a 4 opciones y una sola respuesta correcta.

### H2. La plataforma inicia con contenido del curso.

Como docente, quiero que la plataforma inicie con contenido del curso, para disponer de una clase y actividades de ejemplo.

**Criterios de aceptación**

- Dado que la base de datos está vacía, cuando inicia la aplicación, entonces carga una clase de ejemplo, 3 actividades con 5 preguntas cada una y 3 niños ficticios.
- Dado que la base de datos no está vacía, cuando inicia la aplicación, entonces no carga ese contenido inicial.

### H3. El niño entra con el código de la clase, su alias y un avatar.

Como niño, quiero entrar con el código de mi clase, mi alias y un avatar, para acceder a las actividades de esa clase.

**Criterios de aceptación**

- Dado que el niño escribe el código de una clase, cuando elige su alias, entonces puede elegirlo de la lista de niños de esa clase.
- Dado que el niño elige un avatar, cuando se guarda su selección, entonces el campo `avatar` contiene uno de estos valores: colibri, tortuga, delfin, jaguar, buho o rana.

### H4. El niño resuelve una actividad y sabe de inmediato si acertó.

Como niño, quiero resolver una actividad y saber de inmediato si acerté, para conocer el resultado de cada pareja que intento formar.

**Criterios de aceptación**

- Dado que el niño revela el enunciado y su carta de respuesta correcta, cuando se comprueba la pareja, entonces la plataforma indica que acertó.
- Dado que el niño revela dos cartas que no forman pareja, cuando se comprueba la combinación, entonces la plataforma indica que no acertó.

### H5. La plataforma aplica la regla de la mecánica.

Como niño, quiero jugar con la mecánica de Memoria de parejas, para encontrar las parejas de enunciado y respuesta.

**Criterios de aceptación**

- Dado que inicia el tablero, cuando se muestran sus cartas, entonces el tablero de la actividad contiene una pareja por pregunta (5 parejas, 10 cartas, con el contenido inicial), cada una formada por el enunciado de la pregunta y su respuesta correcta.
- Dado que se intenta descubrir una pareja, cuando se voltea una de sus cartas sin formar la pareja, entonces suma 1 fallo para ese niño; cuando la descubre al primer intento, resta 1 fallo sin bajar de 0.
- Dado que comienza la siguiente partida, cuando se seleccionan las parejas, entonces el tablero repite hasta 3 parejas con fallos, las de más fallos y, en caso de empate, las que se crearon primero; una pareja sin fallos no se repite.

### H6. El docente consulta el progreso de cada niño.

Como docente, quiero consultar el progreso de cada niño, para conocer sus resultados y tiempo de juego.

**Criterios de aceptación**

- Dado que un niño termina una actividad completa, cuando se registra el intento, entonces guarda los aciertos, el total de preguntas, la duración en segundos y la fecha.
- Dado que el docente consulta las métricas, cuando se calcula el tiempo de juego, entonces se suman las duraciones de los intentos y las actividades completadas se cuentan sin repetir.
- Dado que se calcula el porcentaje de aciertos de un intento, cuando se divide el número de aciertos por el total de preguntas y se multiplica por 100, entonces el resultado es ese porcentaje.

## Requisitos funcionales

| Código | Requisito | Historia |
| --- | --- | --- |
| RF1 | Cada actividad contiene un mínimo de 5 preguntas; cada pregunta tiene enunciado, de 3 a 4 opciones y una sola respuesta correcta. | H1 |
| RF2 | Si la base de datos está vacía, al iniciar se carga una clase de ejemplo, 3 actividades de 5 preguntas cada una y 3 niños ficticios; si no está vacía, no se carga ese contenido inicial. | H2 |
| RF3 | El niño escribe el código de clase, elige un alias de la lista de niños de esa clase y elige uno de los 6 avatares definidos. El valor del avatar se guarda como `colibri`, `tortuga`, `delfin`, `jaguar`, `buho` o `rana`. | H3 |
| RF4 | La plataforma indica inmediatamente si las dos cartas reveladas forman una pareja correcta. | H4 |
| RF5 | Cada pregunta forma una pareja con su respuesta correcta; cada actividad es un tablero con una pareja por pregunta (5 parejas, 10 cartas, con el contenido inicial). | H5 |
| RF6 | Por niño y pareja, cada carta volteada sin formar pareja suma 1 fallo. Descubrir la pareja al primer intento resta 1 fallo, sin bajar de 0. La siguiente partida de la actividad repite hasta 3 parejas con fallos, las de más fallos primero; los empates se resuelven por orden de creación. Al terminar el tablero se registra el intento: aciertos son las parejas descubiertas al primer intento y total es el número de parejas del tablero. | H5 |
| RF7 | Al terminar una actividad completa se registra un intento con aciertos, total de preguntas, duración en segundos y fecha. El porcentaje de aciertos es aciertos dividido por el total de preguntas y multiplicado por 100. El tiempo de juego suma la duración de los intentos y las actividades completadas se cuentan sin repetir. | H6 |

## Requisitos no funcionales

| Código | Requisito | Cómo se verifica |
| --- | --- | --- |
| — | No especificados en las fuentes disponibles. | Pendiente de revisar los documentos de contexto faltantes. |

## Casos límite

- Si la base de datos no está vacía, no se carga el contenido inicial.
- El contador de fallos de una pareja no puede bajar de 0.
- Si varias parejas tienen el mismo número de fallos, se prioriza el orden en que se crearon.

## Fuera de alcance

- Cualquier tipo de actividad distinto de un grupo de preguntas con enunciado, de 3 a 4 opciones y una respuesta correcta. Los tipos concretos enumerados en `specs/encargo.md` no están disponibles en las fuentes consultadas.

## Criterios de terminado

- Están incluidas exactamente las seis historias H1–H6.
- Cada historia tiene al menos dos criterios de aceptación en formato Dado/Cuando/Entonces con resultados observables.
- Los requisitos funcionales se trazan a una historia y respetan las respuestas del cliente disponibles.
- Los tipos de actividad fuera de alcance y las dudas pendientes están identificados sin añadir funcionalidades no especificadas.

## Dudas abiertas

| Duda | Supuesto |
| --- | --- |
| ¿Qué operaciones concretas del docente comprende “gestionar las actividades”? | No disponible: falta consultar `specs/encargo.md` y el supuesto correspondiente en `specs/dudas-encargo.md`. |
| ¿Cómo se forma un tablero cuando una actividad tiene 5 preguntas? | Resuelta por la aclaración del cliente (taller 9): cada actividad es un tablero de una pareja por pregunta y se repiten hasta 3 parejas con fallos. |
| ¿Qué otros tipos de actividad del encargo deben excluirse? | No disponible: falta consultar `specs/encargo.md`. |
