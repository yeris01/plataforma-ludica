"""Hash de contraseñas con PBKDF2-SHA256 de la biblioteca estándar."""

import hashlib
import hmac
import secrets

ALGORITMO = "pbkdf2_sha256"
ITERACIONES = 600_000
BYTES_SAL = 16


def _derivar(contrasena: str, sal: bytes, iteraciones: int) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", contrasena.encode("utf-8"), sal, iteraciones)


def generar_hash(contrasena: str) -> str:
    """Devuelve `pbkdf2_sha256$iteraciones$sal$hash`, con una sal aleatoria nueva."""
    sal = secrets.token_bytes(BYTES_SAL)
    derivado = _derivar(contrasena, sal, ITERACIONES)
    return f"{ALGORITMO}${ITERACIONES}${sal.hex()}${derivado.hex()}"


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    """Compara la contraseña con el hash guardado en tiempo constante."""
    try:
        algoritmo, iteraciones, sal_hex, hash_hex = hash_guardado.split("$")
        if algoritmo != ALGORITMO:
            return False
        esperado = bytes.fromhex(hash_hex)
        calculado = _derivar(contrasena, bytes.fromhex(sal_hex), int(iteraciones))
    except ValueError:
        return False
    return hmac.compare_digest(calculado, esperado)
