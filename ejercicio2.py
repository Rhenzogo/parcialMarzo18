import sys
import requests

def obtener_pokemones():
    url = "https://pokeapi.co/api/v2/pokemon?limit=20"
    
    try:
        # Petición GET al endpoint proporcionado
        respuesta = requests.get(url)
    except requests.exceptions.RequestException as e:
        print(f"Error de conexión: {e}")
        sys.exit(1)

    # Validación: Verificar si la petición fue exitosa (código de estado 200)
    if respuesta.status_code == 200:
        datos = respuesta.json()
        # Obtener la llave 'results' del JSON
        lista_pokemones = datos.get('results', [])
        
        print("--- Lista de Pokemones (Primeros 20) ---\n")
        
        # Iteración: procesar la respuesta con un ciclo for
        for pokemon in lista_pokemones:
            nombre = pokemon['name']
            
            # Lógica y Condicional: nombre empieza con 'b' o 'B'
            if nombre.lower().startswith('b'):
                print(f"[ESPECIAL] {nombre.capitalize()}")
            else:
                print(f"Nombre: {nombre.capitalize()}")
                
    else:
        # Si falla, mostrar un mensaje de error y terminar
        print(f"Error HTTP {respuesta.status_code}: Hubo un problema al obtener los datos.")
        sys.exit(1)

if __name__ == "__main__":
    obtener_pokemones()
