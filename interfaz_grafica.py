from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk, PhotoImage

from cofre import Cofre, CofreComun, CofreLegendario, CofreMaldito, CofreRaro
from excepciones import EntradaNoNumericaError, LongitudInvalidaError
from juego import JuegoCazador

COLOR_POR_COFRE: dict[type[Cofre], str] = {
    CofreComun: "#5a6472",
    CofreRaro: "#2f6fed",
    CofreLegendario: "#c98a12",
    CofreMaldito: "#c0392b",
}

# Ruta a la carpeta assets que contiene las imágenes (generadas con IA
# para evitar derechos de autor). Se cargan como PhotoImage dentro de
# __init__, porque requieren que la ventana ya exista.
RUTA_ICONO_POR_COFRE: dict[type[Cofre], str] = {
    CofreComun: "assets/cofre_comun.png",
    CofreRaro: "assets/cofre_raro.png",
    CofreLegendario: "assets/cofre_legendario.png",
    CofreMaldito: "assets/cofre_maldito.png",
}


class VentanaCazador(ttk.Frame):
    def __init__(self, master: tk.Tk) -> None:
        super().__init__(master, padding=24)
        self.juego = JuegoCazador()

        # Carga de imágenes cuando la ventana ya está creada.
        # Se cargan a tamaño completo y se reducen con subsample()
        # para que no rompan el layout de la ventana.
        self.iconos_cofre: dict[type[Cofre], PhotoImage] = {}
        for tipo, ruta in RUTA_ICONO_POR_COFRE.items():
            imagen_original = PhotoImage(file=ruta)
            factor = max(1, imagen_original.width() // 64)
            self.iconos_cofre[tipo] = imagen_original.subsample(factor, factor)

        self.grid(row=0, column=0, sticky="nsew")
        self._construir_widgets()
        

    def _construir_widgets(self) -> None:
        ttk.Label(
            self, text="El Cazador de Contraseñas", font=("Segoe UI", 18, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=(0, 20))

        ttk.Label(self, text="Longitud (mínimo 8):").grid(row=1, column=0, sticky="w")

        self.entrada_longitud = ttk.Entry(self, width=8)
        self.entrada_longitud.insert(0, "12")
        self.entrada_longitud.grid(row=1, column=1, sticky="w", padx=(10, 0))
        self.entrada_longitud.bind("<Return>", lambda evento: self._on_generar())

        self.boton_generar = ttk.Button(
            self, text="Generar contraseña", command=self._on_generar
        )
        self.boton_generar.grid(row=2, column=0, columnspan=2, pady=16, sticky="ew")

        self.etiqueta_contraseña = ttk.Label(
            self, text="—", font=("Consolas", 15, "bold"), anchor="center"
        )
        self.etiqueta_contraseña.grid(row=3, column=0, columnspan=2, sticky="ew")

      #label para el icono de la imagen
        self.etiqueta_icono = ttk.Label(self)
        self.etiqueta_icono.grid(row=4, column=0, columnspan=2)

        self.etiqueta_cofre = ttk.Label(
            self, text="", font=("Segoe UI", 13, "bold"), anchor="center"
        )
        self.etiqueta_cofre.grid(row=5, column=0, columnspan=2, pady=(8, 0), sticky="ew")

       #running de filas
        self.etiqueta_puntos_ronda = ttk.Label(self, text="", anchor="center")
        self.etiqueta_puntos_ronda.grid(
            row=6, column=0, columnspan=2, pady=(2, 16), sticky="ew"
        )

        ttk.Separator(self, orient="horizontal").grid(
            row=7, column=0, columnspan=2, sticky="ew", pady=8
        )

        self.etiqueta_total = ttk.Label(
            self, text="Puntos totales: 0", font=("Segoe UI", 13, "bold"), anchor="center"
        )
        self.etiqueta_total.grid(row=8, column=0, columnspan=2, sticky="ew")

        self.etiqueta_mejor = ttk.Label(self, text="Mejor cofre: —", anchor="center")
        self.etiqueta_mejor.grid(row=9, column=0, columnspan=2, pady=(2, 16), sticky="ew")

        self.historial = tk.Listbox(self, height=8, width=50, font=("Consolas", 9))
        self.historial.grid(row=10, column=0, columnspan=2, sticky="ew")

        ttk.Button(self, text="Salir", command=self._on_salir).grid(
            row=11, column=0, columnspan=2, pady=(16, 0), sticky="ew"
        )

    def _on_generar(self) -> None:
        entrada = self.entrada_longitud.get().strip()
        try:
            resultado = self.juego.jugar_ronda(entrada)
        except (EntradaNoNumericaError, LongitudInvalidaError) as error:
            messagebox.showerror("Entrada inválida", str(error))
            return

        self.etiqueta_contraseña.config(text=resultado.contraseña)

        tipo_cofre = type(resultado.cofre)
        color = COLOR_POR_COFRE[tipo_cofre]

    
        self.etiqueta_icono.config(image=self.iconos_cofre[tipo_cofre])
        self.etiqueta_cofre.config(text=resultado.cofre.nombre, foreground=color)

        signo = "+" if resultado.cofre.puntos >= 0 else ""
        self.etiqueta_puntos_ronda.config(
            text=f"{signo}{resultado.cofre.puntos} puntos esta ronda"
        )
        self.etiqueta_total.config(text=f"Puntos totales: {resultado.puntos_totales}")

        if resultado.mejor_cofre is not None:
            self.etiqueta_mejor.config(
                text=f"Mejor cofre: {resultado.mejor_cofre.nombre} "
                f"(+{resultado.mejor_cofre.puntos})"
            )

        entrada_historial = (
            f"Ronda {resultado.numero_ronda}: {resultado.contraseña} -> "
            f"{resultado.cofre.nombre} ({signo}{resultado.cofre.puntos})"
        )
        self.historial.insert(0, entrada_historial)

    def _on_salir(self) -> None:
        mensaje = f"Puntaje final: {self.juego.puntos_totales} puntos"
        if self.juego.mejor_cofre is not None:
            mensaje += f"\nMejor cofre: {self.juego.mejor_cofre.nombre}"
        messagebox.showinfo("Fin del juego", mensaje)
        self.master.destroy()


def main() -> None:
    raiz = tk.Tk()
    raiz.title("El Cazador de Contraseñas")
    raiz.resizable(False, False)
    VentanaCazador(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()