# 🎬 Script Generation to YouTube Video Generation

An intelligent end-to-end automation pipeline that generates complete YouTube videos from a single topic using AI agents, voice synthesis, and video generation models.

## ✨ Features

### 📝 **Stage 1: Script Generation & Asset Creation**
- **AI Research Agent** - Gathers relevant information using web search
- **Script Writer Agent** - Creates engaging 1000-1500 word YouTube scripts
- **SEO Optimization** - Generates 5 optimized titles, descriptions, and tags
- **Thumbnail Designer** - Creates 10 high-CTR thumbnail text ideas
- **Scene Generator** - Produces cinematic scene descriptions for AI video
- **Storyboard Creator** - Converts scripts into 10-scene storyboards with narration
- **LTX Prompt Engineer** - Generates detailed prompts optimized for LTX Video

### 🎙️ **Stage 2: Voice Generation**
- Converts storyboard narration to professional audio using ElevenLabs
- Supports multiple voice models and languages
- Generates individual MP3 files per scene

### 🎥 **Stage 3: Video Generation**
- Creates AI-generated videos from visual descriptions
- Uses Wan2.2 model for high-quality video synthesis
- Generates individual MP4 files per scene

## 🚀 Quick Start

### Prerequisites

- Python 3.13+
- API Keys for:
  - **GROQ_API_KEY** - For LLM inference (Qwen model)
  - **TAVILY_API_KEY** - For web search during research
  - **HF_TOKEN** - For Hugging Face Inference API (video generation)
  - **ELEVENLABS_API_KEY** - For text-to-speech voice synthesis

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd scriptgeneration_to_youtubevideogeneration
   ```

2. **Create `.env` file** with your API keys
   ```bash
   GROQ_API_KEY=your_groq_api_key
   TAVILY_API_KEY=your_tavily_api_key
   HF_TOKEN=your_hugging_face_token
   ELEVENLABS_API_KEY=your_elevenlabs_api_key
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Pipeline

```bash
python main.py
```

**Interactive Menu:**
- Choose which stages to run (script, voice, video)
- Enter your video topic
- Watch the pipeline generate your content
- Review and customize as needed

## 📁 Project Structure

```
├── main.py                          # Main orchestration script
├── script_generator.py              # LangGraph AI agent pipeline
├── voice_generator.py               # ElevenLabs text-to-speech
├── video_generator.py               # Wan2.2 AI video generation
├── available_models.py              # Lists available Groq models
├── requirements.txt                 # Python dependencies
├── pyproject.toml                   # Project configuration
└── scripts/                         # Generated output directory
    ├── script.md                    # Generated YouTube script
    ├── seo.txt                      # SEO optimization data
    ├── thumbnail.txt                # Thumbnail ideas
    ├── scenes.txt                   # Scene descriptions
    ├── storyboard.json              # 10-scene storyboard
    ├── ltx_prompts.txt              # LTX video prompts
    ├── voiceover/                   # Generated audio files
    │   ├── scene_1.mp3
    │   ├── scene_2.mp3
    │   └── ...
    └── videos/                      # Generated video files
        ├── scene_1.mp4
        ├── scene_2.mp4
        └── ...
```

## 🔧 Dependencies

Core Libraries:
- **langchain** - LLM framework and orchestration
- **langgraph** - Agentic workflow graphs
- **langchain-groq** - Groq LLM integration
- **langchain-tavily** - Web search integration
- **elevenlabs** - Text-to-speech API
- **huggingface-hub** - Video generation models
- **dotenv** - Environment variable management
- **requests** - HTTP client
- **soundfile** - Audio file handling

## 📊 Pipeline Workflow

```
Topic Input
    ↓
[1] PLANNER AGENT → Creates research questions
    ↓
[2] RESEARCH AGENT → Gathers web information
    ↓
[3] SCRIPT WRITER → Generates engaging script
    ↓
[4] SEO AGENT → Optimizes titles, tags, description
    ↓
[5] THUMBNAIL AGENT → Creates CTR-focused text ideas
    ↓
[6] SCENE AGENT → Generates visual descriptions
    ↓
[7] STORYBOARD AGENT → Converts to 10-scene format
    ↓
[8] LTX PROMPT AGENT → Creates video-optimized prompts
    ↓
Save Outputs (scripts/ directory)
    ↓
[Optional] VOICE GENERATION → Creates audio narration
    ↓
[Optional] VIDEO GENERATION → Creates AI videos
```

## 🎯 Usage Examples

### Example 1: Generate Complete Video Pipeline
```bash
python main.py
# Select: a (Run ALL stages)
# Enter topic: "The Future of Artificial Intelligence"
```

### Example 2: Script & Assets Only
```bash
python main.py
# Select: 1 (Generate Script & Assets)
# Enter topic: "10 Life Hacks for Productivity"
```

### Example 3: Voice Generation Only
```bash
python main.py
# Select: 2 (Generate Voiceover)
# Uses existing storyboard.json
```

## 📝 Output Examples

### Script Output
- Well-structured 1000-1500 word script with:
  - Compelling hook
  - Engaging introduction
  - Main content sections
  - Strong conclusion
  - Call-to-action

### Storyboard Format
```json
[
  {
    "scene_number": 1,
    "duration": "7 seconds",
    "narration": "Welcome to our journey into...",
    "visual_description": "A cinematic wide shot of a futuristic city..."
  }
]
```

### SEO Output
- 5 optimized YouTube titles
- SEO-friendly description
- 20 relevant tags
- Video chapters with timestamps

## 🔐 API Key Setup

### Getting API Keys

1. **GROQ_API_KEY**
   - Visit: https://console.groq.com
   - Create account and generate API key

2. **TAVILY_API_KEY**
   - Visit: https://tavily.com
   - Sign up and get API key from dashboard

3. **HF_TOKEN**
   - Visit: https://huggingface.co/settings/tokens
   - Create access token with inference API permissions

4. **ELEVENLABS_API_KEY**
   - Visit: https://elevenlabs.io
   - Create account and find API key in settings

## 🎨 Customization

### Change LLM Model
Edit `script_generator.py`:
```python
llm = ChatGroq(
    model="your-desired-model",  # Change from "qwen/qwen3-32b"
    temperature=0.3,
    api_key=groq_api_key,
)
```

### Change Voice
Edit `voice_generator.py`:
```python
VOICE_ID = "JBFqnCBsd6RMkjVDRZzb"  # Different voice ID
```

### Change Video Model
Edit `video_generator.py`:
```python
model="Wan-AI/Wan2.2-T2V-A14B"  # Use different model
```

## 📊 Model Information

- **LLM**: Qwen 3 32B via Groq
- **Video Generation**: Wan2.2 (Text-to-Video)
- **Voice**: ElevenLabs Multilingual v2
- **Search**: Tavily AI Search

## 🐛 Troubleshooting

### Missing API Keys
```
❌ Missing Environment Variables
Please add the following to your .env file:
  - GROQ_API_KEY
```
**Solution**: Create `.env` file with all required keys

### Import Errors
```
ModuleNotFoundError: No module named 'langchain_groq'
```
**Solution**: Run `pip install -r requirements.txt`

### Storyboard JSON Parsing Error
**Solution**: The pipeline handles JSON parsing with fallback to raw text

### Voice Generation Failures
**Solution**: Verify ELEVENLABS_API_KEY is valid and has credits

## 📈 Performance Tips

- **Faster Processing**: Reduce search results in `research_node()` from 5 queries
- **Better Quality**: Increase LLM temperature from 0.3 to 0.7 for more creative output
- **Lower Cost**: Use faster LLM models available through Groq

## 🤝 Contributing

Feel free to extend the pipeline:
- Add new agent nodes to the graph
- Integrate different video/voice models
- Implement post-processing steps
- Add analytics and performance tracking

## 📄 License

This project is provided as-is for educational and commercial use.

## 🚀 Next Steps

1. **Set up API keys** in `.env`
2. **Install dependencies**: `pip install -r requirements.txt`
3. **Run the pipeline**: `python main.py`
4. **Review outputs** in the `scripts/` directory
5. **Edit and enhance** the generated content
6. **Create your YouTube video** using the generated assets

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Verify all API keys are valid
3. Ensure Python 3.13+ is installed
4. Review console output for specific error messages

---

**Happy Video Creating! 🎬✨**
