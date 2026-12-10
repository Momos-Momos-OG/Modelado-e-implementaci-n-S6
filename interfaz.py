from typing import Any

from cliente import Cliente
from controlador_clientes import ControladorClientes


class Interfaz:
    """Menú interactivo en consola."""

    RUTA_POR_DEFECTO = "clientes.csv"

    def __init__(self, controlador: ControladorClientes) -> None:
        self.controlador = controlador

    # ------------------------------------------------------------------ menú
    def iniciar_menu(self) -> None:
        opciones = {
            "1": self.opcion_cargar_archivo,
            "2": self.opcion_buscar_por_id,
            "3": self.opcion_listar_por_ciudad,
            "4": self.opcion_listar_por_edad,
        }
        while True:
            self.mostrar_menu()
            opcion = input("Seleccione una opción: ").strip()
            if opcion == "5":
                print("\n¡Hasta luego!")
                break
            accion = opciones.get(opcion)
            if accion is None:
                print("\n[!] Opción inválida. Intente de nuevo.")
                continue
            accion()

    def mostrar_menu(self) -> None:
        print("\n" + "=" * 40)
        print("      SISTEMA DE GESTIÓN DE CLIENTES")
        print("=" * 40)
        print("1. Cargar archivo")
        print("2. Buscar por ID")
        print("3. Listar por ciudad")
        print("4. Listar ordenados por edad")
        print("5. Salir")
        print("-" * 40)

    # -------------------------------------------------------------- opciones
    def opcion_cargar_archivo(self) -> None:
        ruta = input(
            f"Ruta del archivo CSV [Enter = {self.RUTA_POR_DEFECTO}]: "
        ).strip().strip('"')
        ruta = ruta or self.RUTA_POR_DEFECTO
        try:
            errores = self.controlador.coordinarCarga(ruta)
        except FileNotFoundError:
            print(f"\n[!] No se encontró el archivo: {ruta}")
            return
        except (ValueError, UnicodeDecodeError) as e:
            print(f"\n[!] Error al leer el archivo: {e}")
            return

        print(f"\n[OK] Archivo cargado: {ruta}")
        print(f"     Clientes válidos en memoria: {self.controlador.totalClientes()}")
        print(f"     Registros omitidos: {len(errores)}")
        if errores and self._confirmar("¿Desea ver los registros omitidos? (s/n): "):
            self.mostrarErroresOmitidos(errores)

    def opcion_buscar_por_id(self) -> None:
        if not self._verificar_carga():
            return
        id_buscado = input("Ingrese el ID a buscar: ").strip()
        if not id_buscado.isdigit():
            print("\n[!] El ID debe ser un número entero positivo.")
            return
        cliente = self.controlador.buscarPorId(id_buscado)
        if cliente is None:
            print(f"\nNo existe un cliente con ID {id_buscado}.")
        else:
            print("\nCliente encontrado:")
            self.mostrar_clientes([cliente])

    def opcion_listar_por_ciudad(self) -> None:
        if not self._verificar_carga():
            return
        ciudad = input("Ingrese la ciudad: ").strip()
        if not ciudad:
            print("\n[!] Debe ingresar una ciudad.")
            return
        clientes = self.controlador.listarPorCiudad(ciudad)
        if not clientes:
            print(f"\nNo hay clientes registrados en '{ciudad}'.")
            return
        print(f"\nClientes en {clientes[0].ciudad}: {len(clientes)}")
        self.mostrar_clientes(clientes)

    def opcion_listar_por_edad(self) -> None:
        if not self._verificar_carga():
            return
        descendente = self._confirmar("¿Orden descendente? (s/n): ")
        clientes = self.controlador.listarOrdenadoPorEdad(descendente)
        orden = "descendente" if descendente else "ascendente"
        print(f"\nClientes ordenados por edad ({orden}): {len(clientes)}")
        self.mostrar_clientes(clientes)

    # ------------------------------------------------------------ impresión
    def mostrar_clientes(self, clientes: list[Cliente]) -> None:
        encabezado = f"{'ID':>6} | {'NOMBRE':<25} | {'CIUDAD':<15} | {'EDAD':>4} | CORREO"
        print("-" * len(encabezado) + "-" * 25)
        print(encabezado)
        print("-" * len(encabezado) + "-" * 25)
        for c in clientes:
            print(
                f"{c.id:>6} | {c.nombre[:25]:<25} | {c.ciudad[:15]:<15} | "
                f"{c.edad:>4} | {c.correo}"
            )
        print("-" * len(encabezado) + "-" * 25)

    def mostrarErroresOmitidos(self, errores: list[dict[str, Any]]) -> None:
        print(f"\nRegistros omitidos ({len(errores)}):")
        print("-" * 70)
        for err in errores:
            print(f"  Línea {err['linea']:>5}: {err['motivo']}")
        print("-" * 70)

    # ------------------------------------------------------------- helpers
    def _verificar_carga(self) -> bool:
        if not self.controlador.datos_cargados:
            print("\n[!] Primero debe cargar un archivo (opción 1).")
            return False
        return True

    @staticmethod
    def _confirmar(mensaje: str) -> bool:
        return input(mensaje).strip().lower() in ("s", "si", "sí")
