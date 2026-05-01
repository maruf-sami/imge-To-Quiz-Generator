from google import genai
from dotenv import load_dotenv
load_dotenv()
import os
from gtts import gTTS

import io

my_api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key = my_api_key)

prompt = """Summarize  the images in bangla in note format max 100 words.
Use necessary markdown for images"""

def note_generator(img):
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[img,prompt],
         )
    return response.text

def generate_audio(text):
    speech = gTTS(text,lang="bn",slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer


def generate_quiz(text,difficulty):
    quiz_prompt = f"Generate 3 quiz with markdown options on the topic{text} with the difficulty of {difficulty} "

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[quiz_prompt],
         )
    return response.text
