# PROGRAMA: SISTEMA DE CONTROL DE INVENTARIO
# Curso: Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA
# Problema 3: Reabastecimiento de inventario

# Matriz: [codigo, nombre, stock_actual, stock_minimo]
inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 25, 20],
    ["A003", "Monitor", 4, 10],
    ["A004", "Audifonos", 12, 12],
    ["A005", "Webcam", 3, 8]
]


def calcular_reabastecimiento(stock_actual, stock_minimo):
    """Calcula las unidades necesarias para alcanzar el stock minimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_inventario():
    """Recorre el inventario y presenta el informe de reabastecimiento."""
    print("=" * 58)
    print("             SISTEMA DE CONTROL DE INVENTARIO")
    print("=" * 58)
    print(f"{'CODIGO':<10}{'ARTICULO':<16}{'STOCK':>8}{'MINIMO':>9}{'PEDIR':>9}")
    print("-" * 58)

    total_solicitar = 0

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_reabastecimiento(
            stock_actual, stock_minimo
        )
        total_solicitar += cantidad

        print(
            f"{codigo:<10}{nombre:<16}{stock_actual:>8}"
            f"{stock_minimo:>9}{cantidad:>9}"
        )

    print("-" * 58)
    print("Total de unidades por solicitar:", total_solicitar)
    print("=" * 58)


# Ejecucion principal
mostrar_inventario()
