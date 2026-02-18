from database import conectar

def agregar_producto():
    conn = conectar()
    cursor = conn.cursor()

    nombre = input("Nombre del producto: ")
    cantidad = int(input("Cantidad: "))
    precio = float(input("Precio: "))

    cursor.execute("INSERT INTO productos (nombre, cantidad, precio) VALUES (?, ?, ?)",
                   (nombre, cantidad, precio))

    conn.commit()
    conn.close()
    print("Producto agregado correctamente.\n")


def ver_productos():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()

    for producto in productos:
        print(producto)

    conn.close()


def menu():
    while True:
        print("1. Agregar producto")
        print("2. Ver productos")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            ver_productos()
        elif opcion == "3":
            break
        else:
            print("Opción inválida")


if __name__ == "__main__":
    menu()
