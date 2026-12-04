"""API de la pantalla de juego: preguntas, respuestas, intentos y progreso de la mecánica."""

from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field, model_validator

from app.rutas.dependencias import NinoActual, SesionDep
from app.servicios import juego as servicio_juego
from app.servicios import mecanica

router = APIRouter(prefix="/api", tags=["Juego"])


class PreguntaJugable(BaseModel):
    id: int
    enunciado: str
    opciones: list[str]


class ActividadJugable(BaseModel):
    id: int
    titulo: str
    descripcion: str | None
    preguntas: list[PreguntaJugable]


class RespuestaEntrada(BaseModel):
    pregunta_id: int
    respuesta: str


class RevisionRespuesta(BaseModel):
    correcta: bool
    respuesta_correcta: str


class IntentoEntrada(BaseModel):
    actividad_id: int
    aciertos: Annotated[int, Field(ge=0)]
    total: Annotated[int, Field(ge=1)]
    duracion_segundos: Annotated[int, Field(ge=0)]

    @model_validator(mode="after")
    def validar_aciertos(self) -> "IntentoEntrada":
        if self.aciertos > self.total:
            raise ValueError("Los aciertos no pueden superar el total de preguntas")
        return self


class IntentoRespuesta(BaseModel):
    id: int
    actividad_id: int
    aciertos: int
    total: int
    porcentaje: float
    fecha: datetime


@router.get("/actividades/{actividad_id}/jugar", response_model=ActividadJugable)
def jugar_actividad(
    actividad_id: int, _nino: NinoActual, sesion: SesionDep
) -> ActividadJugable:
    preparada = servicio_juego.preparar_actividad(sesion, actividad_id)
    if preparada is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Actividad no encontrada")
    actividad, preguntas = preparada
    return ActividadJugable(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        preguntas=[PreguntaJugable(**pregunta) for pregunta in preguntas],
    )


@router.post("/actividades/{actividad_id}/respuestas", response_model=RevisionRespuesta)
def responder_pregunta(
    actividad_id: int, datos: RespuestaEntrada, _nino: NinoActual, sesion: SesionDep
) -> RevisionRespuesta:
    revision = servicio_juego.revisar_respuesta(
        sesion, actividad_id, datos.pregunta_id, datos.respuesta
    )
    if revision is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Pregunta no encontrada")
    correcta, respuesta_correcta = revision
    return RevisionRespuesta(correcta=correcta, respuesta_correcta=respuesta_correcta)


@router.post("/intentos", response_model=IntentoRespuesta, status_code=status.HTTP_201_CREATED)
def registrar_intento(
    datos: IntentoEntrada, nino: NinoActual, sesion: SesionDep
) -> IntentoRespuesta:
    intento = servicio_juego.registrar_intento(
        sesion,
        nino.id,
        datos.actividad_id,
        datos.aciertos,
        datos.total,
        datos.duracion_segundos,
    )
    if intento is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Actividad no encontrada")
    mecanica.al_registrar_intento(sesion, nino.id)
    return IntentoRespuesta(
        id=intento.id,
        actividad_id=intento.actividad_id,
        aciertos=intento.aciertos,
        total=intento.total,
        porcentaje=servicio_juego.porcentaje_de_aciertos(intento.aciertos, intento.total),
        fecha=intento.fecha,
    )


@router.get("/progreso")
def ver_progreso(nino: NinoActual, sesion: SesionDep) -> dict:
    """Estado de la mecánica para el niño de la sesión."""
    return mecanica.progreso(sesion, nino.id)
