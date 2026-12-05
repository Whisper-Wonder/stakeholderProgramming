stock = 10
def pedir_numero(mensaje):
    """Pide un número entero mayor que 0."""
    while True:
        texto = input(mensaje).strip()
        if texto.isdigit() and int(texto) > 0:
            return int(texto)
        print("Escriba un número entero mayor que 0.")


def pedir_pago():
    """Pide S (aprobado) o N (no aprobado)."""
    while True:
        pago = input("Pago aprobado? Escriba S o N: ").strip().upper()
        if pago in ("S", "N"):
            return pago
        print("Escriba solo S o N.")


def main():
    global stock

    cantidad = pedir_numero("Cuantas unidades desea? ")
    print("PEDIDO RECIBIDO - NOTIFICACION AL CLIENTE")

    # Verificación de stock
    if cantidad > stock:
        print(f"SIN STOCK - NO CONTINUA (disponible: {stock})")
        return

    # Pago
    pago = pedir_pago()
    if pago == "S":
        stock -= cantidad
        enviar = 1
        print("ENVIAR - DESPACHO")
        print(f"Stock restante: {stock}")
    else:
        enviar = 0
        print("NO ENVIAR - SALE DE PAGOS")

    print(f"enviar = {enviar}")


if __name__ == "__main__":
    main()