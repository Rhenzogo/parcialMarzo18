# Ejercicio 1 - Calculadora de Descuentos

## Lógica del Diagrama de Flujo

A continuación se presenta el diagrama de flujo diseñado con Mermaid que representa la lógica para calcular el precio final del videojuego, tomando en cuenta las condiciones de descuentos.

```mermaid
flowchart TD
    Inicio([Inicio]) --> Entrada[/Leer precio, esVIP/]
    
    Entrada --> Condicion1{¿precio >= 500?}
    
    Condicion1 -- Sí --> Descuento1[precio = precio - precio * 0.10\n10% de descuento]
    Condicion1 -- No --> Condicion2
    
    Descuento1 --> Condicion2{¿esVIP == Sí?}
    
    Condicion2 -- Sí --> Descuento2[precio = precio - precio * 0.15\n15% de descuento adicional]
    Condicion2 -- No --> Salida
    
    Descuento2 --> Salida[/Mostrar precio final/]
    Salida --> Fin([Fin])
```

### Explicación del flujo:
1. **Inicio**: El sistema inicia la ejecución.
2. **Entrada de datos**: Se solicita al cajero/usuario que ingrese dos valores:
   - `precio`: El costo original del videojuego.
   - `esVIP`: Un valor "Sí" o "No" indicando si el cliente cuenta con membresía VIP.
3. **Primera Condición (Descuento por monto)**: 
   - Se evalúa si el `precio >= 500`.
   - Si se cumple la condición, al precio actual se le reduce un 10%.
   - Si no se cumple, el precio se mantiene igual y se pasa a la siguiente evaluación.
4. **Segunda Condición (Descuento VIP)**:
   - Se evalúa si la variable `esVIP == "Sí"`.
   - Si se cumple, se hace un descuento adicional del 15% sobre el valor actual del precio (ya sea que haya sido rebajado en el paso anterior o siga siendo el original).
   - Si no se cumple, el precio ya no sufre modificaciones.
5. **Salida**: Se muestra en pantalla el `precio` final a pagar.
6. **Fin**: Termina el proceso finalizando la venta.
