"""API de la entrada del niño."""

from typing import Literal

from fastapi import APIRouter, HTTPException, Request, Response, status
from pydantic import BaseModel

from app.rutas.dependencias import NinoActual, SesionDep
from app.servicios import ninos as servicio_ninos

router = APIRouter(prefix="/api", tags=["Niños"])


class NinoRespuesta(BaseModel):
    id: int
    alias: str
    avatar: str


class IngresoEntrada(BaseModel):
    codigo: str
    nino_id: int
    avatar: Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]


@router.get("/clases/{codigo}/ninos", response_model=list[NinoRespuesta])
def listar_ninos_de_la_clase(codigo: str, sesion: SesionDep) -> list[NinoRespuesta]:
    clase = servicio_ninos.obtener_clase(sesion, codigo)
    if clase is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Clase no encontrada")
    return [
        NinoRespuesta(id=n.id, alias=n.alias, avatar=n.avatar)
        for n in servicio_ninos.listar_ninos(sesion, clase)
    ]


@router.post("/ingreso", response_model=NinoRespuesta)
def ingresar(datos: IngresoEntrada, request: Request, sesion: SesionDep) -> NinoRespuesta:
    nino = servicio_ninos.ingresar(sesion, datos.codigo, datos.nino_id, datos.avatar)
    if nino is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Clase o niño no encontrado")
    request.session["nino_id"] = nino.id
    return NinoRespuesta(id=nino.id, alias=nino.alias, avatar=nino.avatar)


@router.get("/yo", response_model=NinoRespuesta)
def quien_soy(nino: NinoActual) -> NinoRespuesta:
    return NinoRespuesta(id=nino.id, alias=nino.alias, avatar=nino.avatar)


@router.post("/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir(request: Request) -> Response:
    request.session.pop("nino_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
