"""Fechas y hora de Colombia.

Render ejecuta la aplicación en UTC, que va 5 horas adelante de Colombia. Colombia no cambia
la hora durante el año, así que el desfase de 5 horas es fijo. Las fechas se guardan sin zona
horaria, ya convertidas a hora de Colombia.
"""

from datetime import date, datetime, timedelta, timezone

ZONA_COLOMBIA = timezone(timedelta(hours=-5))


def ahora_colombia() -> datetime:
    """Fecha y hora actuales de Colombia, sin zona horaria."""
    return datetime.now(ZONA_COLOMBIA).replace(tzinfo=None)


def hoy_colombia() -> date:
    """Fecha de hoy en Colombia."""
    return ahora_colombia().date()
