# My Zootopia API

## Project Description

My Zootopia API is a Python application that retrieves animal information using the [API Ninjas Animals API](https://api-ninjas.com/api/animals).

Users can search for animals by name. The application retrieves matching animal data and generates an HTML website displaying information such as scientific names, locations, diet, habitat, lifespan, weight, and other characteristics.

If no matching animals are found, the application displays an animated error message.

## Features

- Search for animals by name.
- Retrieve animal data from the API Ninjas Animals API.
- Generate HTML pages dynamically.
- Display animal information in individual cards.
- Handle unsuccessful searches with an animated error message.
- Keep API communication separate from website generation.

## Technologies

- Python
- Requests
- python-dotenv
- HTML
- CSS
- API Ninjas Animals API

## Project Structure

```text
My_Zootopia_API/
│
├── .env
├── .gitignore
├── animals_template.html
├── animals_web_generator.py
├── data_fetcher.py
├── requirements.txt
├── style.css
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/AxAd77/My_Zootopia_API.git
```

2. Navigate to the project directory:

```bash
cd My_Zootopia_API
```

3. Create and activate a virtual environment:

Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

4. Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Configuration

The application requires an API key from [API Ninjas](https://api-ninjas.com/).

1. Obtain an API key from API Ninjas.
2. Create a file named `.env` in the project root directory.
3. Add your API key:

```text
API_KEY=your_api_key
```

**Important:** Never commit your `.env` file or share your API key publicly.

## Usage

Run the application:

```bash
python animals_web_generator.py
```

Enter an animal name when prompted:

```text
Enter a name of an animal: fox
```

The application retrieves matching animal data and generates an HTML file named `animals.html`.

Open `animals.html` in your browser to view the results.

## Dependencies

The required Python packages are listed in `requirements.txt`:

- requests
- python-dotenv

## Author

AxAd77

GitHub: https://github.com/AxAd77