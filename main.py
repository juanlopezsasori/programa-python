#Realizado por Juan David Lopez Toro
#Tarea 5
#Profesor: Fernando Rojas Rojas
# Constantes
LIMITE_BONO = 5000
MESES = ["enero", "febrero", "marzo", "abril"]
BLUE_BG = "\033[44m"
RESET = "\033[0m"

# Variables y estructuras de datos
VENTAS_POR_MES = {
    "enero": 1500,
    "febrero": 2200,
    "marzo": 1800,
}


def print_blue(text=""):
    """Imprime texto con fondo azul."""
    print(f"{BLUE_BG}{text}{RESET}")


def solicitar_datos():
    """Solicita el nombre y las ventas del vendedor."""
    nombre_vendedor = input(f"{BLUE_BG}Ingrese su nombre: {RESET}")

    try:
        ventas_abril = float(input(f"{BLUE_BG}Ingrese las ventas de abril: {RESET}"))
    except ValueError:
        print_blue("Entrada inválida, usando 0.")
        ventas_abril = 0.0

    return nombre_vendedor, ventas_abril


def agregar_ventas(datos_actuales, mes, monto):
    """Agrega una venta a un mes específico."""
    datos_actuales[mes] = monto
    return datos_actuales


def revisar_bono(total_ventas, limite):
    """Calcula si el vendedor califica para bono."""
    if total_ventas >= limite:
        return total_ventas / limite

    return 0


# Ejecución principal
continuar = True

while continuar:
    vendedor, ventas_abril = solicitar_datos()
    VENTAS_POR_MES = agregar_ventas(VENTAS_POR_MES, "abril", ventas_abril)

    ventas_array = [VENTAS_POR_MES[mes] for mes in MESES]
    total_anual = sum(ventas_array)
    bono = revisar_bono(total_anual, LIMITE_BONO)

    print_blue(f"\nResumen de ventas para {vendedor}:")
    for mes in MESES:
        print_blue(f"- {mes}: {VENTAS_POR_MES[mes]}")

    print_blue(f"Total anual: {total_anual}")

    if bono > 0:
        print_blue(f"¡Felicidades! Gana un bono de: {bono}")
    elif total_anual == LIMITE_BONO:
        print_blue("Casi alcanzas el bono, sigue así.")
    else:
        print_blue("Siga esforzándose para el bono.")

    respuesta = input(f"{BLUE_BG}\n¿Desea realizar otra consulta? (s/n): {RESET}").strip().lower()
    continuar = respuesta == "s"

print_blue("Se han finalizado las consultas")