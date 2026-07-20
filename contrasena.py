from __future__ import annotations

import secrets
import string


class Contraseña:
    __slots__ = ("longitud", "_valor")

    MAYUSCULAS: str = string.ascii_uppercase
    MINUSCULAS: str = string.ascii_lowercase
    NUMEROS: str = string.digits
    ESPECIALES: str = "¿¡?=)(/¨*+-%&$#!."
    POOL: str = MAYUSCULAS + MINUSCULAS + NUMEROS + ESPECIALES

    def __init__(self, longitud: int = 8) -> None:
        self.longitud = longitud
        self._valor = ""

    @classmethod
    def longitud_maxima(cls) -> int:
        return len(cls.POOL)

    def generar(self) -> str:
     # se utilizo secrets debido a que secrets es más seguro que random para generar valores 
     # sensibles y sample() garantiza que no haya caracteres repetidos
        caracteres = secrets.SystemRandom().sample(self.POOL, self.longitud)
        self._valor = "".join(caracteres)
        return self._valor

    def obtener_valor(self) -> str:
        return self._valor

    def validar(self) -> bool:
        return (
            any(c in self.MAYUSCULAS for c in self._valor)
            and any(c in self.MINUSCULAS for c in self._valor)
            and any(c in self.NUMEROS for c in self._valor)
            and any(c in self.ESPECIALES for c in self._valor)
        )

    def __str__(self) -> str:
        return self._valor

    def __repr__(self) -> str:
        return f"Contraseña(longitud={self.longitud!r})"
