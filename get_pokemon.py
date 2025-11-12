import sys  # Para leer el nombre del Pokémon desde la terminal

import requests  # Para hacer la petición a la api de internet

# 1. Revisa si el usuario dio un nombre de pokémon
if len(sys.argv) < 2:
    print("Error: Debes darme un nombre de pokémon.")
    print("Ejemplo: python get_pokemon.py pikachu")
    sys.exit()  # Termina el script

# 2. Guarda el nombre que nos dio el usuario
nombre_pokemon = sys.argv[1].lower()

# 3.  URL de la API
url = f"https://pokeapi.co/api/v2/pokemon/{nombre_pokemon}"

# 4. Haz la petición
print(f"Buscando datos de {nombre_pokemon}...")
response = requests.get(url)

# 5. Revisa si la petición fue exitosa (código 200 = OK)
if response.status_code == 200:
    # 6. Convierte la respuesta (JSON) en un diccionario de Python
    data = response.json()

    # 7. Busca en el diccionario para encontrar los tipos
    tipos = data["types"]

    print(f"¡Encontrado! {nombre_pokemon.capitalize()} es de tipo:")

    # Un pokémon puede tener varios tipos
    for item in tipos:
        nombre_tipo = item["type"]["name"]
        print(f"  - {nombre_tipo}")

else:
    print(
        f"Error: No se pudo encontrar el pokémon '{nombre_pokemon}' (Código: {response.status_code})"
    )
