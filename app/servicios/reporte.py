"""Consulta del reporte de progreso por niño."""

from collections import defaultdict

from sqlmodel import Session, select

from app.modelos import Intento, Nino


def reporte_por_nino(sesion: Session, alias: str | None = None) -> list[dict]:
    """Una fila por niño, ordenada por alias, con intentos, actividades y tiempo de juego.

    Las actividades completadas se cuentan sin repetir y los niños sin intentos aparecen con 0.
    El filtro por alias no distingue mayúsculas de minúsculas.
    """
    ninos = list(sesion.exec(select(Nino)).all())
    if alias:
        texto = alias.strip().lower()
        ninos = [nino for nino in ninos if texto in nino.alias.lower()]
    ninos.sort(key=lambda nino: nino.alias.casefold())

    intentos_por_nino: dict[int, list[Intento]] = defaultdict(list)
    for intento in sesion.exec(select(Intento)).all():
        intentos_por_nino[intento.nino_id].append(intento)

    filas = []
    for nino in ninos:
        intentos = intentos_por_nino.get(nino.id, [])
        filas.append(
            {
                "nino_id": nino.id,
                "alias": nino.alias,
                "avatar": nino.avatar,
                "intentos": len(intentos),
                "actividades_completadas": len({i.actividad_id for i in intentos}),
                "tiempo_juego_segundos": sum(i.duracion_segundos for i in intentos),
            }
        )
    return filas
