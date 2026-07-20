from __future__ import annotations

from excepciones import EntradaNoNumericaError, LongitudInvalidaError
from juego import JuegoCazador


def jugar_consola() -> None:
    juego = JuegoCazador()
    print("=" * 50)
    print("      EL CAZADOR DE CONTRASEÑAS")
    print("=" * 50)

    seguir = True
    while seguir:
        entrada = input("\nIngresa la longitud de la contraseña (mínimo 8): ")
        try:
            resultado = juego.jugar_ronda(entrada)
        except (EntradaNoNumericaError, LongitudInvalidaError) as error:
            print(f"Error: {error} Intenta de nuevo.")
            continue

        print(f"\n--- Ronda {resultado.numero_ronda} ---")
        print(f"Contraseña generada: {resultado.contraseña}")
        if resultado.fue_invalida:
            print("La contraseña no cumplió los requisitos.")
        print(resultado.cofre.abrir())
        print(f"Puntos totales: {resultado.puntos_totales}")

        respuesta = input("\n¿Quieres jugar otra ronda? (s/n): ").strip().lower()
        seguir = respuesta == "s"

    print("\n" + "=" * 50)
    print(f"Juego terminado. Puntaje final: {juego.puntos_totales} puntos")
    if juego.mejor_cofre is not None:
        print(f"Tu mejor cofre fue: {juego.mejor_cofre} (+{juego.mejor_cofre.puntos} puntos)")
    print("=" * 50)


if __name__ == "__main__":
    jugar_consola()
