# Stable Diffusion Setup Guide - Intel Mac

## ✅ Successfully Installed: Simple Diffusers-based Generator

You now have a working Stable Diffusion image generator using the Diffusers library!

## 📍 Location
- **Project Directory**: `/Users/peimanparsa/stable-diffusion-webui/`
- **Generator Script**: `simple_sd_generator.py`
- **Model**: `models/Stable-diffusion/v1-5-pruned-emaonly.safetensors`

## 🚀 How to Use

### Basic Usage

```bash
# Activate the virtual environment
source venv/bin/activate

# Generate an image
python simple_sd_generator.py "your prompt here"

# Example:
python simple_sd_generator.py "a cat wearing a hat"
```

### Advanced Options

```bash
# Specify output filename
python simple_sd_generator.py "a beautiful landscape" --output my_image.png

# Use a different model (if you have one)
python simple_sd_generator.py "a portrait" --model path/to/model.safetensors
```

## ⏱️ Performance Expectations

- **Generation Time**: 2-3 minutes per image on Intel Mac CPU
- **Image Size**: 512x512 pixels (default for SD 1.5)
- **Steps**: 20 inference steps (balance between quality and speed)

## 💡 Tips for Better Results

### Good Prompts
- Be specific and descriptive
- Include style keywords: "photorealistic", "oil painting", "digital art"
- Add quality modifiers: "highly detailed", "8k", "masterpiece"

### Example Prompts
```
"a serene mountain landscape at sunset, photorealistic, highly detailed"
"a cute robot playing guitar, digital art, vibrant colors"
"portrait of a wise old wizard, oil painting style, dramatic lighting"
"a futuristic city with flying cars, cyberpunk style, neon lights"
```

## 🔧 Technical Details

### Installed Components
- **Python**: 3.10.19
- **PyTorch**: 2.2.2 (CPU version)
- **Diffusers**: 0.27.0
- **Model**: Stable Diffusion v1.5

### System Configuration
- **Device**: CPU (Intel Mac)
- **Precision**: float32 (required for CPU)
- **Memory**: Uses system RAM (expect 4-8GB usage during generation)

## 📝 Customization

You can modify `simple_sd_generator.py` to:
- Change number of inference steps (more = better quality, slower)
- Adjust guidance scale (7.5 is default, higher = more prompt adherence)
- Change image dimensions
- Add negative prompts
- Generate multiple images

### Example Modifications

```python
# In simple_sd_generator.py, modify the pipe() call:

image = pipe(
    prompt,
    negative_prompt="blurry, low quality, distorted",  # What to avoid
    num_inference_steps=30,  # More steps = better quality
    guidance_scale=8.5,  # Higher = follows prompt more closely
    height=768,  # Custom height
    width=768,   # Custom width
).images[0]
```

## 🐛 Troubleshooting

### Out of Memory
- Close other applications
- Reduce inference steps to 15
- Restart your Mac

### Slow Generation
- This is normal on CPU
- Consider using fewer inference steps (15-20)
- Intel Macs are 10-20x slower than GPU

### Import Errors
```bash
# Reinstall dependencies
source venv/bin/activate
pip install torch==2.2.2 torchvision==0.17.2
pip install diffusers==0.27.0 huggingface_hub==0.20.3
pip install accelerate transformers safetensors
```

## 🎨 Alternative Interfaces (Not Installed)

If you want a web UI in the future, consider:

1. **ComfyUI** - Modern node-based interface
2. **InvokeAI** - User-friendly web UI
3. **Fooocus** - Simplified Midjourney-like interface

These require additional setup but provide better user interfaces.

## 📚 Resources

- [Stable Diffusion Prompt Guide](https://stable-diffusion-art.com/prompt-guide/)
- [Diffusers Documentation](https://huggingface.co/docs/diffusers/)
- [Prompt Engineering Tips](https://prompthero.com/stable-diffusion-prompt-guide)

## ⚠️ Important Notes

1. **CPU Generation is Slow**: Expect 2-5 minutes per image
2. **First Run**: Initial model loading takes extra time
3. **Safety**: The safety checker is disabled in this setup
4. **License**: Respect the Stable Diffusion license terms
5. **Storage**: Generated images are saved in the current directory

## 🎯 Quick Start Example

```bash
cd /Users/peimanparsa/stable-diffusion-webui
source venv/bin/activate
python simple_sd_generator.py "a magical forest with glowing mushrooms, fantasy art"
```

Your image will be saved as `output.png`!

---

**Enjoy creating AI-generated art! 🎨✨**
