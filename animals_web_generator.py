import json


def load_data(file_path):
    """Loads a JSON file."""
    with open(file_path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def get_skin_types(animals_data):
    """Returns a list of all available skin types."""
    skin_types = []
    skin_types_set = set()

    for animal in animals_data:
        characteristics = animal.get("characteristics", {})

        if "skin_type" in characteristics:
            skin_type = characteristics["skin_type"]

            if skin_type not in skin_types_set:
                skin_types_set.add(skin_type)
                skin_types.append(skin_type)

    return sorted(skin_types)


def filter_animals_by_skin_type(animals_data, selected_skin_type):
    """Returns animals matching the selected skin type."""
    filtered_animals = []

    for animal in animals_data:
        characteristics = animal.get("characteristics", {})

        if characteristics.get("skin_type") == selected_skin_type:
            filtered_animals.append(animal)

    return filtered_animals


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
    """Run the animal filtering and HTML generation process."""
    animals_data = load_data("animals_data.json")
    skin_types = get_skin_types(animals_data)

    print("Available skin types:")

    for skin_type in skin_types:
        print(skin_type)

    while True:
        selected_skin_type = str(input("Please choose a skin type: ")).strip()

        matching_skin_type = next(
            (
                skin_type
                for skin_type in skin_types
                if str(skin_type).lower() == selected_skin_type.lower()
            ),
            None
        )

        if matching_skin_type:
            selected_skin_type = matching_skin_type
            break

        print("Invalid skin type. Please try again.")

    with open("animals_template.html", "r") as handle:
        html_template = handle.read()

    filtered_animals = filter_animals_by_skin_type(
        animals_data, selected_skin_type
    )

    output = "".join(
        serialize_animal(animal)
        for animal in filtered_animals
    )

    html_content = html_template.replace(
        "__REPLACE_ANIMALS_INFO__", output
    )

    with open("animals.html", "w") as handle:
        handle.write(html_content)


if __name__ == "__main__":
    main()
