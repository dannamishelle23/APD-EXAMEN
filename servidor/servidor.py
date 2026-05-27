from xmlrpc.server import SimpleXMLRPCServer

servidor = SimpleXMLRPCServer(("0.0.0.0", 8000))

peliculas = []

print("servidor ejecutándose...")

def listar_peliculas():
    # Devuelve la lista completa de películas
    return peliculas
    
def crear_peliculas(id, nombre, genero):
    pelicula = {"id": id, "nombre": nombre, "genero": genero}
    peliculas.append(pelicula)
    return {"mensaje": "Película creada con éxito"}

def actualizar_pelicula(id, nombre, genero):
    for pelicula in peliculas:
        if pelicula.get("id") == id:
            pelicula["nombre"] = nombre
            pelicula["genero"] = genero
            return {"mensaje": "Película actualizada correctamente"}
    return {"mensaje": "Película no encontrada"}

def eliminar_pelicula(id):
    for i, pelicula  in enumerate(peliculas):
        if pelicula.get("id") == id:
            peliculas.pop(i)
            return {"mensaje": "Película eliminada"}
    return {"mensaje": "Película no encontrada"}

servidor.register_function(crear_peliculas, "crear")
servidor.register_function(listar_peliculas, "listar")
servidor.register_function(actualizar_pelicula, "actualizar")
servidor.register_function(eliminar_pelicula, "eliminar")

#Mantener el servidor activo
servidor.serve_forever()