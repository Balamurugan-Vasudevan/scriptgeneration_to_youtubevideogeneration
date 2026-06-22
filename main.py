import os
import sys
import json
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import generators
from script_generator import graph, save_outputs


def print_header(title):
    """Print a formatted header"""
    width = 80
    print("\n" + "=" * width)
    print(f"  {title}")
    print("=" * width + "\n")


def print_section(title):
    """Print a section divider"""
    print(f"\n{'─' * 60}\n{title}\n{'─' * 60}\n")


def validate_environment():
    """Validate required API keys"""
    required_keys = ["GROQ_API_KEY", "TAVILY_API_KEY", "HF_TOKEN", "ELEVENLABS_API_KEY"]
    missing_keys = [key for key in required_keys if not os.getenv(key)]
    
    if missing_keys:
        print_header("❌ Missing Environment Variables")
        print(f"Please add the following to your .env file:\n")
        for key in missing_keys:
            print(f"  - {key}")
        sys.exit(1)
    
    print_header("✅ Environment Validated")
    print("All required API keys are configured.\n")


def choose_stages():
    """Let user choose which stages to run"""
    print_header("🎬 YouTube Video Generation Pipeline")
    print("Choose which stages to execute:\n")
    
    stages = {
        "1": {"name": "script", "label": "Generate Script & Assets", "enabled": True},
        "2": {"name": "voice", "label": "Generate Voiceover", "enabled": False},
        "3": {"name": "video", "label": "Generate Videos", "enabled": False},
    }
    
    for key, stage in stages.items():
        print(f"{key}. {stage['label']}")
    
    print("\nOptions:")
    print("  a. Run ALL stages")
    print("  q. Quit")
    
    choice = input("\nEnter choice (1-3, a, or q): ").strip().lower()
    
    if choice == "q":
        print("\nExiting...\n")
        sys.exit(0)
    elif choice == "a":
        return {stage["name"]: True for stage in stages.values()}
    elif choice in stages:
        stages[choice]["enabled"] = True
        return {stage["name"]: stage["enabled"] for stage in stages.values()}
    else:
        print("Invalid choice. Running script generation by default.\n")
        return {stage["name"]: stage["enabled"] for stage in stages.values()}


def run_script_generation(topic):
    """Run the script generation pipeline"""
    print_section("📝 Stage 1: Script Generation & Asset Creation")
    print(f"Topic: {topic}\n")
    print("Running Agent Workflow...\n")
    
    try:
        final_state = {}
        for event in graph.stream({"topic": topic}):
            node_name = list(event.keys())[0]
            print(f"  ✓ Completed: {node_name}")
            final_state.update(event[node_name])
        
        save_outputs(final_state)
        
        print("\n✅ Script generation completed successfully!")
        print("   Files saved to: scripts/\n")
        
        return final_state
    
    except Exception as e:
        print(f"\n❌ Error during script generation: {e}\n")
        return None


def run_voice_generation():
    """Run the voice generation pipeline"""
    print_section("🎙️  Stage 2: Voice Generation")
    
    storyboard_path = "scripts/storyboard.json"
    if not Path(storyboard_path).exists():
        print("❌ Error: storyboard.json not found!")
        print("   Please run script generation first.\n")
        return False
    
    try:
        # Import voice generator
        from voice_generator import generate_audio
        
        with open(storyboard_path, "r", encoding="utf-8") as f:
            storyboard = json.load(f)
        
        print(f"Generating {len(storyboard)} voiceover files...\n")
        
        os.makedirs("scripts/voiceover", exist_ok=True)
        
        for scene in storyboard:
            scene_number = scene["scene_number"]
            narration = scene["narration"]
            
            filename = f"scripts/voiceover/scene_{scene_number}.mp3"
            
            print(f"  Generating Scene {scene_number}...", end=" ")
            try:
                generate_audio(narration, filename)
                print("✓")
            except Exception as e:
                print(f"✗ ({e})")
        
        print("\n✅ Voice generation completed!")
        print("   Files saved to: scripts/voiceover/\n")
        return True
    
    except Exception as e:
        print(f"\n❌ Error during voice generation: {e}\n")
        return False


def run_video_generation():
    """Run the video generation pipeline"""
    print_section("🎥 Stage 3: Video Generation")
    
    storyboard_path = "scripts/storyboard.json"
    if not Path(storyboard_path).exists():
        print("❌ Error: storyboard.json not found!")
        print("   Please run script generation first.\n")
        return False
    
    try:
        # Import video generator
        from video_generator import generate_video
        
        with open(storyboard_path, "r", encoding="utf-8") as f:
            storyboard = json.load(f)
        
        print(f"Generating {len(storyboard)} video scenes...\n")
        
        os.makedirs("scripts/videos", exist_ok=True)
        
        success = 0
        failed = 0
        
        for scene in storyboard:
            scene_number = scene["scene_number"]
            prompt = scene["visual_description"]
            
            if generate_video(prompt, scene_number):
                success += 1
            else:
                failed += 1
        
        print("\n" + "─" * 60)
        print(f"✓ Success: {success} scenes")
        print(f"✗ Failed:  {failed} scenes")
        print(f"Videos saved to: scripts/videos/")
        print("─" * 60 + "\n")
        
        return success > 0
    
    except Exception as e:
        print(f"\n❌ Error during video generation: {e}\n")
        return False


def display_results(final_state):
    """Display the generated content"""
    if not final_state:
        return
    
    sections = [
        ("SCRIPT", "script"),
        ("SEO OPTIMIZATION", "seo"),
        ("THUMBNAIL IDEAS", "thumbnail"),
        ("SCENE PROMPTS", "scene_prompts"),
        ("STORYBOARD", "storyboard"),
        ("LTX VIDEO PROMPTS", "ltx_prompts"),
    ]
    
    show_preview = input("\nDisplay content preview? (y/n): ").strip().lower()
    
    if show_preview == "y":
        for title, key in sections:
            content = final_state.get(key, "Not generated")
            if len(content) > 500:
                content = content[:500] + "\n\n[... content truncated ...]"
            print_section(title)
            print(content)


def main():
    """Main orchestration function"""
    
    # Validate environment
    validate_environment()
    
    # Choose stages
    stages = choose_stages()
    
    # Get topic
    print_header("🎯 Enter Video Topic")
    topic = input("Enter the topic for your YouTube video: ").strip()
    
    if not topic:
        print("Topic cannot be empty.\n")
        return
    
    # Execute stages
    final_state = None
    
    if stages["script"]:
        final_state = run_script_generation(topic)
        if final_state:
            display_results(final_state)
    
    if stages["voice"] and Path("scripts/storyboard.json").exists():
        run_voice_generation()
    
    if stages["video"] and Path("scripts/storyboard.json").exists():
        run_video_generation()
    
    # Final summary
    print_header("✨ Pipeline Complete")
    print("Your YouTube video generation pipeline has finished!\n")
    print("Generated files location: scripts/\n")
    print("Next steps:")
    print("  1. Review the generated script and SEO data")
    print("  2. Check the storyboard and scene descriptions")
    print("  3. Use the voiceover and video files in your video editor")
    print("  4. Create your final YouTube video!\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nPipeline interrupted by user.\n")
        sys.exit(0)
