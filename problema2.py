# 
# FASE 5 - EVALUACIÓN FINAL POA
# Problema 2 - Menú de Restaurante

# Matriz del Menú
menu = [
    ["Hamburguesa", "Comida Rapida", 25000],
    ["Pizza", "Comida Rapida", 32000],
    ["Ensalada Cesar", "Saludable", 18000],
    ["Sushi", "Gourmet", 45000],
    ["Pasta Alfredo", "Italiana", 28000],
    ["Filete de Res", "Gourmet", 55000]
]  

# Variables de promoción
categoria_objetivo = "Gourmet"
umbral_precio = 30000
descuento = 0.15

# Función para calcular precio final
def calcular_precio_final(categoria, precio_base):

    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final

# Mostrar resulatados
print("========= MENÚ DEL RESTAURANTE =========")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("----------------------------------")
    print("Producto:", nombre)
    print("Categoria:", categoria)
    print("Precio Base: $", precio_base)
    print("Precio Final: $", precio_final)

print("----------------------------------")
print("Promoción aplicada correctamente")    
