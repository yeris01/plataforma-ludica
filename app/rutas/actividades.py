"""Endpoints para gestionar actividades y sus preguntas."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response, status
from pydantic import BaseModel, Field, field_validator, model_validator
from sqlmodel import Session

from app.db import obtener_sesion
from app.modelos import Actividad, Pregunta
from app.servicios import actividades as servicio_actividades

router = APIRouter(prefix="/api/actividades", tags=["Actividades"])


class PreguntaEntrada(BaseModel):
    enunciado: str
    opciones: list[str] = Field(min_length=3, max_length=4)
    respuesta_correcta: str

    @model_validator(mode="after")
    def validar_respuesta_correcta(self) -> "PreguntaEntrada":
        if self.respuesta_correcta not in self.opciones:
            raise ValueError("La respuesta correcta debe estar entre las opciones")
        return self


class ActividadEntrada(BaseModel):
    titulo: str
    descripcion: str | None = ""
    orden: int = Field(ge=1)
    preguntas: list[PreguntaEntrada] = Field(min_length=5)

    @field_validator("titulo")
    @classmethod
    def validar_titulo(cls, titulo: str) -> str:
        titulo = titulo.strip()
        if not titulo:
            raise ValueError("El título no puede estar vacío")
        return titulo


class PreguntaRespuesta(BaseModel):
    id: int
    enunciado: str
    opciones: list[str]
    respuesta_correcta: str


class ActividadRespuesta(BaseModel):
    id: int
    titulo: str
    descripcion: str | None
    orden: int
    preguntas: list[PreguntaRespuesta]


def _serializar_actividad(
    actividad: Actividad, preguntas: list[Pregunta]
) -> ActividadRespuesta:
    return ActividadRespuesta(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        orden=actividad.orden,
        preguntas=[
            PreguntaRespuesta(
                id=pregunta.id,
                enunciado=pregunta.enunciado,
                opciones=pregunta.opciones,
                respuesta_correcta=pregunta.respuesta_correcta,
            )
            for pregunta in preguntas
        ],
    )


def _datos_preguntas(
    preguntas: list[PreguntaEntrada],
) -> list[servicio_actividades.PreguntaDatos]:
    return [
        (pregunta.enunciado, pregunta.opciones, pregunta.respuesta_correcta)
        for pregunta in preguntas
    ]


@router.get("", response_model=list[ActividadRespuesta])
def listar_actividades(
    sesion: Annotated[Session, Depends(obtener_sesion)],
) -> list[ActividadRespuesta]:
    registros = servicio_actividades.listar_actividades(sesion)
    return [_serializar_actividad(actividad, preguntas) for actividad, preguntas in registros]


@router.post(
    "",
    response_model=ActividadRespuesta,
    status_code=status.HTTP_201_CREATED,
)
def crear_actividad(
    datos: ActividadEntrada,
    sesion: Annotated[Session, Depends(obtener_sesion)],
) -> ActividadRespuesta:
    actividad = Actividad(
        titulo=datos.titulo,
        descripcion=datos.descripcion,
        orden=datos.orden,
    )
    registro = servicio_actividades.crear_actividad(
        sesion, actividad, _datos_preguntas(datos.preguntas)
    )
    return _serializar_actividad(*registro)


@router.get("/{actividad_id}", response_model=ActividadRespuesta)
def obtener_actividad(
    actividad_id: int,
    sesion: Annotated[Session, Depends(obtener_sesion)],
) -> ActividadRespuesta:
    registro = servicio_actividades.obtener_actividad(sesion, actividad_id)
    if registro is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Actividad no encontrada",
        )
    return _serializar_actividad(*registro)


@router.put("/{actividad_id}", response_model=ActividadRespuesta)
def actualizar_actividad(
    actividad_id: int,
    datos: ActividadEntrada,
    sesion: Annotated[Session, Depends(obtener_sesion)],
) -> ActividadRespuesta:
    registro = servicio_actividades.actualizar_actividad(
        sesion,
        actividad_id,
        datos.titulo,
        datos.descripcion,
        datos.orden,
        _datos_preguntas(datos.preguntas),
    )
    if registro is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Actividad no encontrada",
        )
    return _serializar_actividad(*registro)


@router.delete("/{actividad_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_actividad(
    actividad_id: int,
    sesion: Annotated[Session, Depends(obtener_sesion)],
) -> Response:
    if not servicio_actividades.eliminar_actividad(sesion, actividad_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Actividad no encontrada",
        )
    return Response(status_code=status.HTTP_204_NO_CONTENT)
