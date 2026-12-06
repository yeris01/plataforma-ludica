"""Entrada del niño: clases, alias y avatares."""

from sqlmodel import Session, select

from app.modelos import Clase, Nino

AVATARES = ("colibri", "tortuga", "delfin", "jaguar", "buho", "rana")


def normalizar_codigo(codigo: str) -> str:
    return codigo.strip().upper()


def obtener_clase(sesion: Session, codigo: str) -> Clase | None:
    consulta = select(Clase).where(Clase.codigo == normalizar_codigo(codigo))
    return sesion.exec(consulta).first()


def listar_ninos(sesion: Session, clase: Clase) -> list[Nino]:
    consulta = select(Nino).where(Nino.clase_id == clase.id).order_by(Nino.id)
    return list(sesion.exec(consulta).all())


def ingresar(sesion: Session, codigo: str, nino_id: int, avatar: str) -> Nino | None:
    """Guarda el avatar del niño. None si la clase no existe o el niño no es de ella."""
    clase = obtener_clase(sesion, codigo)
    if clase is None:
        return None
    nino = sesion.get(Nino, nino_id)
    if nino is None or nino.clase_id != clase.id:
        return None
    nino.avatar = avatar
    sesion.add(nino)
    sesion.commit()
    sesion.refresh(nino)
    return nino


def obtener_nino(sesion: Session, nino_id: int) -> Nino | None:
    return sesion.get(Nino, nino_id)
