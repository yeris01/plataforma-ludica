"""Endpoints para gestionar actividades y sus preguntas."""

from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from pydantic import BaseModel, Field, field_validator, model_validator

from app.modelos import Actividad, Pregunta
from app.rutas.dependencias import SesionDep, docente_actual, docente_de_la_sesion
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
    respuesta_correcta: str | None = None


class ActividadRespuesta(BaseModel):
    id: int
    titulo: str
    descripcion: str | None
    orden: int
    preguntas: list[PreguntaRespuesta]


def _serializar_actividad(
    actividad: Actividad, preguntas: list[Pregunta], incluir_respuestas: bool = True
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
                respuesta_correcta=(
                    pregunta.respuesta_correcta if incluir_respuestas else None
                ),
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


@router.get(
    "",
    response_model=list[ActividadRespuesta],
    response_model_exclude_none=True,
)
def listar_actividades(
    request: Request, sesion: SesionDep
) -> list[ActividadRespuesta]:
    registros = servicio_actividades.listar_actividades(sesion)
    incluir_respuestas = docente_de_la_sesion(request, sesion) is not None
    return [
        _serializar_actividad(actividad, preguntas, incluir_respuestas)
        for actividad, preguntas in registros
    ]


@router.post(
    "",
    response_model=ActividadRespuesta,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(docente_actual)],
)
def crear_actividad(
    datos: ActividadEntrada,
    sesion: SesionDep,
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


@router.get(
    "/{actividad_id}",
    response_model=ActividadRespuesta,
    dependencies=[Depends(docente_actual)],
)
def obtener_actividad(
    actividad_id: int,
    sesion: SesionDep,
) -> ActividadRespuesta:
    registro = servicio_actividades.obtener_actividad(sesion, actividad_id)
    if registro is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Actividad no encontrada",
        )
    return _serializar_actividad(*registro)


@router.put(
    "/{actividad_id}",
    response_model=ActividadRespuesta,
    dependencies=[Depends(docente_actual)],
)
def actualizar_actividad(
    actividad_id: int,
    datos: ActividadEntrada,
    sesion: SesionDep,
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


@router.delete(
    "/{actividad_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(docente_actual)],
)
def eliminar_actividad(
    actividad_id: int,
    sesion: SesionDep,
) -> Response:
    if not servicio_actividades.eliminar_actividad(sesion, actividad_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Actividad no encontrada",
        )
    return Response(status_code=status.HTTP_204_NO_CONTENT)
