---
title: Sketch to Image Generator
emoji: 🎨
colorFrom: gray
colorTo: pink
sdk: gradio
sdk_version: 4.22.0
app_file: app.py
pinned: false
---

# 🎨 Sketch to Image Generator (GenAI Project)

Upload a black-and-white sketch and enter a prompt to generate a colored, realistic image using Stable Diffusion.

---

## 🚀 Features

- Upload your own sketch or line drawing
- Describe how the image should look (prompt)
- Outputs a full-color image using AI

---

## 📦 How to Run

```bash
pip install -r requirements.txt
python app.py
```

---

## 🧠 Tech Stack

- Hugging Face `diffusers`
- `StableDiffusionImg2ImgPipeline`
- Gradio frontend

---

## 🖼️ Example Prompts

- "A futuristic car with neon lights"
- "A cozy cabin in the forest at sunset"

---

## 💡 Model

- [CompVis/stable-diffusion-v1-4](https://huggingface.co/CompVis/stable-diffusion-v1-4)