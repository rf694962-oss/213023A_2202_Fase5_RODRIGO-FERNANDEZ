from __future__ import annotations


class ErrorJuego(Exception):
    # Excepción base: permite capturar cualquier error del juego
    # con un solo except si se necesita
    pass


class LongitudInvalidaError(ErrorJuego):
    pass


class EntradaNoNumericaError(ErrorJuego):
    pass


class ContraseñaInvalidaError(ErrorJuego):
    pass
