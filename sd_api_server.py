#!/usr/bin/env python3
"""
Stable Diffusion API Server
Compatible with Open WebUI's image generation API
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import torch
from diffusers import StableDiffusionPipeline
import base64
from io import BytesIO
import uvicorn

app = FastAPI(title="Stable Diffusion API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global pipeline
pipe = None

class ImageRequest(BaseModel):
    prompt: str
    negative_prompt: str = ""
    steps: int = 20
    guidance_scale: float = 7.5
    width: int = 512
    height: int = 512
    seed: int = -1

class ImageResponse(BaseModel):
    image: str  # base64 encoded

def load_model():
    """Load the Stable Diffusion model"""
    global pipe
    if pipe is None:
        print("Loading Stable Diffusion model...")
        pipe = StableDiffusionPipeline.from_single_file(
            "models/Stable-diffusion/v1-5-pruned-emaonly.safetensors",
            torch_dtype=torch.float32,
            use_safetensors=True,
            safety_checker=None,  # Disable safety checker
            requires_safety_checker=False
        )
        pipe = pipe.to("cpu")
        print("Model loaded successfully!")
    return pipe

@app.on_event("startup")
async def startup_event():
    """Load model on startup"""
    load_model()

@app.get("/")
async def root():
    return {"status": "Stable Diffusion API is running", "version": "1.0"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/generate", response_model=ImageResponse)
async def generate_image(request: ImageRequest):
    """Generate an image from a prompt"""
    try:
        pipeline = load_model()
        
        # Set seed
        if request.seed == -1:
            generator = None
        else:
            generator = torch.Generator("cpu").manual_seed(request.seed)
        
        # Generate image
        result = pipeline(
            prompt=request.prompt,
            negative_prompt=request.negative_prompt if request.negative_prompt else None,
            num_inference_steps=request.steps,
            guidance_scale=request.guidance_scale,
            height=request.height,
            width=request.width,
            generator=generator
        )
        
        # Convert to base64
        image = result.images[0]
        buffered = BytesIO()
        image.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode()
        
        return ImageResponse(image=img_str)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/v1/images/generations")
async def openai_compatible_generate(request: dict):
    """OpenAI-compatible endpoint for Open WebUI"""
    try:
        prompt = request.get("prompt", "")
        n = request.get("n", 1)
        size = request.get("size", "512x512")
        
        # Parse size
        width, height = map(int, size.split("x"))
        
        pipeline = load_model()
        
        # Generate image
        result = pipeline(
            prompt=prompt,
            num_inference_steps=20,
            guidance_scale=7.5,
            height=height,
            width=width
        )
        
        # Convert to base64
        image = result.images[0]
        buffered = BytesIO()
        image.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode()
        
        return {
            "created": 1234567890,
            "data": [
                {
                    "url": f"data:image/png;base64,{img_str}",
                    "b64_json": img_str
                }
            ]
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    print("="*60)
    print("🚀 Starting Stable Diffusion API Server")
    print("="*60)
    print("\nAPI will be available at: http://localhost:8000")
    print("Documentation: http://localhost:8000/docs")
    print("\nWaiting for requests...\n")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )
