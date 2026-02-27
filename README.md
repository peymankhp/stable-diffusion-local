# Stable Diffusion Local Setup

A complete local Stable Diffusion setup for Intel Mac with multiple interface options.

## 🎯 Features

- ✅ **Command-line image generator** - Simple Python script
- ✅ **Web UI** - User-friendly Gradio interface
- ✅ **API Server** - REST API for integration with Open WebUI
- ✅ **CPU Support** - Works on Intel Mac without GPU
- ✅ **No Safety Checker** - Unrestricted image generation

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- 4-8GB RAM available
- Stable Diffusion v1.5 model (place in `models/Stable-diffusion/`)

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd stable-diffusion-webui

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install torch torchvision
pip install diffusers==0.27.0 huggingface_hub==0.20.3
pip install accelerate transformers safetensors
pip install gradio fastapi uvicorn
```

### Download Model

Download Stable Diffusion v1.5 model and place it in:
```
models/Stable-diffusion/v1-5-pruned-emaonly.safetensors
```

Download from: [Hugging Face](https://huggingface.co/runwayml/stable-diffusion-v1-5)

## 📖 Usage

### Option 1: Command Line

```bash
source venv/bin/activate
python simple_sd_generator.py "a beautiful sunset over mountains"
```

### Option 2: Web UI (Recommended)

```bash
source venv/bin/activate
python webui_simple.py
```

Open: http://localhost:7860

### Option 3: API Server + Open WebUI

**Terminal 1:**
```bash
source venv/bin/activate
python sd_api_server.py
```

**Terminal 2:**
```bash
docker run -d --name open-webui -p 3000:8080 \
  -v open-webui:/app/backend/data \
  --add-host=host.docker.internal:host-gateway \
  ghcr.io/open-webui/open-webui:main
```

Open: http://localhost:3000

Configure in Settings → Images:
- API URL: `http://host.docker.internal:8000/v1`

## 📁 Project Structure

```
.
├── simple_sd_generator.py      # Command-line generator
├── webui_simple.py             # Gradio web interface
├── sd_api_server.py            # FastAPI server for Open WebUI
├── models/
│   └── Stable-diffusion/       # Place your models here
├── STABLE_DIFFUSION_GUIDE.md   # Detailed usage guide
├── OPEN_WEBUI_SETUP.md         # Open WebUI setup
└── COMPLETE_SETUP_GUIDE.md     # Complete overview
```

## 🎨 Example Prompts

```
a serene mountain landscape at sunset, photorealistic, highly detailed
a cute robot playing guitar, digital art, colorful
a magical forest with glowing mushrooms, fantasy art
a futuristic city with flying cars, cyberpunk, neon lights
```

## ⚙️ Configuration

### Adjust Generation Quality

Edit the scripts to modify:
- `num_inference_steps`: 10-50 (default: 20)
- `guidance_scale`: 1-20 (default: 7.5)
- `height/width`: Image dimensions (default: 512x512)

### Performance on Intel Mac

- Generation time: 2-3 minutes per image on CPU
- Memory usage: 4-8GB RAM
- First run: Extra time for model loading

## 🔧 Troubleshooting

### Out of Memory
- Close other applications
- Reduce inference steps to 15
- Use smaller image dimensions

### Slow Generation
- Normal on CPU (10-20x slower than GPU)
- Reduce steps for faster generation
- Consider using fewer inference steps

### Import Errors
```bash
pip install torch==2.2.2 torchvision==0.17.2
pip install diffusers==0.27.0 huggingface_hub==0.20.3
```

## 📚 Documentation

- [STABLE_DIFFUSION_GUIDE.md](STABLE_DIFFUSION_GUIDE.md) - Usage tips and examples
- [OPEN_WEBUI_SETUP.md](OPEN_WEBUI_SETUP.md) - Open WebUI integration
- [COMPLETE_SETUP_GUIDE.md](COMPLETE_SETUP_GUIDE.md) - Full setup guide

## ⚠️ Important Notes

1. **CPU Generation**: Expect 2-5 minutes per image
2. **Safety Checker**: Disabled for unrestricted generation
3. **Local Use**: This setup is for local/personal use only
4. **License**: Respect Stable Diffusion license terms

## 🤝 Contributing

Feel free to submit issues and pull requests!

## 📄 License

This project is for educational and personal use. Stable Diffusion model has its own license terms.

## 🙏 Credits

- [Stable Diffusion](https://github.com/CompVis/stable-diffusion)
- [Diffusers](https://github.com/huggingface/diffusers)
- [Open WebUI](https://github.com/open-webui/open-webui)
- [Gradio](https://github.com/gradio-app/gradio)

---

**Happy creating! 🎨✨**
