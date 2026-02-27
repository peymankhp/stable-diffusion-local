#!/usr/bin/env python3
"""
Simple Web UI for Stable Diffusion
A user-friendly web interface for generating images
"""

import torch
from diffusers import StableDiffusionPipeline
import gradio as gr
import os

# Global variable to store the pipeline
pipe = None

def load_model(model_path="models/Stable-diffusion/v1-5-pruned-emaonly.safetensors"):
    """Load the Stable Diffusion model"""
    global pipe
    
    if pipe is None:
        print("Loading Stable Diffusion model...")
        pipe = StableDiffusionPipeline.from_single_file(
            model_path,
            torch_dtype=torch.float32,
            use_safetensors=True,
            safety_checker=None,  # Disable safety checker
            requires_safety_checker=False
        )
        pipe = pipe.to("cpu")
        print("Model loaded successfully!")
    
    return pipe

def generate_image(prompt, negative_prompt, steps, guidance_scale, seed):
    """Generate an image from the prompt"""
    
    # Load model if not already loaded
    pipeline = load_model()
    
    # Set seed for reproducibility
    if seed == -1:
        generator = None
    else:
        generator = torch.Generator("cpu").manual_seed(seed)
    
    # Generate image
    result = pipeline(
        prompt=prompt,
        negative_prompt=negative_prompt if negative_prompt else None,
        num_inference_steps=int(steps),
        guidance_scale=guidance_scale,
        generator=generator
    )
    
    return result.images[0]

# Create Gradio interface
with gr.Blocks(title="Stable Diffusion Web UI") as demo:
    gr.Markdown("""
    # 🎨 Stable Diffusion Image Generator
    Generate images from text descriptions using AI
    
    **Note**: Generation takes 2-3 minutes on CPU. Please be patient!
    """)
    
    with gr.Row():
        with gr.Column(scale=1):
            prompt = gr.Textbox(
                label="Prompt",
                placeholder="Describe the image you want to generate...",
                lines=3,
                value="a beautiful sunset over mountains, highly detailed, photorealistic"
            )
            
            negative_prompt = gr.Textbox(
                label="Negative Prompt (optional)",
                placeholder="What you don't want in the image...",
                lines=2,
                value="blurry, low quality, distorted, ugly"
            )
            
            with gr.Row():
                steps = gr.Slider(
                    minimum=10,
                    maximum=50,
                    value=20,
                    step=1,
                    label="Steps (more = better quality, slower)"
                )
                
                guidance_scale = gr.Slider(
                    minimum=1,
                    maximum=20,
                    value=7.5,
                    step=0.5,
                    label="Guidance Scale (how closely to follow prompt)"
                )
            
            seed = gr.Number(
                label="Seed (-1 for random)",
                value=-1,
                precision=0
            )
            
            generate_btn = gr.Button("🎨 Generate Image", variant="primary", size="lg")
            
            gr.Markdown("""
            ### 💡 Tips:
            - Be specific and descriptive in your prompts
            - Add style keywords: "photorealistic", "oil painting", "digital art"
            - Use negative prompts to avoid unwanted elements
            - Higher steps = better quality but slower
            - Same seed = same image (for reproducibility)
            """)
        
        with gr.Column(scale=1):
            output_image = gr.Image(label="Generated Image", type="pil")
            
            gr.Markdown("""
            ### 📝 Example Prompts:
            - "a serene Japanese garden with cherry blossoms, spring, peaceful"
            - "a futuristic city with flying cars, cyberpunk, neon lights, night"
            - "a cute robot playing guitar, digital art, colorful, detailed"
            - "portrait of a wise wizard, oil painting, dramatic lighting"
            - "a magical forest with glowing mushrooms, fantasy art, ethereal"
            """)
    
    # Connect the generate button
    generate_btn.click(
        fn=generate_image,
        inputs=[prompt, negative_prompt, steps, guidance_scale, seed],
        outputs=output_image
    )
    
    gr.Markdown("""
    ---
    **Performance Note**: Image generation on CPU takes 2-3 minutes. The interface may appear frozen during generation - this is normal!
    """)

if __name__ == "__main__":
    print("Starting Stable Diffusion Web UI...")
    print("Loading model (this may take a minute)...")
    
    # Pre-load the model
    load_model()
    
    print("\n" + "="*60)
    print("🚀 Web UI is starting!")
    print("="*60)
    print("\nOnce the server starts, open your browser to the URL shown below.")
    print("The interface will be ready to use!\n")
    
    # Launch the interface
    demo.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False,
        inbrowser=True  # Automatically open browser
    )
