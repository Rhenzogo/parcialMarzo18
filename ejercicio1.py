def calcular_precio_final():
    print("--- Calculadora de Tienda de Videojuegos ---")
    
    # Solicitar precio al usuario
    try:
        precio_original = float(input("Ingresa el precio original del videojuego (en Q): "))
    except ValueError:
        print("Error: Por favor ingresa un número válido.")
        return

    # Solicitar estado de membresía VIP
    es_vip = input("¿El cliente es miembro VIP? (Sí/No): ").strip().lower()

    # Empezamos asumiendo que el precio final es el precio original
    precio_final = precio_original

    # Primera condición: Descuento del 10% si el precio es mayor o igual a Q500
    if precio_final >= 500:
        descuento1 = precio_final * 0.10
        precio_final -= descuento1
        print(f"-> Aplica descuento por monto (10%): -Q{descuento1:.2f}")

    # Segunda condición: Descuento ADICIONAL del 15% si es miembro VIP
    if es_vip in ['sí', 'si', 's']:
        descuento2 = precio_final * 0.15
        precio_final -= descuento2
        print(f"-> Aplica descuento VIP adicional (15%): -Q{descuento2:.2f}")

    # Resultado final
    print("-" * 45)
    print(f"El precio final a pagar es: Q{precio_final:.2f}")

if __name__ == "__main__":
    calcular_precio_final()
