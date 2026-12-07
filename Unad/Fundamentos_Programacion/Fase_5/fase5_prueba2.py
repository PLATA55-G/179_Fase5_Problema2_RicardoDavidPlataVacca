# Columnas predeterminadas para representar la estructura de los productos
columnas = ["Nombre del Producto", "Categoría", "Precio Base"]
# Obtiene la cantidad total de columnas definidas en la lista
um_columnas = len(columnas)

# Variable global para registrar la cantidad de pedidos completados con éxito
total_pedidos = 0
# Variable global para registrar la cantidad de pedidos que fueron cancelados por el usuario
total_cancelados = 0
# Variable global para acumular el valor monetario total de las ventas realizadas
acumulado_ventas = 0.0

# Matriz (lista de listas) que almacena los productos predeterminados con su nombre, categoría y precio
matriz = [
    # Categoría: Entrada (6 productos preestablecidos)
    ["Empanadas de Carne", "Entrada", "3500"],
    ["Papas Criollas", "Entrada", "4000"],
    ["Deditos de Queso", "Entrada", "3000"],
    ["Sopa del Día", "Entrada", "5000"],
    ["Aros de Cebolla", "Entrada", "4500"],
    ["Bruschetta de Tomate", "Entrada", "5500"],

    # Categoría: Plato Fuerte (6 productos preestablecidos)
    ["Bandeja Paisa", "Plato Fuerte", "25000"],
    ["Arroz Con Pollo", "Plato Fuerte", "18000"],
    ["Ajiaco Santaferreño", "Plato Fuerte", "22000"],
    ["Lomo al Trapo", "Plato Fuerte", "32000"],
    ["Hamburguesa Artesanal", "Plato Fuerte", "16500"],
    ["Pasta Alfredo", "Plato Fuerte", "19000"],

    # Categoría: Postres (6 productos preestablecidos)
    ["Flan de Caramelo", "Postres", "6000"],
    ["Tres Leches", "Postres", "7000"],
    ["Brownie con Helado", "Postres", "8500"],
    ["Cheesecake de Limón", "Postres", "9000"],
    ["Arroz con Leche", "Postres", "5000"],
    ["Ensalada de Frutas", "Postres", "6500"]
]

# Función para mostrar en consola todos los productos de la matriz
def mostrar_productos():
    # Verifica si la matriz de productos está vacía
    if not matriz:
        # Imprime un mensaje indicando que no hay elementos registrados
        print("\n[!] No hay productos registrados todavía.")
    else:
        # Imprime el encabezado de la sección de visualización
        print("\n--- LISTA DE PRODUCTOS (ORGANIZADOS POR CATEGORÍA) ---")
        # Muestra los nombres de las columnas alineados a la izquierda usando formato
        print(f"{columnas[0]:<25} | {columnas[1]:<15} | {columnas[2]:<12}")
        # Imprime una línea divisoria
        print("-" * 60)

        # Lista auxiliar para definir el orden visual prioritario de las categorías
        orden_categorias = ["Entrada", "Plato Fuerte", "Postres"]

        # Itera sobre cada categoría en el orden establecido
        for cat in orden_categorias:
            # Itera sobre cada producto (fila) de la matriz
            for fila in matriz:
                # Si el producto pertenece a la categoría actual, lo imprime formateado
                if fila[1] == cat:
                    print(f"{fila[0]:<25} | {fila[1]:<15} | {fila[2]:<12}")

        # Itera para imprimir productos de cualquier otra categoría nueva o diferente
        for fila in matriz:
            # Si la categoría no está en el orden por defecto, la imprime al final
            if fila[1] not in orden_categorias:
                print(f"{fila[0]:<25} | {fila[1]:<15} | {fila[2]:<12}")

# Función para registrar y agregar un nuevo producto a la matriz
def crear_producto():
    # Muestra el título de la acción de registro
    print("\n--- REGISTRAR NUEVO PRODUCTO ---")

    # Define las categorías válidas que el usuario puede elegir
    categorias_predeterminadas = ["Entrada", "Plato Fuerte", "Postres"]

    # 1. Bucle persistente para la selección de categoría
    while True:
        print("\nSeleccione una categoría para el nuevo producto:")
        # Recorre y muestra las categorías con su respectivo índice (empezando en 1)
        for indice, cat in enumerate(categorias_predeterminadas):
            print(f"{indice + 1}. {cat}")
        # Agregamos la opción dinámica para salir al menú anterior
        opcion_volver = len(categorias_predeterminadas) + 1
        print(f"{opcion_volver}. Volver")

        try:
            # Intenta convertir la entrada del usuario a un número entero y le resta 1 para el índice real
            opcion_cat = int(input("Selecciona una opción (número): ")) - 1
            
            # Si el usuario selecciona la opción "Volver"
            if opcion_cat == opcion_volver - 1:
                print("\n[!] Registro cancelado. Volviendo al menú principal.")
                return # Finaliza la ejecución de crear_producto
            
            # Valida que el índice seleccionado esté dentro de los límites de la lista de categorías
            if 0 <= opcion_cat < len(categorias_predeterminadas):
                categoria_seleccionada = categorias_predeterminadas[opcion_cat]
                break # Sale del bucle de categoría al ser válida
            else:
                print("\n[!] Opción de categoría no válida. Intente nuevamente.")
        except ValueError:
            # Captura el error en caso de que el usuario no introduzca un número válido
            print("\n[!] Entrada inválida. Debe ingresar un número.")

    # 2. Bucle persistente para el ingreso de nombre
    while True:
        nombre = input("Digite el nombre del producto: ").strip()
        # Si el nombre no está vacío, rompemos el ciclo
        if nombre:
            break
        print("\n[!] El nombre no puede estar vacío. Intente nuevamente.")

    # 3. Bucle persistente para el ingreso de precio
    while True:
        precio = input("Digite el precio base del producto: ").strip()
        # Si el precio no está vacío, validamos que sea numérico y positivo
        if precio:
            try:
                valor_numerico = float(precio)
                if valor_numerico >= 0:
                    break # Sale del bucle de precio al ser válido
                else:
                    print("\n[!] El precio no puede ser negativo. Intente nuevamente.")
            except ValueError:
                print("\n[!] Entrada inválida. Por favor digite un valor numérico para el precio.")
        else:
            print("\n[!] El precio no puede estar vacío. Intente nuevamente.")

    # Crea la lista del nuevo producto con sus respectivos datos
    nueva_fila = [nombre, categoria_seleccionada, precio]
    # Añade el nuevo producto al final de la matriz
    matriz.append(nueva_fila)
    # Informa al usuario de la creación exitosa del producto
    print(f"\n[+] ¡Producto '{nombre}' registrado con éxito en la categoría '{categoria_seleccionada}'!")

# Función para gestionar la creación, cálculo de precios y finalización de un pedido
def realizar_pedido():
    # Permite modificar las variables acumulativas globales desde dentro de la función
    global total_pedidos, total_cancelados, acumulado_ventas
    # Verifica si hay productos disponibles en el menú
    if not matriz:
        print("\n[!] No hay productos para el pedido.")
        return

    # Lista temporal que guardará los productos añadidos durante la sesión actual del pedido
    pedido_actual = []

    # Bucle infinito para permitir la adición múltiple de productos en el mismo pedido
    while True:
        # Lista para recopilar categorías únicas de la matriz actual
        categorias = []
        # Busca y recopila todas las categorías sin duplicados
        for fila in matriz:
            cat = fila[1]
            if cat not in categorias:
                categorias.append(cat)

        # Muestra las categorías disponibles para el pedido
        print("\n--- SELECCIONAR CATEGORÍA PARA EL PEDIDO ---")
        # Muestra cada categoría con un número identificador
        for indice, cat in enumerate(categorias):
            print(f"{indice + 1}. {cat}")

        # Define dinámicamente los números de opción para terminar o cancelar
        opcion_finalizar = len(categorias) + 1
        opcion_cancelar = len(categorias) + 2
        print(f"{opcion_finalizar}. Finalizar pedido")
        print(f"{opcion_cancelar}. Cancelar pedido")

        try:
            # Captura y procesa la opción numérica elegida por el usuario
            opcion_cat = int(input("Selecciona una opción (número): ")) - 1

            # Valida si se eligió la opción de Finalizar Pedido
            if opcion_cat == opcion_finalizar - 1:
                # Evita finalizar el pedido si la lista de compras del usuario está vacía
                if not pedido_actual:
                    print("\n[!] No has seleccionado ningún producto para finalizar el pedido. Por favor, selecciona un producto primero.")
                    continue
                else:
                    # Muestra confirmación e inicia el resumen de cuenta
                    print("\n[✓] Pedido finalizado con éxito.")
                    print("--- RESUMEN DE SU PEDIDO ---")
                    subtotal = 0
                    tiene_postre = False

                    # Recorre cada producto añadido para calcular el subtotal preliminar
                    for prod in pedido_actual:
                        print(f"  - {prod[0]} ({prod[1]}): ${prod[2]}")
                        subtotal += float(prod[2])
                        # Evalúa si se incluyó al menos un postre en la lista
                        if prod[1].strip().lower() == "postres":
                            tiene_postre = True

                    # Inicializa las variables para calcular el descuento correspondiente
                    descuento = 0.0
                    motivo_descuento = ""

                    # Regla 1: Descuento del 15% por compras mayores a $100.000 COP
                    if subtotal > 100000:
                        descuento = subtotal * 0.15
                        motivo_descuento = "15% por superar compra de $100,000"
                    # Regla 2: Descuento del 15% por la compra de algún postre
                    elif tiene_postre:
                        descuento = subtotal * 0.15
                        motivo_descuento = "15% por incluir productos de la categoría Postres"

                    # Resta el descuento al costo parcial del pedido
                    total_a_pagar = subtotal - descuento

                    # Imprime el desglose financiero del cobro al cliente
                    print(f"Subtotal: ${subtotal:,.2f}")
                    if descuento > 0:
                        print(f"Descuento aplicado ({motivo_descuento}): -${descuento:,.2f}")
                    print(f"Total a pagar: ${total_a_pagar:,.2f}")

                    # Actualiza los contadores globales e ingresos acumulados globales
                    total_pedidos += 1
                    acumulado_ventas += total_a_pagar
                    break # Sale del bucle de pedido actual

            # Valida si se eligió la opción de Cancelar Pedido
            elif opcion_cat == opcion_cancelar - 1:
                print("\n[✗] Pedido cancelado.")
                # Aumenta en 1 la estadística de pedidos cancelados
                total_cancelados += 1
                break # Abandona el proceso de pedido actual

            # Valida opciones que estén fuera del rango numérico permitido
            elif opcion_cat < 0 or opcion_cat >= opcion_cancelar:
                print("\n[!] Opción no válida.")
                continue
        except ValueError:
            # Manejo de error si la entrada ingresada no es un número entero
            print("\n[!] Entrada inválida. Debes ingresar un número.")
            continue

        # Obtiene la categoría seleccionada por el usuario
        categoria_seleccionada = categorias[opcion_cat]

        # Filtra la matriz principal para obtener solo los productos que pertenecen a la categoría elegida
        productos_filtrados = [fila for fila in matriz if fila[1] == categoria_seleccionada]

        # Muestra los productos disponibles dentro de esa categoría específica
        print(f"\n--- PRODUCTOS DE LA CATEGORÍA: {categoria_seleccionada} ---")
        for indice, prod in enumerate(productos_filtrados):
            print(f"{indice + 1}. {prod[0]} (${prod[2]})")

        try:
            # Pide la selección del producto usando el número de índice visible en pantalla
            opcion_prod = int(input("Selecciona un producto para pedir (número): ")) - 1
            # Valida si el número ingresado corresponds a un producto en la lista filtrada
            if opcion_prod < 0 or opcion_prod >= len(productos_filtrados):
                print("\n[!] Opción de producto no válida. Volviendo al menú de categorías.")
                continue
        except ValueError:
            # Manejo de error para entradas no numéricas
            print("\n[!] Entrada inválida. Debes ingresar un número. Volviendo al menú de categorías.")
            continue

        # Obtiene el producto exacto seleccionado por el usuario
        producto_seleccionado = productos_filtrados[opcion_prod]
        # Añade el producto seleccionado a la lista provisional de la sesión
        pedido_actual.append(producto_seleccionado)
        # Notifica la correcta agregación del elemento
        print(f"\n[+] ¡Se agregó {producto_seleccionado[0]} al pedido actual!")

# Bucle principal infinito que mantiene el menú del sistema ejecutándose continuamente
while True:
    # Muestra las opciones principales del sistema de gestión del restaurante
    print("\n========== MENÚ RESTAURANTE ==========")
    print("1. Registrar un nuevo producto")
    print("2. Realizar Pedido")
    print("3. Mostrar todos los productos")
    print("4. Salir")

    # Recibe la opción deseada y remueve espacios en blanco al inicio o al final
    opcion = input("Selecciona una opción (1-4): ").strip()

    # Si la opción es '1', invoca la función para crear un nuevo producto
    if opcion == "1":
        crear_producto()
    # Si la opción es '2', invoca la función para realizar un pedido paso a paso
    elif opcion == "2":
        realizar_pedido()
    # Si la opción es '3', invoca la función para listar todos los platos
    elif opcion == "3":
        mostrar_productos()
    # Si la opción es '4', cierra el programa y enseña las estadísticas históricas acumuladas
    elif opcion == "4":
        print("\n===============================================")
        print("         RESUMEN GENERAL DE VENTAS             ")
        print("===============================================")
        # Imprime la cantidad total de transacciones finalizadas
        print(f"Cantidad de pedidos realizados:  {total_pedidos}")
        # Imprime la cantidad total de pedidos que no se concretaron
        print(f"Cantidad de pedidos cancelados:  {total_cancelados}")
        # Imprime la sumatoria monetaria obtenida por las ventas exitosas
        print(f"Ingresos totales acumulados:     ${acumulado_ventas:,.2f}")
        print("===============================================")
        # Mensaje final de despedida y ruptura del bucle principal
        print("\n¡Gracias por usar el sistema del restaurante! Saliendo...")
        break
    # Mensaje de advertencia si se ingresa una opción que no pertenece al rango 1-4
    else:
        print("\n[!] Opción no válida. Por favor, intenta de nuevo.")