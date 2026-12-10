import csv
import re
from typing import Any

from cliente import Cliente


class LectorDatos:
    COLUMNAS_OBLIGATORIAS = ("id", "nombre", "ciudad", "edad", "correo")
    EDAD_MIN = 1
    EDAD_MAX = 120
    _REGEX_CORREO = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")

    def __init__(self) -> None:
        self.advertencias: list[dict[str, Any]] = []
        self._ids_vistos: set[int] = set()

    def validar_datos(
        self, ruta_archivo: str
    ) -> tuple[list[Cliente], list[dict[str, Any]]]:
        """Lee el CSV en modo solo lectura y separa registros válidos de advertencias."""
        self.advertencias = []
        self._ids_vistos = set()
        lista_clientes_validos: list[Cliente] = []

        with open(ruta_archivo, mode="r", encoding="utf-8", newline="") as archivo:
            lector = csv.DictReader(archivo, delimiter=",")
            if not lector.fieldnames:
                raise ValueError("El archivo CSV está vacío o no tiene encabezados.")

            faltantes = [c for c in self.COLUMNAS_OBLIGATORIAS if c not in lector.fieldnames]
            if faltantes:
                raise ValueError(f"Faltan columnas obligatorias en el CSV: {faltantes}")

            for numero_linea, fila in enumerate(lector, start=2):
                es_valido, motivo = self.validar_atributos(fila)
                if es_valido:
                    cliente = self.normalizar_cliente(fila)
                    self._ids_vistos.add(cliente.id)
                    lista_clientes_validos.append(cliente)
                else:
                    self.registrar_advertencia(numero_linea, fila, motivo)

        return lista_clientes_validos, self.advertencias

    def validar_atributos(self, fila: dict[str, Any]) -> tuple[bool, str]:
        if None in fila:
            return False, "Fila corrupta: columnas adicionales no esperadas."

        for col in self.COLUMNAS_OBLIGATORIAS:
            if col not in fila or fila[col] is None:
                return False, f"Fila corrupta: falta la columna '{col}'."

        id_str = str(fila["id"]).strip()
        if not id_str:
            return False, "El campo 'id' está vacío."
        if not id_str.isdigit():
            return False, f"ID no numérico: '{id_str}'."

        id_val = int(id_str)
        if id_val <= 0:
            return False, f"ID inválido: {id_val}."
        if id_val in self._ids_vistos:
            return False, f"ID duplicado: {id_val}."

        nombre = str(fila["nombre"]).strip()
        if not nombre or not any(ch.isalpha() for ch in nombre):
            return False, f"Nombre inválido: '{nombre}'."

        ciudad = str(fila["ciudad"]).strip()
        if not ciudad or not any(ch.isalpha() for ch in ciudad):
            return False, f"Ciudad inválida: '{ciudad}'."

        edad_str = str(fila["edad"]).strip()
        if not edad_str:
            return False, "El campo 'edad' está vacío."
        try:
            edad = int(edad_str)
        except ValueError:
            return False, f"Edad no numérica: '{edad_str}'."

        if not (self.EDAD_MIN <= edad <= self.EDAD_MAX):
            return False, f"Edad fuera de rango ({self.EDAD_MIN}-{self.EDAD_MAX}): {edad}."

        correo = str(fila["correo"]).strip()
        if not correo or not self._REGEX_CORREO.match(correo):
            return False, f"Correo inválido: '{correo}'."

        return True, ""

    def normalizar_cliente(self, fila: dict[str, Any]) -> Cliente:
        return Cliente(
            id=int(str(fila["id"]).strip()),
            nombre=" ".join(str(fila["nombre"]).strip().split()).title(),
            ciudad=" ".join(str(fila["ciudad"]).strip().split()).title(),
            edad=int(str(fila["edad"]).strip()),
            correo=str(fila["correo"]).strip().lower(),
        )

    def registrar_advertencia(
        self, numero_linea: int, fila: dict[str, Any], motivo: str
    ) -> None:
        self.advertencias.append(
            {
                "linea": numero_linea,
                "motivo": motivo,
                "fila": dict(fila),
            }
        )
