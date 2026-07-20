from __future__ import annotations

import random
from dataclasses import dataclass

from cofre import Cofre, CofreComun, CofreLegendario, CofreMaldito, CofreRaro
from contrasena import Contraseña
from excepciones import (
    ContraseñaInvalidaError,
    EntradaNoNumericaError,
    LongitudInvalidaError,
)


@dataclass(frozen=True)
class ResultadoRonda:
    numero_ronda: int
    contraseña: str
    cofre: Cofre
    fue_invalida: bool
    puntos_totales: int
    mejor_cofre: Cofre | None


class JuegoCazador:
    __slots__ = ("puntos_totales", "ronda", "mejor_cofre")

    PESOS_COFRES: dict[type[Cofre], int] = {
        CofreComun: 60,
        CofreRaro: 30,
        CofreLegendario: 10,
    }

    def __init__(self) -> None:
        self.puntos_totales: int = 0
        self.ronda: int = 0
        self.mejor_cofre: Cofre | None = None

    def procesar_longitud(self, entrada: str) -> int:
        try:
            longitud = int(entrada)
        except ValueError:
            raise EntradaNoNumericaError(f"'{entrada}' no es un número.")

        maximo = Contraseña.longitud_maxima()
        if longitud < 8:
            raise LongitudInvalidaError("La longitud mínima es 8 caracteres.")
        if longitud > maximo:
            raise LongitudInvalidaError(f"La longitud máxima es {maximo} caracteres.")
        return longitud

    def _elegir_cofre_valido(self) -> Cofre:
    # El CofreMaldito nunca entra en este sorteo: dicho cofre solo aparece
    # cuando la contraseña generada no es válida
        clases = list(self.PESOS_COFRES.keys())
        pesos = list(self.PESOS_COFRES.values())
        clase_elegida = random.choices(clases, weights=pesos, k=1)[0]
        return clase_elegida()

    def _actualizar_mejor_cofre(self, cofre: Cofre) -> None:
        if isinstance(cofre, CofreMaldito):
            return
        if self.mejor_cofre is None or cofre > self.mejor_cofre:
            self.mejor_cofre = cofre

    def jugar_ronda(self, entrada_longitud: str) -> ResultadoRonda:
        longitud = self.procesar_longitud(entrada_longitud)
        self.ronda += 1

        contrasena = Contraseña(longitud)
        contrasena.generar()

        try:
            if not contrasena.validar():
                raise ContraseñaInvalidaError(
                    "La contraseña no tiene mayúscula, minúscula, número "
                    "y carácter especial a la vez."
                )
            cofre: Cofre = self._elegir_cofre_valido()
            fue_invalida = False
        except ContraseñaInvalidaError:
            cofre = CofreMaldito()
            fue_invalida = True

        self.puntos_totales += cofre.puntos
        self._actualizar_mejor_cofre(cofre)

        return ResultadoRonda(
            numero_ronda=self.ronda,
            contraseña=contrasena.obtener_valor(),
            cofre=cofre,
            fue_invalida=fue_invalida,
            puntos_totales=self.puntos_totales,
            mejor_cofre=self.mejor_cofre,
        )
