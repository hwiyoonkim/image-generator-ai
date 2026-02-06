import os
import requests
from dotenv import load_dotenv
from openai import OpenAI


import subprocess

load_dotenv()

API_KEY = os.getenv("API_KEY")

if not API_KEY:
    print("Error: Could not find API_KEY in the .env file!")
else: 
    client = OpenAI(api_key = API_KEY)
 
    PROMPT = "A girl holding a flower"
    IMAGE_COUNT = 1
    IMAGE_SIZE = "1024x1024"

    print(f"Requesting Image for Promt  {PROMPT}" )

    try:
        response = client.images.generate(
            model = "dall-e-2",
            prompt = PROMPT,
            n = IMAGE_COUNT,
            size = IMAGE_SIZE
        )

        image_url = response.data[0].url
        print(f"Successfully generated image URL: {image_url}")
        print("Downloading image..")
        image_data = requests.get(image_url).content

        with open("generated_image.png", "wb") as f:
            f.write(image_data)

        print("Download complete! Check 'generated_image.png' in your project folder.")

    except Exception as e:
        print(f"Error occured: {e}")



try:
    subprocess.run(["code", "generated_image.png"])
    print("Opening image in VS Code...")
except FileNotFoundError:
  
    subprocess.run(["open", "generated_image.png"])
