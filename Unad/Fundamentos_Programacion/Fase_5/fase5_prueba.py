# Columnas predeterminadas
columnas = ["Nombre del Producto", "Categoría", "Precio Base"]
num_columnas = len(columnas)

# Variables globales para estadísticas
total_pedidos = 0
total_cancelados = 0
acumulado_ventas = 0.0

# Matriz inicializada con 3 categorías y 6 productos por categoría (total 18 productos predeterminados)
matriz = [
    # Categoría: Entrada
    ["Empanadas de Carne", "Entrada", "3500"],
    ["Papas Criollas", "Entrada", "4000"],
    ["Deditos de Queso", "Entrada", "3000"],
    ["Sopa del Día", "Entrada", "5000"],
    ["Aros de Cebolla", "Entrada", "4500"],
    ["Bruschetta de Tomate", "Entrada", "5500"],

    # Categoría: Plato Fuerte
    ["Bandeja Paisa", "Plato Fuerte", "25000"],
    ["Arroz Con Pollo", "Plato Fuerte", "18000"],
    ["Ajiaco Santaferreño", "Plato Fuerte", "22000"],
    ["Lomo al Trapo", "Plato Fuerte", "32000"],
    ["Hamburguesa Artesanal", "Plato Fuerte", "16500"],
    ["Pasta Alfredo", "Plato Fuerte", "19000"],

    # Categoría: Postres
    ["Flan de Caramelo", "Postres", "6000"],
    ["Tres Leches", "Postres", "7000"],
    ["Brownie con Helado", "Postres", "8500"],
    ["Cheesecake de Limón", "Postres", "9000"],
    ["Arroz con Leche", "Postres", "5000"],
    ["Ensalada de Frutas", "Postres", "6500"]
]

def mostrar_productos():
    if not matriz:
        print("\n[!] No hay productos registrados todavía.")
    else:
        print("\n--- LISTA DE PRODUCTOS (ORGANIZADOS POR CATEGORÍA) ---")
        print(f"{columnas[0]:<25} | {columnas[1]:<15} | {columnas[2]:<12}")
        print("-" * 60)

        # Definimos el orden deseado de las categorías
        orden_categorias = ["Entrada", "Plato Fuerte", "Postres"]

        # Mostramos primero los productos que pertenecen a las categorías del orden definido
        for cat in orden_categorias:
            for fila in matriz:
                if fila[1] == cat:
                    print(f"{fila[0]:<25} | {fila[1]:<15} | {fila[2]:<12}")

        # Por si se ingresa una categoría diferente a las predeterminadas en el futuro
        for fila in matriz:
            if fila[1] not in orden_categorias:
                print(f"{fila[0]:<25} | {fila[1]:<15} | {fila[2]:<12}")

def crear_producto():
    print("\n--- REGISTRAR NUEVO PRODUCTO ---")

    # Categorías predeterminadas exigidas
    categorias_predeterminadas = ["Entrada", "Plato Fuerte", "Postres"]

    print("\nSeleccione una categoría para el nuevo producto:")
    for indice, cat in enumerate(categorias_predeterminadas):
        print(f"{indice + 1}. {cat}")

    try:
        opcion_cat = int(input("Selecciona una opción (número): ")) - 1
        if opcion_cat < 0 or opcion_cat >= len(categorias_predeterminadas):
            print("\n[!] Opción de categoría no válida. Registro cancelado.")
            return
    except ValueError:
        print("\n[!] Entrada inválida. Registro cancelado.")
        return

    categoria_seleccionada = categorias_predeterminadas[opcion_cat]

    # Solicitar nombre del producto y precio
    nombre = input("Digite el nombre del producto: ").strip()
    if not nombre:
        print("\n[!] El nombre no puede estar vacío. Registro cancelado.")
        return

    precio = input("Digite el precio base del producto: ").strip()
    if not precio:
        print("\n[!] El precio no puede estar vacío. Registro cancelado.")
        return

    # Agregar a la matriz en el orden: [Nombre, Categoría, Precio]
    nueva_fila = [nombre, categoria_seleccionada, precio]
    matriz.append(nueva_fila)
    print(f"\n[+] ¡Producto '{nombre}' registrado con éxito en la categoría '{categoria_seleccionada}'!")

def realizar_pedido():
    global total_pedidos, total_cancelados, acumulado_ventas
    if not matriz:
        print("\n[!] No hay productos para el pedido.")
        return

    pedido_actual = []  # Lista para almacenar temporalmente los productos seleccionados en esta sesión

    while True:
        # Obtener categorías únicas presentes en la matriz
        categorias = []
        for fila in matriz:
            cat = fila[1]
            if cat not in categorias:
                categorias.append(cat)

        print("\n--- SELECCIONAR CATEGORÍA PARA EL PEDIDO ---")
        for indice, cat in enumerate(categorias):
            print(f"{indice + 1}. {cat}")

        # Opciones adicionales de control
        opcion_finalizar = len(categorias) + 1
        opcion_cancelar = len(categorias) + 2
        print(f"{opcion_finalizar}. Finalizar pedido")
        print(f"{opcion_cancelar}. Cancelar pedido")

        try:
            opcion_cat = int(input("Selecciona una opción (número): ")) - 1
            if opcion_cat == opcion_finalizar - 1:
                if not pedido_actual:
                    print("\n[!] No has seleccionado ningún producto para finalizar el pedido. Por favor, selecciona un producto primero.")
                    continue  # Regresa a la selección de categorías sin salirse
                else:
                    print("\n[✓] Pedido finalizado con éxito.")
                    print("--- RESUMEN DE SU PEDIDO ---")
                    subtotal = 0
                    tiene_postre = False

                    for prod in pedido_actual:
                        print(f"  - {prod[0]} ({prod[1]}): ${prod[2]}")
                        subtotal += float(prod[2])
                        if prod[1].strip().lower() == "postres":
                            tiene_postre = True

                    # Lógica de descuentos
                    descuento = 0.0
                    motivo_descuento = ""

                    if subtotal > 100000:
                        descuento = subtotal * 0.15
                        motivo_descuento = "15% por superar compra de $100,000"
                    elif tiene_postre:
                        descuento = subtotal * 0.15
                        motivo_descuento = "15% por incluir productos de la categoría Postres"

                    total_a_pagar = subtotal - descuento

                    print(f"Subtotal: ${subtotal:,.2f}")
                    if descuento > 0:
                        print(f"Descuento aplicado ({motivo_descuento}): -${descuento:,.2f}")
                    print(f"Total a pagar: ${total_a_pagar:,.2f}")

                    # Acumular estadísticas del programa
                    total_pedidos += 1
                    acumulado_ventas += total_a_pagar
                    break
            elif opcion_cat == opcion_cancelar - 1:
                print("\n[✗] Pedido cancelado.")
                total_cancelados += 1
                break
            elif opcion_cat < 0 or opcion_cat >= opcion_cancelar:
                print("\n[!] Opción no válida.")
                continue
        except ValueError:
            print("\n[!] Entrada inválida. Debes ingresar un número.")
            continue

        categoria_seleccionada = categorias[opcion_cat]

        # Filtrar productos de la categoría seleccionada
        productos_filtrados = [fila for fila in matriz if fila[1] == categoria_seleccionada]

        print(f"\n--- PRODUCTOS DE LA CATEGORÍA: {categoria_seleccionada} ---")
        for indice, prod in enumerate(productos_filtrados):
            print(f"{indice + 1}. {prod[0]} (${prod[2]})")

        try:
            opcion_prod = int(input("Selecciona un producto para pedir (número): ")) - 1
            if opcion_prod < 0 or opcion_prod >= len(productos_filtrados):
                print("\n[!] Opción de producto no válida. Volviendo al menú de categorías.")
                continue
        except ValueError:
            print("\n[!] Entrada inválida. Debes ingresar un número. Volviendo al menú de categorías.")
            continue

        producto_seleccionado = productos_filtrados[opcion_prod]
        pedido_actual.append(producto_seleccionado)
        print(f"\n[+] ¡Se agregó {producto_seleccionado[0]} al pedido actual!")

# Bucle principal del menú
while True:
    print("\n========== MENÚ RESTAURANTE ==========")
    print("1. Registrar un nuevo producto")
    print("2. Realizar Pedido")
    print("3. Mostrar todos los productos")
    print("4. Salir")

    opcion = input("Selecciona una opción (1-4): ").strip()

    if opcion == "1":
        crear_producto()
    elif opcion == "2":
        realizar_pedido()
    elif opcion == "3":
        mostrar_productos()
    elif opcion == "4":
        print("\n===============================================")
        print("         RESUMEN GENERAL DE VENTAS             ")
        print("===============================================")
        print(f"Cantidad de pedidos realizados:  {total_pedidos}")
        print(f"Cantidad de pedidos cancelados:  {total_cancelados}")
        print(f"Ingresos totales acumulados:     ${acumulado_ventas:,.2f}")
        print("===============================================")
        print("\n¡Gracias por usar el sistema del restaurante! Saliendo...")
        break
    else:
        print("\n[!] Opción no válida. Por favor, intenta de nuevo.")