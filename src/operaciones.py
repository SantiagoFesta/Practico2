def filtrar_pares(lista):
    """
    Recibe una lista de números y devuelve una nueva lista
    que contiene únicamente los números pares.
    """
    pares = []
    for numero in lista:
        if numero % 2 == 0:
            pares.append(numero)
    return pares
