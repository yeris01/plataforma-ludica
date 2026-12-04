"""Dependencias compartidas por las rutas: sesión de base de datos y usuario de la sesión."""

from typing import Annotated

from fastapi import Depends, HTTPException, Request, status
from sqlmodel import Session

from app.db import obtener_sesion
from app.modelos import Docente, Nino
from app.servicios import docentes as servicio_docentes
from app.servicios import ninos as servicio_ninos

SesionDep = Annotated[Session, Depends(obtener_sesion)]


def nino_de_la_sesion(request: Request, sesion: Session) -> Nino | None:
    """El niño que entró, o None. Lo usan las páginas, que redirigen en lugar de responder 401."""
    nino_id = request.session.get("nino_id")
    if nino_id is None:
        return None
    return servicio_ninos.obtener_nino(sesion, nino_id)


def docente_de_la_sesion(request: Request, sesion: Session) -> Docente | None:
    """El docente que entró, o None."""
    docente_id = request.session.get("docente_id")
    if docente_id is None:
        return None
    return servicio_docentes.obtener_docente(sesion, docente_id)


def nino_actual(request: Request, sesion: SesionDep) -> Nino:
    """Responde 401 si no hay un niño en la sesión."""
    nino = nino_de_la_sesion(request, sesion)
    if nino is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Debes entrar primero")
    return nino


def docente_actual(request: Request, sesion: SesionDep) -> Docente:
    """Responde 401 si no hay un docente en la sesión."""
    docente = docente_de_la_sesion(request, sesion)
    if docente is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Debe ingresar el docente")
    return docente


NinoActual = Annotated[Nino, Depends(nino_actual)]
DocenteActual = Annotated[Docente, Depends(docente_actual)]
