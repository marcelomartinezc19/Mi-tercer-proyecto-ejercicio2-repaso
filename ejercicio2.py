def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar producto")
    print("2. Buscar producto")
    print("3. Eliminar producto")
    print("4. Actualizar estado")
    print("5. Mostrar productos")
    print("6. Salir")
    print("===================================")
def leer_opcion():
    opcion = 0
    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Seleccione una opción (1-6): "))
        except ValueError:
            print("Error: debe ingresar un número entero.")
    return opcion
def validar_nombre(valor):
    return valor.strip() != ""
def validar_stock(valor):
    return 0 <= valor <= 500
def validar_precio(valor):
    return valor > 0
def agregar_producto(productos):
    nombre = input("Nombre del producto: ")
    try:
        stock = int(input("Unidades en stock: "))
        precio = float(input("Precio unitario: "))
    except ValueError:
        print("Error: los datos numéricos no tienen el formato esperado.")
        return
    if not validar_nombre(nombre):
        print("Error: No puede estar vacío ni contener solo espacios.")
    elif not validar_stock(stock):
        print("Error: Debe ser un número entero entre 0 y 500.")
    elif not validar_precio(precio):
        print("Error: Debe ser un número decimal mayor que cero.")
    else:
        nuevo_producto = {
        "nombre": nombre.strip(),
        "stock": stock,
        "precio": precio,
        "reposicion": False
        }
        productos.append(nuevo_producto)
        print("Producto agregado correctamente.")
def buscar_producto(productos, dato_busqueda):
    dato_busqueda = dato_busqueda.strip()
    for i, producto in enumerate(productos):
        if producto["nombre"] == dato_busqueda:
            return i
    return -1
def eliminar_producto(productos):
    dato_busqueda = input("Ingrese el valor de nombre del producto a eliminar: ").strip()
    posicion = buscar_producto(productos, dato_busqueda)
    if posicion != -1:
        productos.pop(posicion)
        print("Producto eliminado correctamente.")
    else:
        print(f"El registro '{dato_busqueda}' no se encuentra registrado.")
def actualizar_estado(productos):
    for producto in productos:
        if producto["stock"] <= 5:
            producto["reposicion"] = True
        else:
            producto["reposicion"] = False
def mostrar_productos(productos):
    actualizar_estado(productos)
    print("=== LISTA DE PRODUCTOS ===")
    if len(productos) == 0:
        print("No hay registros para mostrar.")
    else:
        for producto in productos:
            print(f"Nombre del producto: {producto['nombre']}")
            print(f"Unidades en stock: {producto['stock']}")
            print(f"Precio unitario: {producto['precio']}")
            if producto["reposicion"]:
                print("Estado: REQUIERE REPOSICIÓN")
            else:
                print("Estado: STOCK SUFICIENTE")
                print("********************************************")
productos = []
continuar = True

while continuar:
    mostrar_menu()
    opcion = leer_opcion()
    if opcion == 1:
        agregar_producto(productos)
    elif opcion == 2:
        dato_busqueda = input("Ingrese el valor de nombre del producto a buscar: ").strip()
        posicion = buscar_producto(productos, dato_busqueda)
        if posicion != -1:
            print("Registro encontrado:")
            print(productos[posicion])
        else:
            print("No se encontró el registro solicitado.")
    elif opcion == 3:
        eliminar_producto(productos)
    elif opcion == 4:
        actualizar_estado(productos)
        print("Estados actualizados correctamente.")
    elif opcion == 5:
        mostrar_productos(productos)
    else:
        continuar = False
print("Gracias por utilizar el control de inventario. Hasta luego.")