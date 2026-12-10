from pathlib import Path

from lector_datos import LectorDatos
from memoria_programa import MemoriaPrograma


def main() -> None:
    ruta_csv = Path(__file__).resolve().parent / "clientes.csv"
    lector = LectorDatos()
    memoria = MemoriaPrograma()

    clientes_validos, advertencias = lector.validar_datos(str(ruta_csv))
    confirmado = memoria.reemplazar_datos_validos(clientes_validos)

    print(f"Carga en RAM confirmada: {confirmado}")
    print(f"Registros válidos: {len(clientes_validos)}")
    print(f"Advertencias: {len(advertencias)}")

    print("\nEjemplos de advertencias:")
    for adv in advertencias[:3]:
        print(f"  Línea {adv['linea']}: {adv['motivo']} -> {adv['fila']}")

    id_prueba = clientes_validos[0].id
    encontrado = memoria.buscar_por_id(id_prueba)
    no_encontrado = memoria.buscar_por_id(999999)
    print(f"\nBúsqueda ID {id_prueba}: {encontrado}")
    print(f"Búsqueda ID 999999: {no_encontrado}")

    por_ciudad = memoria.filtrar_por_ciudad("  qUiTo  ")
    print(f"\nClientes en Quito: {len(por_ciudad)}")
    for c in por_ciudad[:3]:
        print(f"  {c}")

    todos = memoria.obtener_todos()
    print(f"\nTotal devuelto por obtener_todos(): {len(todos)}")

    assert confirmado is True
    assert len(clientes_validos) == 945
    assert len(advertencias) == 105
    assert encontrado is not None and encontrado.id == id_prueba
    assert no_encontrado is None
    assert len(todos) == len(clientes_validos)
    print("\nPruebas OK.")


if __name__ == "__main__":
    main()
