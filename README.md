# 📰 AI Article Summarizer with Text-to-Speech

> Transform lengthy articles into concise summaries and listen to them with natural-sounding AI voices

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-Apache%202.0-orange.svg)](LICENSE)
[![Qwen](https://img.shields.io/badge/Model-Qwen%200.6B-purple.svg)](https://huggingface.co/Qwen)
[![Kokoro TTS](https://img.shields.io/badge/TTS-Kokoro-indigo.svg)](https://github.com/thewh1teagle/kokoro-onnx)

An intelligent web application that scrapes articles from URLs, generates concise summaries using **Qwen 0.6B** language model, and converts them to natural speech using **Kokoro TTS**. Built with Flask and optimized for CPU-only deployment.

---

## ✨ Features

### 🎯 Core Functionality
- **Smart Article Extraction** - Automatically scrapes and extracts clean article text from any URL using Trafilatura
- **AI-Powered Summarization** - Leverages Qwen 0.6B model for accurate, context-aware summaries
- **Natural Text-to-Speech** - Multiple voice options with Kokoro TTS for audio playback
- **Dual Input Modes** - Summarize from URL or paste text directly
- **Proxy Fallback** - Optional proxy support for sites that block scraping

### 🎨 User Experience
- **Modern Glass Morphism UI** - Beautiful dark theme with glass effects and gradient borders
- **Animated Gradient Text** - Dynamic color-shifting title with smooth animations
- **Floating Particles Background** - Subtle animated particles for visual depth
- **Responsive Design** - Optimized for desktop, tablet, and mobile devices
- **Keyboard Shortcuts** - Full keyboard navigation support for power users
- **Smart Auto-paste** - Automatically detects and pastes URLs from clipboard

### ⚡ Performance
- **Multi-level Caching System** - Caches scraping, summaries, and audio for instant results
- **Memory Optimization** - Efficient torch memory management and garbage collection
- **Fast Response Times** - First run downloads models; subsequent requests are near-instant
- **Thread-Safe Operations** - Concurrent processing with proper locking mechanisms

### 🎵 Audio Features
- **Voice Selection Grid** - Choose from multiple AI voices with different characteristics
- **Audio Playback Controls** - Play, pause, and download generated audio
- **Voice Persistence** - Remembers your preferred voice selection
- **High-Quality Output** - Natural-sounding speech synthesis

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- 4GB+ RAM recommended
- Internet connection for first-time model downloads

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/sachinjain2000/article-summarizer.git
cd article-summarizer
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
python app.py
```

4. **Open your browser**
```
http://localhost:7860
```

---

## 🐳 Docker Deployment

### Build and Run
```bash
# Build the Docker image
docker build -t article-summarizer .

# Run the container
docker run -p 7860:7860 article-summarizer
```

### Using Docker Compose
```bash
docker-compose up
```

---

## 📖 Usage

### Summarize from URL
1. Select "URL" input mode
2. Paste any article URL
3. Click "Summarize"
4. View the generated summary
5. Optionally enable TTS to listen to the summary

### Summarize from Text
1. Select "Text" input mode
2. Paste or type your article text
3. Click "Summarize"
4. View the generated summary
5. Choose a voice and enable TTS if desired

### Keyboard Shortcuts
- `?` - Show/hide keyboard shortcuts help
- `Tab` - Switch between URL/Text input modes
- `Space` - Toggle TTS on/off
- `C` - Copy summary to clipboard
- `Ctrl+Enter` - Submit form from textarea
- `Escape` - Close shortcuts tooltip

---

## 🛠️ Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `SECRET_KEY` | Flask secret key for sessions | `change-me` |
| `ALLOW_PROXY_FALLBACK` | Enable proxy for blocked sites | `0` |
| `PORT` | Application port | `7860` |
| `CACHE_EXPIRY_HOURS` | Cache expiration time | `24` |
| `MAX_CACHE_SIZE` | Maximum cache entries | `100` |

### Model Configuration

The application uses:
- **Qwen/Qwen2.5-0.5B-Instruct** for summarization
- **Kokoro TTS** for text-to-speech synthesis

Models are automatically downloaded on first run and cached locally.

---

## 🏗️ Architecture

### Tech Stack
- **Backend**: Flask 2.3.3 + Gunicorn
- **ML Framework**: PyTorch 2.2.0+ with Transformers
- **Web Scraping**: Trafilatura 2.0.0+
- **TTS Engine**: Kokoro 0.9.4+
- **Audio Processing**: SoundFile, LibROSA, SciPy

### Project Structure
```
article-summarizer/
├── app.py                 # Main Flask application
├── main.py               # Alternative entry point
├── summarize_qwen.py     # Qwen model integration
├── requirements.txt      # Python dependencies
├── Dockerfile           # Docker configuration
├── templates/
│   └── index.html       # Frontend UI
├── static/              # Generated audio files
└── README.md           # This file
```

---

## 🎯 Performance Optimizations

### Caching Strategy
- **URL Scraping Cache** - 24-hour expiry, prevents redundant scraping
- **Summary Cache** - 24-hour expiry, instant results for repeated content
- **Audio Cache** - 24-hour expiry, stores generated TTS audio
- **LRU Management** - Automatic cleanup of old cache entries

### Memory Management
- **Torch Optimization** - Automatic GPU memory cleanup after inference
- **Garbage Collection** - Periodic cleanup to prevent memory leaks
- **Resource Cleanup** - Automatic removal of old audio files
- **Efficient Tokenization** - Optimized model parameters for CPU inference

---

## 🔧 Advanced Features

### Proxy Support
For sites that block direct scraping, enable proxy fallback:
```bash
export ALLOW_PROXY_FALLBACK=1
```

### Status Monitoring
Check application health and model loading status:
```
GET /status
```

Returns:
- Model loading status
- Cache statistics
- System health metrics

---

## 📊 API Endpoints

### POST `/summarize`
Generate summary from URL or text

**Request Body:**
```json
{
  "url": "https://example.com/article",
  "text": "Alternative text input",
  "enable_tts": true,
  "voice": "af_bella"
}
```

**Response:**
```json
{
  "summary": "Generated summary text",
  "audio_file": "path/to/audio.wav",
  "cached": false,
  "processing_time": 1.23
}
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

---

## 📝 License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Qwen Team** - For the excellent Qwen language models
- **Kokoro TTS** - For high-quality text-to-speech synthesis
- **Trafilatura** - For robust web scraping capabilities
- **Hugging Face** - For the Transformers library and model hosting

---

## 📧 Contact

**Sachin Jain**
- GitHub: [@sachinjain2000](https://github.com/sachinjain2000)

---

## 🌟 Star History

If you find this project useful, please consider giving it a star! ⭐

---

**Built with ❤️ using Flask, PyTorch, and AI**
