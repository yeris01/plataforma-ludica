"""Operaciones de persistencia para las actividades del curso."""

from sqlmodel import Session, select

from app.modelos import Actividad, Pregunta

PreguntaDatos = tuple[str, list[str], str]
ActividadConPreguntas = tuple[Actividad, list[Pregunta]]


def _listar_preguntas(sesion: Session, actividad_id: int) -> list[Pregunta]:
    consulta = (
        select(Pregunta)
        .where(Pregunta.actividad_id == actividad_id)
        .order_by(Pregunta.id)
    )
    return list(sesion.exec(consulta).all())


def listar_actividades(sesion: Session) -> list[ActividadConPreguntas]:
    consulta = select(Actividad).order_by(Actividad.orden, Actividad.id)
    actividades = sesion.exec(consulta).all()
    return [
        (actividad, _listar_preguntas(sesion, actividad.id))
        for actividad in actividades
    ]


def obtener_actividad(
    sesion: Session, actividad_id: int
) -> ActividadConPreguntas | None:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    return actividad, _listar_preguntas(sesion, actividad_id)


def _crear_preguntas(
    sesion: Session, actividad_id: int, preguntas: list[PreguntaDatos]
) -> None:
    for enunciado, opciones, respuesta_correcta in preguntas:
        sesion.add(
            Pregunta(
                enunciado=enunciado,
                opciones=opciones,
                respuesta_correcta=respuesta_correcta,
                actividad_id=actividad_id,
            )
        )


def crear_actividad(
    sesion: Session, actividad: Actividad, preguntas: list[PreguntaDatos]
) -> ActividadConPreguntas:
    sesion.add(actividad)
    sesion.flush()
    _crear_preguntas(sesion, actividad.id, preguntas)
    sesion.commit()
    return actividad, _listar_preguntas(sesion, actividad.id)


def actualizar_actividad(
    sesion: Session,
    actividad_id: int,
    titulo: str,
    descripcion: str | None,
    orden: int,
    preguntas: list[PreguntaDatos],
) -> ActividadConPreguntas | None:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None

    actividad.titulo = titulo
    actividad.descripcion = descripcion
    actividad.orden = orden
    for pregunta in _listar_preguntas(sesion, actividad_id):
        sesion.delete(pregunta)
    _crear_preguntas(sesion, actividad_id, preguntas)
    sesion.add(actividad)
    sesion.commit()
    return actividad, _listar_preguntas(sesion, actividad_id)


def eliminar_actividad(sesion: Session, actividad_id: int) -> bool:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return False

    for pregunta in _listar_preguntas(sesion, actividad_id):
        sesion.delete(pregunta)
    sesion.delete(actividad)
    sesion.commit()
    return True
