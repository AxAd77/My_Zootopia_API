import os
import requests
from dotenv import load_dotenv

# Constants
API_URL = "https://api.api-ninjas.com/v1/animals"
API_KEY_ENV_VAR = "API_KEY"
API_KEY_HEADER = "X-Api-Key"


def fetch_data(animal_name):
    """
    Fetches the animals data for the animal 'animal_name'.

    Returns a list of animals, each animal is a dictionary
    containing name, taxonomy, locations, and characteristics.
    """
    load_dotenv()

    api_key = os.getenv(API_KEY_ENV_VAR)

    if not api_key:
        raise ValueError("API key not found in .env file.")

    headers = {API_KEY_HEADER: api_key}

    params = {
        "name": animal_name
    }

    response = requests.get(API_URL, headers=headers, params=params)

    response.raise_for_status()

    return response.json()
