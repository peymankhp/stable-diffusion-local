# Open WebUI + Stable Diffusion Setup Guide

## 🎯 Overview

This guide will help you set up Open WebUI (a ChatGPT-like interface) with your local Stable Diffusion model for image generation.

## 📋 Prerequisites

- ✅ Docker installed (you have Docker 29.2.0)
- ✅ Stable Diffusion model (v1-5-pruned-emaonly.safetensors)
- ✅ Python environment with dependencies

## 🚀 Setup Steps

### Step 1: Start the Stable Diffusion API Server

The API server makes your Stable Diffusion model accessible to Open WebUI.

```bash
# Navigate to project directory
cd /Users/peimanparsa/stable-diffusion-webui

# Activate virtual environment
source venv/bin/activate

# Start the API server (in a separate terminal)
python sd_api_server.py
```

The API will be available at: `http://localhost:8000`

**Keep this terminal running!**

### Step 2: Install and Run Open WebUI

Open a **new terminal** and run:

```bash
# Pull and run Open WebUI with Docker
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v open-webui:/app/backend/data \
  --add-host=host.docker.internal:host-gateway \
  ghcr.io/open-webui/open-webui:main
```

**Access Open WebUI**: Open your browser to `http://localhost:3000`

### Step 3: Configure Stable Diffusion in Open WebUI

1. **Create an account** (first time only)
   - Open `http://localhost:3000`
   - Sign up with any email/password (stored locally)

2. **Go to Settings**
   - Click your profile icon (top right)
   - Select "Settings"

3. **Configure Image Generation**
   - Go to "Admin Settings" → "Images"
   - Or "Settings" → "Images" (depending on version)
   
4. **Add Stable Diffusion API**
   - **Image Generation Engine**: Select "OpenAI DALL-E"
   - **API Base URL**: `http://host.docker.internal:8000/v1`
   - **API Key**: Leave empty or use any text (not validated for local)
   - Click "Save"

### Step 4: Generate Images

In Open WebUI chat:

```
Generate an image of a beautiful sunset over mountains
```

Or use the image generation button in the interface!

## 🔧 Alternative: Automatic1111 API Compatibility

If you want to use AUTOMATIC1111 API format instead:

```bash
# Install additional dependencies
pip install fastapi uvicorn

# Use the provided sd_api_server.py
python sd_api_server.py
```

Then in Open WebUI:
- **API Base URL**: `http://host.docker.internal:8000`
- **API Type**: Custom/OpenAI Compatible

## 📝 Quick Commands Reference

### Start Everything

**Terminal 1** (Stable Diffusion API):
```bash
cd /Users/peimanparsa/stable-diffusion-webui
source venv/bin/activate
python sd_api_server.py
```

**Terminal 2** (Open WebUI - first time):
```bash
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v open-webui:/app/backend/data \
  --add-host=host.docker.internal:host-gateway \
  ghcr.io/open-webui/open-webui:main
```

**Terminal 2** (Open WebUI - subsequent runs):
```bash
docker start open-webui
```

### Stop Everything

```bash
# Stop Open WebUI
docker stop open-webui

# Stop API server (Ctrl+C in Terminal 1)
```

### Check Status

```bash
# Check if Open WebUI is running
docker ps | grep open-webui

# Check API server
curl http://localhost:8000/health
```

## 🌐 Access URLs

- **Open WebUI**: http://localhost:3000
- **SD API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## 💡 Usage Tips

### In Open WebUI Chat

Generate images by typing:
- "Generate an image of [description]"
- "Create a picture of [description]"
- "Draw [description]"

### Example Prompts

```
Generate an image of a serene Japanese garden with cherry blossoms

Create a picture of a futuristic city with flying cars, cyberpunk style

Draw a cute robot playing guitar, digital art style
```

## ⚙️ Configuration Options

### Adjust Generation Settings

Edit `sd_api_server.py` to change defaults:

```python
# Line ~80-85, modify these values:
num_inference_steps=20,  # More = better quality (10-50)
guidance_scale=7.5,      # How closely to follow prompt (1-20)
height=512,              # Image height
width=512,               # Image width
```

### Performance Tuning

For faster generation (lower quality):
```python
num_inference_steps=15  # Faster
```

For better quality (slower):
```python
num_inference_steps=30  # Better quality
```

## 🐛 Troubleshooting

### Open WebUI can't connect to API

**Check API is running:**
```bash
curl http://localhost:8000/health
```

**Check Docker network:**
```bash
docker exec open-webui ping host.docker.internal
```

**Solution**: Make sure `sd_api_server.py` is running in Terminal 1

### Images not generating

1. Check API server logs (Terminal 1)
2. Verify model path in `sd_api_server.py`
3. Ensure enough RAM (4-8GB needed)

### Docker issues

**Remove and recreate container:**
```bash
docker stop open-webui
docker rm open-webui
# Then run the docker run command again
```

**Check Docker is running:**
```bash
docker ps
```

### API Server won't start

**Check port 8000 is free:**
```bash
lsof -i :8000
```

**Kill process if needed:**
```bash
kill -9 <PID>
```

## 🎨 Advanced: Multiple Models

To use different models, modify `sd_api_server.py`:

```python
# Change model path (line ~30)
pipe = StableDiffusionPipeline.from_single_file(
    "models/Stable-diffusion/your-other-model.safetensors",
    ...
)
```

## 📚 Additional Resources

- [Open WebUI Documentation](https://docs.openwebui.com/)
- [Open WebUI GitHub](https://github.com/open-webui/open-webui)
- [Stable Diffusion Guide](./STABLE_DIFFUSION_GUIDE.md)

## ⚠️ Important Notes

1. **Performance**: Image generation takes 2-3 minutes on CPU
2. **Memory**: Requires 4-8GB RAM during generation
3. **First Run**: Model loading takes extra time
4. **Local Only**: This setup is for local use only
5. **Data Storage**: Open WebUI data is stored in Docker volume

## 🎯 Quick Start Summary

```bash
# Terminal 1: Start SD API
cd /Users/peimanparsa/stable-diffusion-webui
source venv/bin/activate
python sd_api_server.py

# Terminal 2: Start Open WebUI (first time)
docker run -d --name open-webui -p 3000:8080 \
  -v open-webui:/app/backend/data \
  --add-host=host.docker.internal:host-gateway \
  ghcr.io/open-webui/open-webui:main

# Open browser to http://localhost:3000
# Configure API: http://host.docker.internal:8000/v1
# Start generating images!
```

---

**Enjoy your ChatGPT-like interface with local Stable Diffusion! 🎨✨**
