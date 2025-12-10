import json   # Importamos el módulo 'json', que permite trabajar con datos en formato JSON (convertir a JSON y desde JSON).

# Diccionario en Python que representa una película
peliculas = {                     # Definimos un diccionario llamado 'peliculas'
    "nombre_pelicula": "Batman",  # Clave 'nombre_pelicula' con valor 'Batman'
    "ano_lanzamiento": 2009,      # Clave 'ano_lanzamiento' con valor entero 2009
    "genero": "Accion",           # Clave 'genero' con valor 'Accion'
    "Director": "christopher Nolan"  # Clave 'Director' con valor 'christopher Nolan'
}                                 # Fin del diccionario

# Convertimos el diccionario de Python a una cadena en formato JSON
peliculas_JSON = json.dumps(      # Usamos json.dumps() para convertir el diccionario a JSON
    peliculas,                    # Primer argumento: el diccionario que queremos convertir
    indent=5,                     # 'indent=5' indica que se use sangría de 5 espacios en la salida
    sort_keys=True                # 'sort_keys=True' ordena alfabéticamente las claves del JSON
)

# Imprimimos la cadena JSON resultante
print(peliculas_JSON)             # Mostramos en pantalla la cadena JSON generada

# Ejemplo del formato esperado en consola debido al indentado:
# {
#      "Director": "christopher Nolan",
#      "ano_lanzamiento": 2009,
#      "genero": "Accion",
#      "nombre_pelicula": "Batman"
# }
