import os
import requests
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


def generate_prompt(full_story, scene, style):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GEMINI_API_KEY}"

    headers = {
        "Content-Type": "application/json"
    }

    data = {
        "contents": [
            {
                "parts": [
                    {
                        "text": f"""
You are an expert visual storyteller.

Given a full story and one scene, create a highly detailed image prompt.

Maintain:
- same characters across scenes
- consistent setting
- cinematic continuity

Full Story:
{full_story}

Scene:
{scene}

Style: {style}

Output ONLY a detailed image prompt.
"""
                    }
                ]
            }
        ]
    }

    response = requests.post(url, headers=headers, json=data)
    result = response.json()

    try:
        return result["candidates"][0]["content"]["parts"][0]["text"]
    except:
        return f"{scene}, {style} style, cinematic lighting"
