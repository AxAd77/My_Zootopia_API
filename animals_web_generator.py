import os
import requests
from dotenv import load_dotenv


def get_animals_from_api(animal_name):
    """Fetch animal data from the API Ninjas Animals API."""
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


def serialize_animal(animal_obj):
    """Serializes a single animal into an HTML card."""
    output = ""
    output += '<li class="cards__item">\n'
    output += f'    <div class="card__title">{animal_obj.get("name", "Unknown")}</div>\n'
    output += '    <div class="card__text">\n'
    output += '        <ul class="card__details">\n'

    taxonomy = animal_obj.get("taxonomy", {})
    characteristics = animal_obj.get("characteristics", {})

    if "scientific_name" in taxonomy:
        output += (
            f'            <li class="card__detail">'
            f'<strong>Scientific name:</strong> '
            f'{taxonomy["scientific_name"]}</li>\n'
        )

    if "diet" in characteristics:
        output += (
            f'            <li class="card__detail">'
            f'<strong>Diet:</strong> '
            f'{characteristics["diet"]}</li>\n'
        )

    if animal_obj.get("locations", []):

        locations = animal_obj.get("locations", [])

        if locations:
            first_location = locations[0]

            output += (
                f'<li class="card__detail">'
                f'<strong>Location:</strong> '
                f'{first_location}</li>\n'
            )

    if "type" in characteristics:
        output += (
            f'            <li class="card__detail">'
            f'<strong>Type:</strong> '
            f'{characteristics["type"]}</li>\n'
        )

    if "habitat" in characteristics:
        output += (
            f'            <li class="card__detail">'
            f'<strong>Habitat:</strong> '
            f'{characteristics["habitat"]}</li>\n'
        )

    if "lifespan" in characteristics:
        output += (
            f'            <li class="card__detail">'
            f'<strong>Lifespan:</strong> '
            f'{characteristics["lifespan"]}</li>\n'
        )

    if "weight" in characteristics:
        output += (
            f'            <li class="card__detail">'
            f'<strong>Weight:</strong> '
            f'{characteristics["weight"]}</li>\n'
        )

    if "height" in characteristics:
        output += (
            f'            <li class="card__detail">'
            f'<strong>Height:</strong> '
            f'{characteristics["height"]}</li>\n'
        )

    if "length" in characteristics:
        output += (
            f'            <li class="card__detail">'
            f'<strong>Length:</strong> '
            f'{characteristics["length"]}</li>\n'
        )

    if "color" in characteristics:
        output += (
            f'            <li class="card__detail">'
            f'<strong>Color:</strong> '
            f'{characteristics["color"]}</li>\n'
        )

    if "skin_type" in characteristics:
        output += (
            f'            <li class="card__detail">'
            f'<strong>Skin type:</strong> '
            f'{characteristics["skin_type"]}</li>\n'
        )

    if "top_speed" in characteristics:
        output += (
            f'            <li class="card__detail">'
            f'<strong>Top speed:</strong> '
            f'{characteristics["top_speed"]}</li>\n'
        )

    output += "        </ul>\n"
    output += "    </div>\n"
    output += "</li>\n"

    return output


def main():
    """Run the animal search and generate the HTML website."""
    animal_name = input("Enter a name of an animal: ").strip()

    animals_data = get_animals_from_api(animal_name)

    if not animals_data:
        print(f"No animals found for: {animal_name}")

        output = (
            f'<li class="no-results-item">'
            f'<h2 class="no-results">'
            f'The animal „{animal_name}“ was not found.'
            f'</h2>'
            f'</li>'
        )
    else:
        output = "".join(
            serialize_animal(animal)
            for animal in animals_data
        )

    with open("animals_template.html", "r", encoding="utf-8") as handle:
        html_template = handle.read()

    html_content = html_template.replace(
        "__REPLACE_ANIMALS_INFO__", output
    )

    with open("animals.html", "w", encoding="utf-8") as handle:
        handle.write(html_content)

    print("Website was successfully generated to the file animals.html.")


if __name__ == "__main__":
    main()
