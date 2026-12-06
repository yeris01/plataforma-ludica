from datetime import datetime

import pytest
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, SQLModel, create_engine

from app.modelos import Actividad, Clase, Intento, Nino, Pregunta


def test_entidades_persisten_el_contrato_de_datos(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'modelo.db'}")
    SQLModel.metadata.create_all(engine)
    # Desde el taller 9 las fechas se guardan en hora de Colombia, sin zona horaria.
    fecha = datetime(2026, 11, 28, 13, 30)

    with Session(engine) as session:
        clase = Clase(nombre="Lectura", codigo="ABC123")
        actividad = Actividad(titulo="Vocales", orden=1)
        session.add(clase)
        session.add(actividad)
        session.commit()

        nino = Nino(alias="Luna", avatar="buho", clase_id=clase.id)
        session.add(nino)
        session.flush()
        pregunta = Pregunta(
            enunciado="¿Cuál es una vocal?",
            opciones=["a", "b", "c"],
            respuesta_correcta="a",
            actividad_id=actividad.id,
        )
        intento = Intento(
            nino_id=nino.id,
            actividad_id=actividad.id,
            aciertos=1,
            total=1,
            duracion_segundos=12,
            fecha=fecha,
        )
        session.add_all([pregunta, intento])
        session.commit()

        pregunta_guardada = session.get(Pregunta, pregunta.id)
        intento_guardado = session.get(Intento, intento.id)

        assert pregunta_guardada is not None
        assert pregunta_guardada.opciones == ["a", "b", "c"]
        assert pregunta_guardada.actividad_id == actividad.id
        assert intento_guardado is not None
        assert intento_guardado.fecha == fecha
        assert intento_guardado.nino_id == nino.id
        assert actividad.descripcion == ""


def test_codigo_de_clase_tiene_seis_caracteres_y_es_unico(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'clase.db'}")
    SQLModel.metadata.create_all(engine)

    with Session(engine) as session:
        session.add(Clase(nombre="Lectura", codigo="ABC12"))

        with pytest.raises(IntegrityError):
            session.commit()

    with Session(engine) as session:
        session.add(Clase(nombre="Lectura", codigo="ABC123"))
        session.commit()
        session.add(Clase(nombre="Otra clase", codigo="ABC123"))

        with pytest.raises(IntegrityError):
            session.commit()


def test_orden_de_actividad_no_puede_ser_menor_que_uno(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'actividad.db'}")
    SQLModel.metadata.create_all(engine)

    with Session(engine) as session:
        session.add(Actividad(titulo="Vocales", orden=0))

        with pytest.raises(IntegrityError):
            session.commit()
