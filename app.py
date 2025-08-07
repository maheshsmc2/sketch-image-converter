import gradio as gr
from transform import generate_image

def run_inference(image, prompt):
    return generate_image(image, prompt)

with gr.Blocks() as demo:
    gr.Markdown("# 🎨 Sketch to Image Generator")
    gr.Markdown("Upload a sketch and enter a prompt to generate a realistic, colored version using AI.")

    with gr.Row():
        with gr.Column():
            image_input = gr.Image(label="Upload Sketch", type="pil")
            prompt_input = gr.Textbox(label="Prompt", placeholder="e.g. A realistic colored house")

        with gr.Column():
            output_image = gr.Image(label="Generated Image")

    generate_btn = gr.Button("Generate Image 🎨")
    generate_btn.click(fn=run_inference, inputs=[image_input, prompt_input], outputs=output_image)

demo.launch()