def count_occurrences(data, target):
    """
    Cuenta cuántas veces aparece 'target' en 'data'.

    Args:
        data (list o str): La lista o texto donde buscar.
        target: El elemento que queremos contar.

    Returns:
        int: Número de ocurrencias.
    """
    return data.count(target)


# Bloque de prueba opcional
if __name__ == "__main__":
    # Ejemplo con lista
    lista = [1, 2, 2, 3, 2, 4]
    print(count_occurrences(lista, 2))  # Debe imprimir 3

    # Ejemplo con texto
    texto = "banana"
    print(count_occurrences(texto, "a"))  # Debe imprimir 3
    