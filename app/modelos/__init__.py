"""Modelos de datos persistentes de la aplicación."""

from datetime import datetime, timezone

from sqlalchemy import JSON, CheckConstraint, Column
from sqlmodel import Field, SQLModel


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
    fecha: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

__all__ = ["Actividad", "Clase", "Intento", "Nino", "Pregunta"]
