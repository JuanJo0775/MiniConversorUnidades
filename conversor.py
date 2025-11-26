from constantes import (
    TITULO_LONGITUD, OPCION_1_LONG, OPCION_2_LONG,
    MSG_SELECCIONE_LONG, MSG_INGRESE_METROS, MSG_INGRESE_KM,
    MSG_RESULTADO, MSG_INVALIDA,

    TITULO_VELOCIDAD, OPCION_1_VEL, OPCION_2_VEL,
    MSG_SELECCIONE_VEL, MSG_INGRESE_KMH, MSG_INGRESE_MS
)


# ================== FUNCIONES ======================

def convertir_longitud():
    print(TITULO_LONGITUD)
    print(OPCION_1_LONG)
    print(OPCION_2_LONG)

    opcion = input(MSG_SELECCIONE_LONG)

    if opcion == "1":
        metros = float(input(MSG_INGRESE_METROS))
        print(MSG_RESULTADO, metros / 1000, "km")

    elif opcion == "2":
        km = float(input(MSG_INGRESE_KM))
        print(MSG_RESULTADO, km * 1000, "m")

    else:
        print(MSG_INVALIDA)


def convertir_velocidad():
    print(TITULO_VELOCIDAD)
    print(OPCION_1_VEL)
    print(OPCION_2_VEL)

    opcion = input(MSG_SELECCIONE_VEL)

    if opcion == "1":
        kmh = float(input(MSG_INGRESE_KMH))
        print(MSG_RESULTADO, kmh / 3.6, "m/s")

    elif opcion == "2":
        ms = float(input(MSG_INGRESE_MS))
        print(MSG_RESULTADO, ms * 3.6, "km/h")

    else:
        print(MSG_INVALIDA)


def main():
    print("=== CONVERSOR DE UNIDADES (Python) ===")
    print("1. Conversión de Longitud")
    print("2. Conversión de Velocidad")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        convertir_longitud()
    elif opcion == "2":
        convertir_velocidad()
    else:
        print(MSG_INVALIDA)


if __name__ == "__main__":
    main()
