def calcular_descuento(monto_total, porcentaje_descuento=10):
    """
    Calcula el descuento aplicado a un monto total de compra.
    Args:
        monto_total (float): El monto total de la compra.
        porcentaje_descuento (int, optional): Porcentaje de descuento. Por defecto 10.
    Returns:
        float: El monto del descuento calculado.
    """
    descuento_calculado = monto_total * (porcentaje_descuento / 100)
    return descuento_calculado

def main():
    """
    Función principal para demostrar el uso de la función calcular_descuento.
    """
    monto_compra_ejemplo = 500

    # Llamada 1: Usando el descuento predeterminado (10%)
    descuento_1 = calcular_descuento(monto_compra_ejemplo)
    monto_final_1 = monto_compra_ejemplo - descuento_1
    
    print("--- Ejemplo 1: Descuento predeterminado (10%) ---")
    print(f"Monto de la compra: ${monto_compra_ejemplo:.2f}")
    print(f"Monto del descuento: ${descuento_1:.2f}")
    print(f"Monto final a pagar: ${monto_final_1:.2f}")

    print("-" * 40)

    # Llamada 2: Usando un descuento personalizado (15%)
    porcentaje_personalizado = 15
    descuento_2 = calcular_descuento(monto_compra_ejemplo, porcentaje_personalizado)
    monto_final_2 = monto_compra_ejemplo - descuento_2
    
    print("--- Ejemplo 2: Descuento personalizado (15%) ---")
    print(f"Monto de la compra: ${monto_compra_ejemplo:.2f}")
    print(f"Monto del descuento: ${descuento_2:.2f}")
    print(f"Monto final a pagar: ${monto_final_2:.2f}")

# Esto asegura que el código solo se ejecute cuando el script es llamado directamente
if __name__ == "__main__":
    main()