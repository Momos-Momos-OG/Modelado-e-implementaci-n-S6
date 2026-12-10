from controlador_clientes import ControladorClientes
from interfaz import Interfaz
from lector_datos import LectorDatos


def main() -> None:
    lector = LectorDatos()
    controlador = ControladorClientes(lector)
    interfaz = Interfaz(controlador)
    interfaz.iniciar_menu()


if __name__ == "__main__":
    main()
