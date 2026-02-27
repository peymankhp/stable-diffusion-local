#!/usr/bin/env python3
"""
Simple Stable Diffusion Image Generator
Uses the Diffusers library to generate images from text prompts
"""

import torch
from diffusers import StableDiffusionPipeline
import argparse

def generate_image(prompt, output_path="output.png", model_path="models/Stable-diffusion/v1-5-pruned-emaonly.safetensors"):
    """Generate an image from a text prompt using Stable Diffusion"""
    
    print(f"Loading model from {model_path}...")
    print("This may take a few minutes on first run...")
    
    # Load the pipeline without safety checker
    pipe = StableDiffusionPipeline.from_single_file(
        model_path,
        torch_dtype=torch.float32,  # Use float32 for CPU
        use_safetensors=True,
        safety_checker=None,  # Disable safety checker for unrestricted generation
        requires_safety_checker=False
    )
    
    # Move to CPU
    pipe = pipe.to("cpu")
    
    print(f"\nGenerating image for prompt: '{prompt}'")
    print("This will take several minutes on CPU...")
    
    # Generate image
    image = pipe(
        prompt,
        num_inference_steps=20,  # Fewer steps for faster generation
        guidance_scale=7.5
    ).images[0]
    
    # Save the image
    image.save(output_path)
    print(f"\nImage saved to: {output_path}")
    
    return image

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate images with Stable Diffusion")
    parser.add_argument("prompt", type=str, help="Text prompt for image generation")
    parser.add_argument("--output", "-o", type=str, default="output.png", help="Output image path")
    parser.add_argument("--model", "-m", type=str, default="models/Stable-diffusion/v1-5-pruned-emaonly.safetensors", help="Path to model file")
    
    args = parser.parse_args()
    
    generate_image(args.prompt, args.output, args.model)
