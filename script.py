
import requests
import matplotlib.pyplot as plt   

base_url = "https://pokeapi.co/api/v2/"

def get_pokemon_info(name):
    url = f"{base_url}/pokemon/{name.lower()}"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        print(f"Failed to retrieve data ({response.status_code})")
        return None

pokemon_name = "pikachu"
pokemon_info = get_pokemon_info(pokemon_name)

if pokemon_info:
    name = pokemon_info['name']
    pid = pokemon_info['id']
    height = pokemon_info['height'] / 10   
    weight = pokemon_info['weight'] / 10   

    print(f"Name: {name}")
    print(f"Id: {pid}")
    print(f"Height: {height} m")
    print(f"Weight: {weight} kg")

    
    size_ratio = weight / (height ** 2)
    print(f"Size ratio (weight/height²): {int(size_ratio)}")

    if size_ratio < 1:
        print(f"{name} is light for its height")
    elif size_ratio < 3:
        print(f"{name} has an average build.")
    else:
        print(f"{name} is heavy for its height")

   
    labels = ["Height", "Weight"]
    values = [height, weight]

    plt.bar(labels, values, color=["blue", "red"])
    plt.title(f"{name} - Height vs Weight")
    plt.ylabel("Value")
    plt.show()
