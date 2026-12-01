import os

import requests
from dotenv import load_dotenv


def fetch_data(animal_name):
    """
    Fetches the animals data for the animal 'animal_name'.

    Returns a list of animals, each animal is a dictionary
    containing name, taxonomy, locations, and characteristics.
    """
    load_dotenv()

    api_key = os.getenv("API_KEY")

    if not api_key:
        raise ValueError("API key not found in .env file.")

    url = "https://api.api-ninjas.com/v1/animals"

    headers = {
        "X-Api-Key": api_key
    }

    params = {
        "name": animal_name
    }

    response = requests.get(
        url,
        headers=headers,
        params=params
    )

    response.raise_for_status()

    return response.json()
