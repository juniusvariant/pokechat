import requests

def _fetch_data(url):
    """Helper function to fetch JSON data from a URL."""
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            return None
        return None
    except requests.exceptions.RequestException:
        return None

def get_pokemon_data(pokemon_name):
    """
    Fetches data for a specific Pokémon from the PokeAPI.
    
    Endpoint: https://pokeapi.co/api/v2/pokemon/{name}
    """
    if not pokemon_name:
        return None

    pokemon_name = str(pokemon_name).strip().lower()
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"
    
    data = _fetch_data(url)
    if not data:
        return None

    # Extract relevant information
    pokemon_info = {
        "name": data["name"].capitalize(),
        "image": data["sprites"]["front_default"],
        "height": data["height"] / 10, # Convert decimeters to meters
        "weight": data["weight"] / 10, # Convert hectograms to kilograms
        "types": [t["type"]["name"].capitalize() for t in data["types"]],
        "abilities": [a["ability"]["name"].replace("-", " ").capitalize() for a in data["abilities"] if not a["is_hidden"]],
        "stats": {s["stat"]["name"].capitalize(): s["base_stat"] for s in data["stats"]},
        "id": data["id"]
    }
    return pokemon_info

def get_pokemon_location_area(pokemon_name):
    """
    Fetches encounter/location area data for a specific Pokémon.
    
    Endpoint: https://pokeapi.co/api/v2/pokemon/{name}/encounters
    """
    if not pokemon_name:
        return None
        
    pokemon_name = str(pokemon_name).strip().lower()
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}/encounters"
    
    return _fetch_data(url)

def get_pokemon_color(pokemon_name):
    """
    Fetches color data for a specific Pokémon color ID or name.
    
    Endpoint: https://pokeapi.co/api/v2/pokemon-color/{name}
    """
    if not pokemon_name:
        return None
        
    pokemon_name = str(pokemon_name).strip().lower()
    url = f"https://pokeapi.co/api/v2/pokemon-color/{pokemon_name}/"
    
    return _fetch_data(url)

def get_pokemon_forms(form_name):
    """
    Fetches form data for a specific Pokémon form ID or name.
    
    Endpoint: https://pokeapi.co/api/v2/pokemon-form/{name}
    """
    if not form_name:
        return None
        
    form_name = str(form_name).strip().lower()
    url = f"https://pokeapi.co/api/v2/pokemon-form/{form_name}/"
    
    return _fetch_data(url)

def get_pokemon_habitats(habitat_name):
    """
    Fetches habitat data for a specific Pokémon habitat ID or name.
    
    Endpoint: https://pokeapi.co/api/v2/pokemon-habitat/{name}
    """
    if not habitat_name:
        return None
        
    habitat_name = str(habitat_name).strip().lower()
    url = f"https://pokeapi.co/api/v2/pokemon-habitat/{habitat_name}/"
    
    return _fetch_data(url)

def get_pokemon_species(species_name):
    """
    Fetches species data for a specific Pokémon species ID or name.
    
    Endpoint: https://pokeapi.co/api/v2/pokemon-species/{name}
    """
    if not species_name:
        return None
        
    species_name = str(species_name).strip().lower()
    url = f"https://pokeapi.co/api/v2/pokemon-species/{species_name}/"
    
    return _fetch_data(url)

def get_pokemon_ability(ability_name):
    """
    Fetches ability data for a specific ability ID or name.
    
    Endpoint: https://pokeapi.co/api/v2/ability/{id or name}/
    """
    if not ability_name:
        return None
        
    ability_name = str(ability_name).strip().lower()
    url = f"https://pokeapi.co/api/v2/ability/{ability_name}/"
    
    return _fetch_data(url)

def get_pokemon_growth_rate(growth_rate_name):
    """
    Fetches growth rate data for a specific growth rate ID or name.
    
    Endpoint: https://pokeapi.co/api/v2/growth-rate/{id or name}/
    """
    if not growth_rate_name:
        return None
        
    growth_rate_name = str(growth_rate_name).strip().lower()
    url = f"https://pokeapi.co/api/v2/growth-rate/{growth_rate_name}/"
    
    return _fetch_data(url)

def get_pokemon_gender(gender_name):
    """
    Fetches gender data for a specific gender ID or name.
    
    Endpoint: https://pokeapi.co/api/v2/gender/{id or name}/
    """
    if not gender_name:
        return None
        
    gender_name = str(gender_name).strip().lower()
    url = f"https://pokeapi.co/api/v2/gender/{gender_name}/"
    
    return _fetch_data(url)
