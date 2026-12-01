"""
Curso: Fundamentos de Programación (213022) - UNAD
Fase 5: Evaluación Final POA
Problema 3: Herramienta de control y reabastecimiento de inventario.
Autor: JHON ALEXANDER MARULANDA TRIVIÑO
Grupo: 213022_1092
"""


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad exacta de unidades a pedir para un artículo.
    Si el stock actual es menor que el stock mínimo requerido, retorna la
    diferencia; de lo contrario, retorna cero.
    """
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0
    return cantidad_pedir


def generar_reporte_inventario(matriz_inventario: list) -> None:
    """
    Recorre la matriz de inventario mediante un ciclo repetitivo y muestra
    el nombre de cada artículo junto con la cantidad exacta a solicitar.
    """
    print("=" * 56)
    print("       REPORTE DE REABASTECIMIENTO DE INVENTARIO        ")
    print("=" * 56)
    print(f"{'Artículo':<30} | {'Cantidad a pedir':>20}")
    print("-" * 56)

    for fila in matriz_inventario:
        codigo = fila[0]
        nombre_articulo = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad_solicitar = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre_articulo:<30} | {cantidad_solicitar:>11} unidades")

    print("=" * 56)


def main() -> None:
    """
    Procedimiento principal que inicializa la matriz con al menos 5 artículos
    y ejecuta la generación del reporte de inventario.
    """
    inventario = [
        ["ART-001", "Teclado Mecánico USB", 12, 20],
        ["ART-002", "Mouse Inalámbrico Óptico", 35, 30],
        ["ART-003", "Monitor LED 24 Pulgadas", 8, 15],
        ["ART-004", "Cable HDMI 2.0 (2m)", 50, 50],
        ["ART-005", "Memoria USB 64GB", 14, 25],
        ["ART-006", "Diadema con Micrófono", 5, 10]
    ]

    generar_reporte_inventario(inventario)


if __name__ == "__main__":
    main()
