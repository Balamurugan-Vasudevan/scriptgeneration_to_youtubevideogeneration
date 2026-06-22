import os
import json
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()
API_KEY = os.getenv("ELEVENLABS_API_KEY")
VOICE_ID = "JBFqnCBsd6RMkjVDRZzb"  # George voice
MODEL_ID = "eleven_multilingual_v2"

client = ElevenLabs(api_key=API_KEY)

os.makedirs("scripts/voiceover", exist_ok=True)

with open("scripts/storyboard.json", "r", encoding="utf-8") as f:
    storyboard = json.load(f)

def generate_audio(narration, filename):
    audio = client.text_to_speech.convert(
        text=narration,
        voice_id=VOICE_ID,
        model_id=MODEL_ID
    )

    with open(filename, "wb") as f:
        for chunk in audio:
            f.write(chunk)

for scene in storyboard:
    scene_number = scene["scene_number"]
    narration = scene["narration"]

    print(f"Generating Scene {scene_number}")

    generate_audio(
        narration,
        f"scripts/voiceover/scene_{scene_number}.mp3"
    )

print("All scene audio files generated.")