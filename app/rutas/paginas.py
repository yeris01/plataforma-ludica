"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated
from urllib.parse import quote

from fastapi import APIRouter, Form, Request
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app import proyecto
from app.rutas.dependencias import SesionDep, docente_de_la_sesion, nino_de_la_sesion
from app.servicios import docentes as servicio_docentes
from app.servicios import juego as servicio_juego
from app.servicios import mecanica
from app.servicios import ninos as servicio_ninos
from app.servicios import reporte as servicio_reporte

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")

router = APIRouter(include_in_schema=False)


def _redirigir(destino: str) -> RedirectResponse:
    """Patrón publicar, redirigir y consultar: 303 para que recargar no reenvíe el formulario."""
    return RedirectResponse(destino, status_code=303)


@router.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    return plantillas.TemplateResponse(
        request,
        "inicio.html",
        {
            "aprendiz": proyecto.APRENDIZ,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
            "version": proyecto.VERSION,
        },
    )


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )


# ---------- Entrada del niño ----------


@router.get("/entrar", response_class=HTMLResponse)
def pagina_entrar(request: Request, aviso: str | None = None):
    return plantillas.TemplateResponse(request, "entrar.html", {"aviso": aviso})


@router.post("/entrar")
def enviar_codigo(codigo: Annotated[str, Form()] = ""):
    codigo = servicio_ninos.normalizar_codigo(codigo)
    if not codigo:
        return _redirigir("/entrar?aviso=" + quote("Escribe el código de tu clase."))
    return _redirigir(f"/entrar/{quote(codigo)}")


@router.get("/entrar/{codigo}", response_class=HTMLResponse)
def pagina_elegir(request: Request, codigo: str, sesion: SesionDep):
    clase = servicio_ninos.obtener_clase(sesion, codigo)
    if clase is None:
        return plantillas.TemplateResponse(
            request, "entrar.html", {"aviso": "No encontramos esa clase."}, status_code=404
        )
    return plantillas.TemplateResponse(
        request,
        "elegir.html",
        {
            "clase": clase,
            "ninos": servicio_ninos.listar_ninos(sesion, clase),
            "avatares": servicio_ninos.AVATARES,
            "aviso": None,
        },
    )


@router.post("/entrar/{codigo}")
def enviar_eleccion(
    request: Request,
    codigo: str,
    sesion: SesionDep,
    nino_id: Annotated[int, Form()],
    avatar: Annotated[str, Form()],
):
    clase = servicio_ninos.obtener_clase(sesion, codigo)
    if clase is None:
        return plantillas.TemplateResponse(
            request, "entrar.html", {"aviso": "No encontramos esa clase."}, status_code=404
        )
    nino = None
    if avatar in servicio_ninos.AVATARES:
        nino = servicio_ninos.ingresar(sesion, codigo, nino_id, avatar)
    if nino is None:
        return plantillas.TemplateResponse(
            request,
            "elegir.html",
            {
                "clase": clase,
                "ninos": servicio_ninos.listar_ninos(sesion, clase),
                "avatares": servicio_ninos.AVATARES,
                "aviso": "Elige tu nombre y un avatar.",
            },
            status_code=422,
        )
    request.session["nino_id"] = nino.id
    return _redirigir("/juego")


# ---------- Pantalla de juego ----------


@router.get("/juego", response_class=HTMLResponse)
def pagina_juego(request: Request, sesion: SesionDep):
    nino = nino_de_la_sesion(request, sesion)
    if nino is None:
        return _redirigir("/entrar")
    progreso = mecanica.progreso(sesion, nino.id)
    return plantillas.TemplateResponse(
        request,
        "juego.html",
        {
            "nino": nino,
            "actividades": servicio_juego.listar_actividades_ordenadas(sesion),
            "por_repasar": len(progreso["fallos"]),
        },
    )


@router.get("/juego/{actividad_id}", response_class=HTMLResponse)
def pagina_jugar(request: Request, actividad_id: int, sesion: SesionDep):
    nino = nino_de_la_sesion(request, sesion)
    if nino is None:
        return _redirigir("/entrar")
    preparada = servicio_juego.preparar_actividad(sesion, actividad_id)
    if preparada is None:
        return _redirigir("/juego")
    actividad, _ = preparada
    return plantillas.TemplateResponse(
        request, "jugar.html", {"nino": nino, "actividad": actividad}
    )


@router.post("/salir")
def salir(request: Request):
    request.session.pop("nino_id", None)
    return _redirigir("/entrar")


# ---------- Docente ----------


@router.get("/docente/ingreso", response_class=HTMLResponse)
def pagina_ingreso_docente(request: Request):
    return plantillas.TemplateResponse(request, "docente_ingreso.html", {"aviso": None})


@router.post("/docente/ingreso")
def enviar_ingreso_docente(
    request: Request,
    sesion: SesionDep,
    usuario: Annotated[str, Form()] = "",
    contrasena: Annotated[str, Form()] = "",
):
    docente = servicio_docentes.autenticar(sesion, usuario, contrasena)
    if docente is None:
        return plantillas.TemplateResponse(
            request,
            "docente_ingreso.html",
            {"aviso": "Usuario o contraseña incorrectos."},
            status_code=401,
        )
    request.session["docente_id"] = docente.id
    return _redirigir("/docente/reporte")


@router.get("/docente/reporte", response_class=HTMLResponse)
def pagina_reporte(request: Request, sesion: SesionDep, alias: str = ""):
    if docente_de_la_sesion(request, sesion) is None:
        return _redirigir("/docente/ingreso")
    filas = servicio_reporte.reporte_por_nino(sesion, alias)
    return plantillas.TemplateResponse(
        request, "reporte.html", {"filas": filas, "alias": alias}
    )


@router.post("/docente/salir")
def salir_docente(request: Request):
    request.session.pop("docente_id", None)
    return _redirigir("/docente/ingreso")
