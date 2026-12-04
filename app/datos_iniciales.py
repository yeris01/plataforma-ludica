"""Carga de contenido inicial para el curso de Lectura."""

import os

from sqlmodel import Session, select

from app.modelos import Actividad, Clase, Nino, Pregunta
from app.servicios import docentes as servicio_docentes

USUARIO_DOCENTE_INICIAL = "docente"


def crear_docente_inicial(sesion: Session) -> None:
    """Crea el docente inicial con la contraseña de DOCENTE_CONTRASENA, si no hay ningún docente.

    La contraseña solo se lee de la variable de entorno: no está en el código ni se muestra.
    Si la variable no existe, no se crea ningún docente.
    """
    contrasena = os.getenv("DOCENTE_CONTRASENA")
    if not contrasena or servicio_docentes.hay_docentes(sesion):
        return
    servicio_docentes.crear_docente(sesion, USUARIO_DOCENTE_INICIAL, contrasena)


def cargar_datos_iniciales(sesion: Session) -> None:
    """Inserta el contenido de ejemplo solo si todavía no existe una clase."""
    if sesion.exec(select(Clase)).first() is not None:
        return

    clase = Clase(nombre="Aula de Lectura", codigo="LECT26")
    sesion.add(clase)
    sesion.flush()
    if clase.id is None:
        raise RuntimeError("No se pudo asignar un ID a la clase inicial.")

    sesion.add_all(
        [
            Nino(alias="Tortuga", avatar="tortuga", clase_id=clase.id),
            Nino(alias="Colibrí", avatar="colibri", clase_id=clase.id),
            Nino(alias="Delfín", avatar="delfin", clase_id=clase.id),
        ]
    )

    contenido = [
        {
            "titulo": "La cometa de Tula",
            "descripcion": (
                "Una mañana ventosa, Tula, una tortuga, encontró una cometa roja atrapada "
                "en un arbusto. Pidió ayuda a Colibrí, quien sostuvo una rama mientras "
                "Tula desenredaba el hilo. Caminaron hasta una colina y esperaron a que "
                "el viento soplara suavemente. La cometa subió y, al volver al bosque, "
                "guardaron el hilo y la cometa en una caja."
            ),
            "preguntas": [
                (
                    "¿De qué color era la cometa?",
                    ["Roja", "Verde", "Azul"],
                    "Roja",
                ),
                (
                    "¿Dónde estaba atrapada la cometa?",
                    ["En un arbusto", "En una cueva", "En el río"],
                    "En un arbusto",
                ),
                (
                    "¿Quién ayudó a Tula?",
                    ["Colibrí", "Rana", "Garza"],
                    "Colibrí",
                ),
                (
                    "¿A dónde caminaron para soltar la cometa?",
                    ["A una colina", "A una playa", "A una biblioteca"],
                    "A una colina",
                ),
                (
                    "¿Por qué esperaron antes de soltarla?",
                    [
                        "Para que el viento soplara suavemente",
                        "Para que empezara a llover",
                        "Para que oscureciera",
                    ],
                    "Para que el viento soplara suavemente",
                ),
            ],
        },
        {
            "titulo": "El libro de Búho",
            "descripcion": (
                "Después de una lluvia fuerte, Búho encontró un libro mojado junto al "
                "sendero. Lo llevó a la biblioteca del bosque y pidió ayuda a Rana. "
                "Juntos pusieron papel limpio entre sus páginas y dejaron el libro sobre "
                "una mesa cerca de una ventana, lejos del sol directo. Al día siguiente "
                "estaba seco. Búho leyó una historia sobre las estrellas y sus amigos "
                "acordaron cuidar los libros."
            ),
            "preguntas": [
                (
                    "¿Dónde encontró Búho el libro?",
                    ["Junto al sendero", "En la cima de una montaña", "Bajo el agua"],
                    "Junto al sendero",
                ),
                (
                    "¿Quién ayudó a Búho?",
                    ["Rana", "Jaguar", "Nutria"],
                    "Rana",
                ),
                (
                    "¿Qué pusieron entre las páginas?",
                    ["Papel limpio", "Arena", "Piedras"],
                    "Papel limpio",
                ),
                (
                    "¿Dónde dejaron el libro para que se secara?",
                    [
                        "En una mesa cerca de una ventana",
                        "Dentro del río",
                        "Bajo el sol directo",
                    ],
                    "En una mesa cerca de una ventana",
                ),
                (
                    "¿Sobre qué trataba la historia que leyó Búho?",
                    ["Sobre las estrellas", "Sobre los volcanes", "Sobre los barcos"],
                    "Sobre las estrellas",
                ),
            ],
        },
        {
            "titulo": "La orilla limpia",
            "descripcion": (
                "Después de una tormenta, el río del bosque quedó cubierto de hojas y "
                "ramas. Nutria escribió una nota para invitar a sus amigos a limpiar la "
                "orilla. Castor juntó las ramas, Garza recogió las hojas y Tortuga puso "
                "los residuos en una cesta. Cuando terminaron, el agua corrió con más "
                "claridad. Los amigos dejaron un letrero que decía: «No arrojar basura "
                "al río»."
            ),
            "preguntas": [
                (
                    "¿Cuándo quedó el río cubierto de hojas y ramas?",
                    ["Después de una tormenta", "Antes del amanecer", "Durante una sequía"],
                    "Después de una tormenta",
                ),
                (
                    "¿Quién invitó a sus amigos a limpiar?",
                    ["Nutria", "Búho", "Colibrí"],
                    "Nutria",
                ),
                (
                    "¿Quién juntó las ramas?",
                    ["Castor", "Tortuga", "Garza"],
                    "Castor",
                ),
                (
                    "¿Dónde puso Tortuga los residuos?",
                    ["En una cesta", "En el río", "En una cueva"],
                    "En una cesta",
                ),
                (
                    "¿Qué decía el letrero?",
                    [
                        "No arrojar basura al río",
                        "Pescar junto a la orilla",
                        "Nadar durante la tormenta",
                    ],
                    "No arrojar basura al río",
                ),
            ],
        },
    ]

    for orden, datos in enumerate(contenido, start=1):
        actividad = Actividad(
            titulo=datos["titulo"],
            descripcion=datos["descripcion"],
            orden=orden,
        )
        sesion.add(actividad)
        sesion.flush()
        if actividad.id is None:
            raise RuntimeError(f"No se pudo asignar un ID a {actividad.titulo}.")
        sesion.add_all(
            [
                Pregunta(
                    enunciado=enunciado,
                    opciones=opciones,
                    respuesta_correcta=respuesta_correcta,
                    actividad_id=actividad.id,
                )
                for enunciado, opciones, respuesta_correcta in datos["preguntas"]
            ]
        )

    sesion.commit()
