import os
import requests
from urllib.parse import urlparse

def fetch_image():
    url = input("Enter the image URL: ").strip()

    os.makedirs("Fetched_Images", exist_ok=True)

    try:
        response = requests.get(url)
        response.raise_for_status() 

        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:  
            filename = "image.jpg"

        filepath = os.path.join("Fetched_Images", filename)

        with open(filepath, "wb") as file:
            file.write(response.content)

        print(f"Image successfully fetched and saved as '{filepath}'")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching the image: {e}")

if __name__ == "__main__":
    fetch_image()

