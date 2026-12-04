"""API del docente: ingreso, salida y reporte de progreso."""

from fastapi import APIRouter, HTTPException, Request, Response, status
from pydantic import BaseModel

from app.rutas.dependencias import DocenteActual, SesionDep
from app.servicios import docentes as servicio_docentes
from app.servicios import reporte as servicio_reporte

router = APIRouter(prefix="/api", tags=["Docente"])


class IngresoDocente(BaseModel):
    usuario: str
    contrasena: str


class UsuarioDocente(BaseModel):
    usuario: str


class FilaReporte(BaseModel):
    nino_id: int
    alias: str
    avatar: str
    intentos: int
    actividades_completadas: int
    tiempo_juego_segundos: int


@router.post("/docente/ingreso", response_model=UsuarioDocente)
def ingresar_docente(
    datos: IngresoDocente, request: Request, sesion: SesionDep
) -> UsuarioDocente:
    docente = servicio_docentes.autenticar(sesion, datos.usuario, datos.contrasena)
    if docente is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Usuario o contraseña incorrectos")
    request.session["docente_id"] = docente.id
    return UsuarioDocente(usuario=docente.usuario)


@router.post("/docente/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir_docente(request: Request) -> Response:
    request.session.pop("docente_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get("/reporte", response_model=list[FilaReporte])
def ver_reporte(
    _docente: DocenteActual, sesion: SesionDep, alias: str | None = None
) -> list[FilaReporte]:
    """Una fila por niño con sus intentos, actividades completadas y tiempo de juego."""
    return [FilaReporte(**fila) for fila in servicio_reporte.reporte_por_nino(sesion, alias)]
