from src.operaciones import filtrar_pares

if __name__ == "__main__":
    lista_ejemplo = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    resultado = filtrar_pares(lista_ejemplo)
    print("Ejecutando desde main.py:")
    print(f"Lista original: {lista_ejemplo}")
    print(f"Números pares: {resultado}")
