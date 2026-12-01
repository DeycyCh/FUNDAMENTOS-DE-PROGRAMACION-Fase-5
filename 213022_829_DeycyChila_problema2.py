# Crear la matriz del menú:
menu = [
    ["Hamburguesa", "Comidas", 18000],    
    ["Pizza personal", "Comidas", 15000],    
    ["Jugo natural", "Bebidas", 12000],    
    ["Gaseosa familiar", "Bebidas", 14000],    
    ["Ensalada de frutas", "Postres", 9000],    
    ["Helado", "Postres", 8000]
 ]

 # Definir los datos de la promoción
categoria_objetivo = "Bebidas"
umbral = 10000
descuento = 0.15

# Función para calcular el precio final
def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base
    return precio_final

# Mostrar el menú original y calcular los precios
print("========================================")
print("       MENU DEL RESTAURANTE")
print("========================================")
print("Promoción: 15 (%) de descuento en Bebidas")
print("Aplica para precios mayores a $10.000")
print("----------------------------------------")

# Recorrer la matriz original
for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
     
# Calcular el precio final
    precio_final = calcular_precio_final(categoria, precio_base)

# Formatear los precios en pesos colombianos
    base_formateado = f"${precio_base:,.0f}".replace(",", ".")
    final_formateado = f"${precio_final:,.0f}".replace(",", ".")
    
# Mostrar la información del producto
    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio base:", base_formateado)
    print("Precio final:", final_formateado)
    print("----------------------------------------")
print("Fin del programa.")