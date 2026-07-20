from __future__ import annotations

from abc import ABC, abstractmethod


class Cofre(ABC):
    # Clase abstracta: obliga a cada subclase a definir su propio
    # nombre y puntos, no se puede instanciar directamente
    __slots__ = ()

    @property
    @abstractmethod
    def nombre(self) -> str: ...

    @property
    @abstractmethod
    def puntos(self) -> int: ...

    def abrir(self) -> str:
        return f"Abres un {self.nombre} y ganas {self.puntos} puntos."

    def __str__(self) -> str:
        return self.nombre

    def __repr__(self) -> str:
        return f"{type(self).__name__}(puntos={self.puntos})"

    def __add__(self, otro: Cofre) -> int:
        # Sobrecarga del operador +: suma los puntos de dos cofres
        return self.puntos + otro.puntos

    def __gt__(self, otro: Cofre) -> bool:
        return self.puntos > otro.puntos


class CofreComun(Cofre):
    __slots__ = ()

    @property
    def nombre(self) -> str:
        return "Cofre Común"

    @property
    def puntos(self) -> int:
        return 10


class CofreRaro(Cofre):
    __slots__ = ()

    @property
    def nombre(self) -> str:
        return "Cofre Raro"

    @property
    def puntos(self) -> int:
        return 25


class CofreLegendario(Cofre):
    __slots__ = ()

    @property
    def nombre(self) -> str:
        return "Cofre Legendario"

    @property
    def puntos(self) -> int:
        return 50


class CofreMaldito(Cofre):
    __slots__ = ()

    @property
    def nombre(self) -> str:
        return "Cofre Maldito"

    @property
    def puntos(self) -> int:
        return -20

    def abrir(self) -> str:
        return f"¡Cuidado! Abres un {self.nombre} y pierdes {abs(self.puntos)} puntos."
