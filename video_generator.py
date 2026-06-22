import os
import json
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

load_dotenv()

# -------------------------------------------------
# CONFIG
# -------------------------------------------------

HF_TOKEN = os.getenv("HF_TOKEN")  # Add HF_TOKEN to your .env file

if not HF_TOKEN:
    raise ValueError("HF_TOKEN not found. Add it to your .env file.")

client = InferenceClient(
    provider="fal-ai",
    api_key=HF_TOKEN,
)

# -------------------------------------------------
# SETUP
# -------------------------------------------------

os.makedirs("scripts/videos", exist_ok=True)

with open("scripts/storyboard.json", "r", encoding="utf-8") as f:
    storyboard = json.load(f)

# -------------------------------------------------
# VIDEO GENERATOR
# -------------------------------------------------

def generate_video(prompt, scene_number):

    print(f"Generating Scene {scene_number}...")

    try:
        video = client.text_to_video(
            prompt,
            model="Wan-AI/Wan2.2-T2V-A14B",
        )

        filename = f"scripts/videos/scene_{scene_number}.mp4"

        with open(filename, "wb") as f:
            f.write(video)

        print(f"✓ Scene {scene_number} saved → {filename}")
        return True

    except Exception as e:
        print(f"✗ Scene {scene_number} failed: {e}")
        return False


# -------------------------------------------------
# RUN
# -------------------------------------------------

if __name__ == "__main__":

    print(f"\nGenerating {len(storyboard)} scene videos using Wan2.2...\n")

    success = 0
    failed = 0

    for scene in storyboard:
        scene_number = scene["scene_number"]
        prompt = scene["visual_description"]

        result = generate_video(prompt, scene_number)

        if result:
            success += 1
        else:
            failed += 1

    print(f"\n{'='*50}")
    print(f"✓ Success: {success} scenes")
    print(f"✗ Failed:  {failed} scenes")
    print(f"Videos saved to: scripts/videos/")
    print(f"{'='*50}")