import xmlrpc.client

proxy = xmlrpc.client.ServerProxy("http://localhost:8000/")

while True:
    print("Menú")
    print("1. Ver lista de películas")
    print("2. Agregar una película")
    print("3. Actualizar una película")
    print("4. Eliminar una película")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "5":
        print("Ha salido del sistema correctamente")
        break

    if opcion not in ["1", "2", "3", "4"]:
        print("Opción inválida, intente de nuevo")
        continue

    if opcion == "1":
            peliculas = proxy.listar()
            if not peliculas:
                print("No hay películas registradas aún")
            else:
                print("Lista de películas:")
                for peli in peliculas:
                    print(f"ID: {peli['id']}, Nombre: {peli['nombre']}, Género: {peli['genero']}")

    elif opcion == "2":
        id = int(input("Ingrese el id de la película: "))
        nombre = input("Ingrese el nombre de la película: ")
        genero = input("Ingrese el género de la película: ")
        peliculas = proxy.crear(id, nombre, genero)
        print(peliculas.get("mensaje", "Película creada con éxito"))

    elif opcion == "3":
        try:
            id = int(input("Ingrese el id de la película a actualizar: "))
            nombre = input("Ingrese el nuevo nombre de la película: ")
            genero = input("Ingrese el nuevo género de la película: ")
            resultado = proxy.actualizar(id, nombre, genero)
            print(resultado.get("mensaje", ""))
        except Exception as e:
            print("Error al actualizar:", e)

    elif opcion == "4":
        try:
            id = int(input("Ingrese el id de la película a eliminar: "))
            resultado = proxy.eliminar(id)
            print(resultado.get("mensaje", ""))
        except Exception as e:
            print("Error al eliminar:", e)