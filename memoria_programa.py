from cliente import Cliente


class MemoriaPrograma:
    """Almacenamiento temporal en RAM (sin persistencia en disco)."""

    def __init__(self) -> None:
        self._clientes: list[Cliente] = []
        self._indice_por_id: dict[int, Cliente] = {}

    def reemplazar_datos_validos(self, lista_clientes_validos: list[Cliente]) -> bool:
        self._clientes = list(lista_clientes_validos)
        self._indice_por_id = {c.id: c for c in self._clientes}
        return True

    def filtrar_por_ciudad(self, ciudad: str) -> list[Cliente]:
        objetivo = " ".join(ciudad.strip().split()).casefold()
        if not objetivo:
            return []
        return [c for c in self._clientes if c.ciudad.casefold() == objetivo]

    def buscar_por_id(self, id_cliente: str | int) -> Cliente | None:
        # En Python bool hereda de int, así que se descarta explícitamente.
        if isinstance(id_cliente, bool):
            return None

        if isinstance(id_cliente, int):
            clave = id_cliente
        elif isinstance(id_cliente, str):
            texto = id_cliente.strip()
            if not texto.isdigit():
                return None
            clave = int(texto)
        else:
            return None

        return self._indice_por_id.get(clave)

    def obtener_todos(self) -> list[Cliente]:
        # Devuelve una copia para que el ordenamiento del controlador no altere la RAM.
        return list(self._clientes)
