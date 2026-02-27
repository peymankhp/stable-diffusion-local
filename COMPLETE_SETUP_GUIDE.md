# 🎨 Complete Stable Diffusion Setup Guide

## ✅ Current Status

Your Stable Diffusion system is **READY TO USE**! Here's what's working:

### 🟢 Working Now
1. ✅ **Stable Diffusion API Server** - Running on http://localhost:8000
2. ✅ **Python Command-Line Generator** - `simple_sd_generator.py`
3. ✅ **Simple Web UI** - `webui_simple.py` (Gradio-based)

### 🟡 Needs Docker Running
- **Open WebUI** - Requires Docker Desktop to be started

---

## 🚀 Three Ways to Use Stable Diffusion

### Option 1: Command Line (Simplest - Working Now!)

```bash
cd /Users/peimanparsa/stable-diffusion-webui
source venv/bin/activate
python simple_sd_generator.py "a beautiful sunset" --output sunset.png
```

**Pros**: Simple, fast to start
**Cons**: No visual interface

---

### Option 2: Simple Web UI (Working Now!)

```bash
cd /Users/peimanparsa/stable-diffusion-webui
source venv/bin/activate
python webui_simple.py
```

Then open: http://localhost:7860

**Pros**: User-friendly web interface, easy to use
**Cons**: Basic features only

---

### Option 3: Open WebUI (ChatGPT-like - Requires Docker)

This gives you a ChatGPT-style interface where you can chat AND generate images!

#### Prerequisites
1. **Start Docker Desktop**
   - Open Docker Desktop application on your Mac
   - Wait for it to fully start (whale icon in menu bar)

#### Setup Steps

**Terminal 1** - Start Stable Diffusion API:
```bash
cd /Users/peimanparsa/stable-diffusion-webui
source venv/bin/activate
python sd_api_server.py
```
Keep this running!

**Terminal 2** - Start Open WebUI:
```bash
# First time only
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v open-webui:/app/backend/data \
  --add-host=host.docker.internal:host-gateway \
  ghcr.io/open-webui/open-webui:main

# Subsequent times
docker start open-webui
```

**Browser** - Configure:
1. Open http://localhost:3000
2. Create account (stored locally)
3. Go to Settings → Images
4. Set API URL: `http://host.docker.internal:8000/v1`
5. Save and start generating!

**Pros**: Best interface, ChatGPT-like experience
**Cons**: Requires Docker Desktop running

---

## 📊 Quick Comparison

| Feature | Command Line | Simple Web UI | Open WebUI |
|---------|-------------|---------------|------------|
| Ease of Use | ⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Setup Time | Instant | Instant | 5 minutes |
| Interface | Terminal | Web Form | ChatGPT-like |
| Requirements | Python only | Python only | Docker + Python |
| Status | ✅ Ready | ✅ Ready | 🟡 Needs Docker |

---

## 🎯 Recommended: Start with Simple Web UI

The easiest way to get started right now:

```bash
cd /Users/peimanparsa/stable-diffusion-webui
source venv/bin/activate
python webui_simple.py
```

Your browser will automatically open to http://localhost:7860

### Using the Simple Web UI

1. **Enter your prompt** in the text box
2. **Adjust settings** (optional):
   - Steps: 20 is good (more = better quality, slower)
   - Guidance Scale: 7.5 is default
   - Seed: -1 for random, or set a number for reproducible results
3. **Click "Generate Image"**
4. **Wait 2-3 minutes** (CPU generation is slow)
5. **Download or save** your generated image!

---

## 💡 Example Prompts to Try

### Landscapes
```
a serene mountain landscape at sunset, photorealistic, highly detailed
a magical forest with glowing mushrooms, fantasy art, ethereal lighting
```

### Characters
```
portrait of a wise wizard, oil painting style, dramatic lighting
a cute robot playing guitar, digital art, colorful, detailed
```

### Scenes
```
a futuristic city with flying cars, cyberpunk, neon lights, night scene
a cozy coffee shop interior, warm lighting, plants, comfortable
```

### Abstract
```
abstract geometric patterns, vibrant colors, modern art style
cosmic nebula with swirling colors, space art, detailed
```

---

## ⚙️ Current System Status

### ✅ What's Running
- **Stable Diffusion API**: http://localhost:8000 (Port 8000)
  - Process ID: 37208
  - Status: Active and ready

### 📁 Files Created
- `simple_sd_generator.py` - Command-line generator
- `webui_simple.py` - Simple web interface
- `sd_api_server.py` - API server for Open WebUI
- `STABLE_DIFFUSION_GUIDE.md` - Detailed usage guide
- `OPEN_WEBUI_SETUP.md` - Open WebUI setup instructions

### 🗂️ Model Location
- Model: `models/Stable-diffusion/v1-5-pruned-emaonly.safetensors`
- Size: ~4GB
- Type: Stable Diffusion v1.5

---

## 🔧 Troubleshooting

### API Server Issues

**Check if running:**
```bash
lsof -i :8000
```

**Restart if needed:**
```bash
# Find and kill process
ps aux | grep sd_api_server
kill <PID>

# Start again
cd /Users/peimanparsa/stable-diffusion-webui
source venv/bin/activate
python sd_api_server.py
```

### Docker Issues

**Start Docker Desktop:**
1. Open Docker Desktop app
2. Wait for whale icon to appear in menu bar
3. Try docker command again

**Check Docker status:**
```bash
docker ps
```

### Generation Too Slow

This is normal on Intel Mac CPU. To speed up:
- Reduce steps to 15 (in web UI or code)
- Use smaller image sizes
- Close other applications

### Out of Memory

- Close other applications
- Restart your Mac
- Reduce image size to 512x512

---

## 📚 Documentation Files

1. **STABLE_DIFFUSION_GUIDE.md** - Basic usage and tips
2. **OPEN_WEBUI_SETUP.md** - Open WebUI detailed setup
3. **COMPLETE_SETUP_GUIDE.md** - This file (overview)

---

## 🎬 Quick Start Right Now

**Fastest way to generate an image:**

```bash
cd /Users/peimanparsa/stable-diffusion-webui
source venv/bin/activate
python webui_simple.py
```

Browser opens automatically → Enter prompt → Click Generate → Wait 2-3 minutes → Done!

---

## 🆘 Need Help?

### Common Commands

**Check what's running:**
```bash
lsof -i :8000  # API server
lsof -i :7860  # Simple Web UI
lsof -i :3000  # Open WebUI
```

**Stop everything:**
```bash
# Kill API server
pkill -f sd_api_server

# Stop Open WebUI
docker stop open-webui

# Stop Simple Web UI (Ctrl+C in terminal)
```

**Start fresh:**
```bash
cd /Users/peimanparsa/stable-diffusion-webui
source venv/bin/activate
python webui_simple.py
```

---

## 🎉 You're All Set!

Your Stable Diffusion system is ready to create amazing AI-generated images. Start with the Simple Web UI and explore from there!

**Happy creating! 🎨✨**
