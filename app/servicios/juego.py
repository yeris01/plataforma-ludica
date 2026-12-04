"""Lógica del juego: preguntas, revisión de respuestas e intentos."""

from sqlmodel import Session, select

from app.modelos import Actividad, Intento, Pregunta
from app.servicios import actividades as servicio_actividades


def preparar_actividad(
    sesion: Session, actividad_id: int
) -> tuple[Actividad, list[dict]] | None:
    """Actividad con sus preguntas (id, enunciado y opciones), sin la respuesta correcta."""
    registro = servicio_actividades.obtener_actividad(sesion, actividad_id)
    if registro is None:
        return None
    actividad, preguntas = registro
    return actividad, [
        {"id": p.id, "enunciado": p.enunciado, "opciones": p.opciones} for p in preguntas
    ]


def revisar_respuesta(
    sesion: Session, actividad_id: int, pregunta_id: int, respuesta: str
) -> tuple[bool, str] | None:
    """Indica si la respuesta es correcta y cuál era. None si la pregunta no es de la actividad."""
    pregunta = sesion.get(Pregunta, pregunta_id)
    if pregunta is None or pregunta.actividad_id != actividad_id:
        return None
    return respuesta == pregunta.respuesta_correcta, pregunta.respuesta_correcta


def registrar_intento(
    sesion: Session,
    nino_id: int,
    actividad_id: int,
    aciertos: int,
    total: int,
    duracion_segundos: int,
) -> Intento | None:
    """Guarda el intento del niño. None si la actividad no existe."""
    if sesion.get(Actividad, actividad_id) is None:
        return None
    intento = Intento(
        nino_id=nino_id,
        actividad_id=actividad_id,
        aciertos=aciertos,
        total=total,
        duracion_segundos=duracion_segundos,
    )
    sesion.add(intento)
    sesion.commit()
    sesion.refresh(intento)
    return intento


def porcentaje_de_aciertos(aciertos: int, total: int) -> float:
    """Aciertos divididos por el total de preguntas, multiplicados por 100."""
    return round(aciertos / total * 100, 1)


def listar_actividades_ordenadas(sesion: Session) -> list[Actividad]:
    consulta = select(Actividad).order_by(Actividad.orden, Actividad.id)
    return list(sesion.exec(consulta).all())
