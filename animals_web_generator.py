import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")

API_URL = "https://api.api-ninjas.com/v1/animals"

def fetch_animals(animal_name):
    """Ruft Tierdaten von der API ab"""
    headers = {"X-Api-Key": API_KEY}
    params = {"name": animal_name}
    response = requests.get(API_URL, headers=headers, params=params, timeout=10)

    if response.status_code == 200:
        return response.json()

    print(f"Fehler: {response.status_code}")
    return []

def generate_html(animals):
    """Erstellt eine HTML-Datei mit den Tierdaten"""
    html_content = "<html><head><title>Zootopia Animals</title></head><body>"
    html_content += "<h1>Unsere Tiere</h1><ul>"
    
    for animal in animals:
        animal_type = animal.get("taxonomy", {}).get("class", "Unbekannte Klasse")
        html_content += f"<li>{animal.get('name', 'Unbekanntes Tier')} ({animal_type})</li>"
    
    html_content += "</ul></body></html>"
    
    with open("animals_template.html", "w", encoding="utf-8") as file:
        file.write(html_content)
    
    print("animals_template.html wurde erstellt!")

def main():
    animal_name = input("Gib einen Tiernamen ein: ")
    animals = fetch_animals(animal_name)
    if animals:
        generate_html(animals)
    else:
        print("Keine Tierdaten erhalten.")

if __name__ == "__main__":
    main()
