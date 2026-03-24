import requests
import os
from dotenv import load_dotenv

load_dotenv()

HF_API_KEY = os.getenv("HF_API_KEY")

API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"

headers = {
    "Authorization": f"Bearer {HF_API_KEY}",
    "Content-Type": "application/json"
}


def generate_image(prompt):
    print("\n--- IMAGE DEBUG ---")
    print("PROMPT:", prompt[:100])

    response = requests.post(
        API_URL,
        headers=headers,
        json={
            "inputs": prompt,
            "options": {"wait_for_model": True}
        }
    )

    if response.status_code == 200:
        os.makedirs("static", exist_ok=True)

        image_path = f"static/{abs(hash(prompt))}.png"

        with open(image_path, "wb") as f:
            f.write(response.content)

        return "/" + image_path

    print("FAILED:", response.status_code, response.text)
    return None
