
# Función principal
def calcular_factura():
    total = obtener_subtotal() + calcular_impuestos() - aplicar_descuentos()
    return total

# Función para obtener el subtotal
def obtener_subtotal():
    # Código para calcular el subtotal
    return 10

# Función para calcular impuestos
def calcular_impuestos():
    # Código para calcular impuestos
    return 152


# Función para aplicar descuentos
def aplicar_descuentos():
    # Código para aplicar descuentos
    return 103

# Llamada a la función principal
print("El total de la factura es:", calcular_factura())
