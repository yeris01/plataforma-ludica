"""Pruebas de privacidad del catálogo de actividades."""

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.db import obtener_sesion
from app.main import app
from app.servicios.docentes import crear_docente


@pytest.fixture
def cliente_y_sesion():
    motor = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(motor)
    with Session(motor) as sesion:
        app.dependency_overrides[obtener_sesion] = lambda: sesion
        yield TestClient(app), sesion
        app.dependency_overrides.clear()


def test_solo_el_docente_autenticado_puede_ver_respuestas_correctas(cliente_y_sesion):
    cliente, sesion = cliente_y_sesion
    crear_docente(sesion, "docente", "clave-de-prueba")
    actividad = {
        "titulo": "Actividad protegida",
        "orden": 1,
        "preguntas": [
            {
                "enunciado": f"Pregunta {numero}",
                "opciones": ["A", "B", "C"],
                "respuesta_correcta": "B",
            }
            for numero in range(1, 6)
        ],
    }

    ingreso = cliente.post(
        "/api/docente/ingreso",
        json={"usuario": "docente", "contrasena": "clave-de-prueba"},
    )
    assert ingreso.status_code == 200
    creada = cliente.post("/api/actividades", json=actividad)
    assert creada.status_code == 201
    assert creada.json()["preguntas"][0]["respuesta_correcta"] == "B"
    actividad_id = creada.json()["id"]

    assert cliente.post("/api/docente/salida").status_code == 204
    listado_publico = cliente.get("/api/actividades")
    assert listado_publico.status_code == 200
    assert "respuesta_correcta" not in listado_publico.json()[0]["preguntas"][0]
    assert cliente.get(f"/api/actividades/{actividad_id}").status_code == 401

    ingreso = cliente.post(
        "/api/docente/ingreso",
        json={"usuario": "docente", "contrasena": "clave-de-prueba"},
    )
    assert ingreso.status_code == 200
    listado_docente = cliente.get("/api/actividades")
    assert listado_docente.json()[0]["preguntas"][0]["respuesta_correcta"] == "B"
    detalle = cliente.get(f"/api/actividades/{actividad_id}")
    assert detalle.status_code == 200
    assert detalle.json()["preguntas"][0]["respuesta_correcta"] == "B"
