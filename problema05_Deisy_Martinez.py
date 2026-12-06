UMBRAL_HORAS = 40
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]


def crear_matriz():
    """Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]."""
    return [
        ["Ana",    8, 8, 9, 8, 8],
        ["Luis",   9, 10, 9, 8, 9],
        ["Marta",  7, 8, 8, 7, 8],
        ["Carlos", 8, 8, 8, 8, 8],
    ]


def validar_horas(horas):
    """Retorna True si las horas son números entre 0 y 24."""
    for h in horas:
        if not isinstance(h, (int, float)) or h < 0 or h > 24:
            return False
    return True


def calcular_total_y_clasificar(registro):
    """Recibe [nombre, L, M, X, J, V] y retorna (total, clasificación)."""
    horas = registro[1:]
    if not validar_horas(horas):
        raise ValueError(f"Horas inválidas para {registro[0]}")

    total = 0
    for h in horas:
        total += h

    if total > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total, clasificacion


def mostrar_informe(matriz):
    print("\n=== INFORME DE HORAS SEMANALES ===")
    for registro in matriz:
        try:
            total, clasificacion = calcular_total_y_clasificar(registro)
            print(f"Recurso: {registro[0]:<8} | Total: {total:>3} h | {clasificacion}")
        except ValueError as error:
            print(f"Error: {error}")


def main():
    matriz = crear_matriz()
    mostrar_informe(matriz)


if __name__ == "__main__":
    main()