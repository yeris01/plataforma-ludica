"""Modelos de datos persistentes de la aplicación."""

from datetime import datetime

from sqlalchemy import JSON, CheckConstraint, Column, DateTime, UniqueConstraint
from sqlmodel import Field, SQLModel

from app.servicios.fechas import ahora_colombia


class Clase(SQLModel, table=True):
    __table_args__ = (
        CheckConstraint("length(codigo) = 6", name="ck_clase_codigo_seis_caracteres"),
    )

    id: int | None = Field(default=None, primary_key=True)
    nombre: str
    codigo: str = Field(min_length=6, max_length=6, unique=True, index=True)


class Nino(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    alias: str
    avatar: str
    clase_id: int = Field(foreign_key="clase.id")


class Actividad(SQLModel, table=True):
    __table_args__ = (CheckConstraint("orden >= 1", name="ck_actividad_orden_desde_uno"),)

    id: int | None = Field(default=None, primary_key=True)
    titulo: str
    descripcion: str | None = Field(default="", nullable=True)
    orden: int = Field(ge=1)


class Pregunta(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    enunciado: str
    opciones: list[str] = Field(sa_column=Column(JSON, nullable=False))
    respuesta_correcta: str
    actividad_id: int = Field(foreign_key="actividad.id")


class Intento(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nino_id: int = Field(foreign_key="nino.id")
    actividad_id: int = Field(foreign_key="actividad.id")
    aciertos: int
    total: int
    duracion_segundos: int
    # La fecha se guarda en hora de Colombia, sin zona horaria.
    fecha: datetime = Field(
        default_factory=ahora_colombia,
        sa_column=Column(DateTime, nullable=False),
    )


class Docente(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    usuario: str = Field(unique=True, index=True)
    hash_contrasena: str


class FalloPareja(SQLModel, table=True):
    """Fallos acumulados por un niño en una pareja (pregunta) de Memoria de parejas."""

    __table_args__ = (UniqueConstraint("nino_id", "pregunta_id", name="uq_fallo_nino_pregunta"),)

    id: int | None = Field(default=None, primary_key=True)
    nino_id: int = Field(foreign_key="nino.id")
    pregunta_id: int = Field(foreign_key="pregunta.id")
    fallos: int = Field(default=0)


__all__ = ["Actividad", "Clase", "Docente", "FalloPareja", "Intento", "Nino", "Pregunta"]
