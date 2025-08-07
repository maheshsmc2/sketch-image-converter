from diffusers import StableDiffusionImg2ImgPipeline
import torch

pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
    "CompVis/stable-diffusion-v1-4",
    revision="fp16",
    torch_dtype=torch.float16
).to("cuda" if torch.cuda.is_available() else "cpu")

def generate_image(image, prompt):
    image = image.convert("RGB").resize((512, 512))
    result = pipe(prompt=prompt, image=image, strength=0.75, guidance_scale=7.5)
    return result.images[0]