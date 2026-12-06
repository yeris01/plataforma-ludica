"""Endpoints propios de la mecánica Memoria de parejas."""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from sqlmodel import select

from app.modelos import Actividad, Pregunta
from app.rutas.dependencias import NinoActual, SesionDep
from app.servicios import mecanica

router = APIRouter(prefix="/api", tags=["Memoria de parejas"])


class ResultadoEntrada(BaseModel):
    pregunta_id: int
    primer_intento: bool


class ResultadoRespuesta(BaseModel):
    pregunta_id: int
    fallos: int


class Pareja(BaseModel):
    pregunta_id: int
    enunciado: str
    respuesta: str


class Tablero(BaseModel):
    parejas: list[Pareja]


@router.post("/memoria/resultado", response_model=ResultadoRespuesta)
def registrar_resultado(
    datos: ResultadoEntrada, nino: NinoActual, sesion: SesionDep
) -> ResultadoRespuesta:
    if sesion.get(Pregunta, datos.pregunta_id) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Pregunta no encontrada")
    if datos.primer_intento:
        fallos = mecanica.registrar_acierto_primer_intento(sesion, nino.id, datos.pregunta_id)
    else:
        fallos = mecanica.registrar_fallo(sesion, nino.id, datos.pregunta_id)
    return ResultadoRespuesta(pregunta_id=datos.pregunta_id, fallos=fallos)


@router.get("/actividades/{actividad_id}/tablero", response_model=Tablero)
def ver_tablero(actividad_id: int, nino: NinoActual, sesion: SesionDep) -> Tablero:
    if sesion.get(Actividad, actividad_id) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Actividad no encontrada")
    ids = mecanica.seleccionar_parejas(sesion, nino.id, actividad_id)
    preguntas = {
        p.id: p for p in sesion.exec(select(Pregunta).where(Pregunta.id.in_(ids))).all()
    }
    return Tablero(
        parejas=[
            Pareja(
                pregunta_id=pregunta_id,
                enunciado=preguntas[pregunta_id].enunciado,
                respuesta=preguntas[pregunta_id].respuesta_correcta,
            )
            for pregunta_id in ids
        ]
    )
