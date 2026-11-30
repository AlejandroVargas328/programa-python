# Solución Problema 2 - Fase 5
# Aplicación de promoción en menú de restaurante

# ==================== DATOS INICIALES ====================
# Matriz con al menos 6 productos de diferentes categorías
# Formato: [Nombre del producto, Categoría, Precio base]
menu = [
    ["Hamburguesa Clásica", "Comidas", 18000],
    ["Pizza Margarita", "Comidas", 22000],
    ["Ensalada César", "Entradas", 15000],
    ["Limonada Natural", "Bebidas", 6000],
    ["Coca-Cola", "Bebidas", 4500],
    ["Brownie con Helado", "Postres", 12000],
    ["Cheesecake", "Postres", 16000],
    ["Papas a la Francesa", "Entradas", 8000]
]

# Parámetros de la promoción
CATEGORIA_OBJETIVO = "Postres"
UMBRAL_PRECIO = 10000
DESCUENTO = 0.15

# ==================== FUNCIÓN ====================
def calcular_precio_final(categoria, precio_base):
    """
    Calcula el precio final aplicando el 15% de descuento
    si el producto pertenece a la categoría objetivo
    y su precio base es mayor al umbral establecido.
    """
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return precio_base * (1 - DESCUENTO)
    else:
        return precio_base

# ==================== PROGRAMA PRINCIPAL ====================
print("=" * 70)
print("INFORME DE PROMOCIÓN - MENÚ DEL RESTAURANTE")
print("=" * 70)
print(f"Categoría con descuento: {CATEGORIA_OBJETIVO}")
print(f"Umbral de precio: ${UMBRAL_PRECIO:,.0f}")
print(f"Descuento aplicado: {DESCUENTO * 100:.0f}%")
print("=" * 70)
print(f"{'Producto':<25} {'Categoría':<12} {'Precio Base':>15} {'Precio Final':>15}")
print("-" * 70)

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    precio_final = calcular_precio_final(categoria, precio_base)
    
    print(f"{nombre:<25} {categoria:<12} ${precio_base:>13,.0f} ${precio_final:>13,.0f}")

print("=" * 70)
print("Fin del informe")