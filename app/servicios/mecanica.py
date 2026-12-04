"""Regla de la mecánica Memoria de parejas.

Cada pregunta de una actividad es una pareja (enunciado y respuesta correcta). El tablero de una
actividad contiene todas sus parejas y repite hasta 3 parejas en las que el niño ha fallado.
Las funciones reciben la sesión de base de datos y no dependen de FastAPI.
"""

from sqlmodel import Session, select

from app.modelos import FalloPareja, Pregunta

# Máximo de parejas con fallos que se repiten en el tablero (respuestas del cliente).
MAXIMO_PAREJAS_REPETIDAS = 3


def _registro(sesion: Session, nino_id: int, pregunta_id: int) -> FalloPareja | None:
    consulta = select(FalloPareja).where(
        FalloPareja.nino_id == nino_id, FalloPareja.pregunta_id == pregunta_id
    )
    return sesion.exec(consulta).first()


def fallos_de(sesion: Session, nino_id: int, pregunta_id: int) -> int:
    """Fallos acumulados de la pareja para el niño; 0 si no hay registro."""
    registro = _registro(sesion, nino_id, pregunta_id)
    return registro.fallos if registro else 0


def registrar_fallo(sesion: Session, nino_id: int, pregunta_id: int) -> int:
    """Suma 1 fallo a la pareja y devuelve el nuevo valor."""
    registro = _registro(sesion, nino_id, pregunta_id)
    if registro is None:
        registro = FalloPareja(nino_id=nino_id, pregunta_id=pregunta_id, fallos=0)
    registro.fallos += 1
    sesion.add(registro)
    sesion.commit()
    return registro.fallos


def registrar_acierto_primer_intento(sesion: Session, nino_id: int, pregunta_id: int) -> int:
    """Resta 1 fallo, sin bajar de 0, y devuelve el nuevo valor."""
    registro = _registro(sesion, nino_id, pregunta_id)
    if registro is None:
        return 0
    registro.fallos = max(0, registro.fallos - 1)
    sesion.add(registro)
    sesion.commit()
    return registro.fallos


def seleccionar_parejas(sesion: Session, nino_id: int, actividad_id: int) -> list[int]:
    """Ids de las preguntas del tablero.

    Primero todas las preguntas de la actividad, ordenadas por id. Después se repiten hasta
    3 preguntas con fallos: de la de más fallos a la de menos y, en empate, por id.
    """
    consulta = (
        select(Pregunta.id).where(Pregunta.actividad_id == actividad_id).order_by(Pregunta.id)
    )
    ids = [pregunta_id for pregunta_id in sesion.exec(consulta).all() if pregunta_id is not None]
    con_fallos = [(fallos_de(sesion, nino_id, pregunta_id), pregunta_id) for pregunta_id in ids]
    con_fallos = [(fallos, pregunta_id) for fallos, pregunta_id in con_fallos if fallos > 0]
    con_fallos.sort(key=lambda par: (-par[0], par[1]))
    repetidas = [pregunta_id for _, pregunta_id in con_fallos[:MAXIMO_PAREJAS_REPETIDAS]]
    return ids + repetidas


def al_registrar_intento(sesion: Session, nino_id: int) -> None:
    """Gancho que se llama al guardar un intento. En esta mecánica no hace nada."""
    return None


def progreso(sesion: Session, nino_id: int) -> dict:
    """Parejas del niño con fallos mayores que 0; la clave es el id de la pregunta como texto."""
    consulta = (
        select(FalloPareja)
        .where(FalloPareja.nino_id == nino_id, FalloPareja.fallos > 0)
        .order_by(FalloPareja.pregunta_id)
    )
    return {"fallos": {str(r.pregunta_id): r.fallos for r in sesion.exec(consulta).all()}}
