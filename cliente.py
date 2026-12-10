from dataclasses import dataclass


@dataclass
class Cliente:
    id: int
    nombre: str
    ciudad: str
    edad: int
    correo: str
