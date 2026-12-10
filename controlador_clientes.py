from typing import Any

from cliente import Cliente
from lector_datos import LectorDatos
from memoria_programa import MemoriaPrograma


class ControladorClientes:
    """Coordina la carga de datos (LectorDatos) y las consultas sobre la memoria."""

    def __init__(
        self, lector_datos: LectorDatos, memoria: MemoriaPrograma | None = None
    ) -> None:
        self.lector_datos = lector_datos
        # Lista de clientes válidos en RAM (implementada por MemoriaPrograma).
        self.memoria = memoria if memoria is not None else MemoriaPrograma()
        self.errores_omitidos: list[dict[str, Any]] = []
        self.datos_cargados = False

    def coordinarCarga(self, ruta_archivo: str) -> list[dict[str, Any]]:
        """Valida el CSV, guarda los clientes válidos en memoria y retorna los errores.

        Puede lanzar FileNotFoundError o ValueError (CSV vacío / columnas faltantes),
        que la interfaz se encarga de mostrar al usuario.
        """
        clientes_validos, advertencias = self.lector_datos.validar_datos(ruta_archivo)
        self.memoria.reemplazar_datos_validos(clientes_validos)
        self.errores_omitidos = list(advertencias)
        self.datos_cargados = True
        return self.errores_omitidos

    def totalClientes(self) -> int:
        return len(self.memoria.obtener_todos())

    def listarPorCiudad(self, ciudad: str) -> list[Cliente]:
        return self.memoria.filtrar_por_ciudad(ciudad)

    def buscarPorId(self, id_buscado: str | int) -> Cliente | None:
        return self.memoria.buscar_por_id(id_buscado)

    def listarOrdenadoPorEdad(self, descendente: bool = False) -> list[Cliente]:
        # obtener_todos() devuelve una copia, así que no se altera el orden en RAM.
        return sorted(
            self.memoria.obtener_todos(),
            key=lambda c: (c.edad, c.id),
            reverse=descendente,
        )
