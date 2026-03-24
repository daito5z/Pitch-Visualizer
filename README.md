# 🎬 Pitch Visualizer: From Words to Storyboard

## 🚀 Overview

**Pitch Visualizer** is a Generative AI-powered web application that transforms plain text narratives into a visual storyboard.

It takes a short story (3–5 sentences), intelligently breaks it into scenes, enhances each scene using an LLM, and generates corresponding images to create a compelling visual sequence.

This tool helps automate the creative process of converting ideas into visual storytelling — especially useful for sales pitches, product demos, and presentations.

---

## ✨ Features

### ✅ Core Features

- 📝 Accepts narrative text input
- ✂️ Automatically segments text into scenes
- 🧠 Uses LLM (Gemini API) for prompt engineering
- 🎨 Generates images for each scene
- 🖼 Displays a storyboard in a clean UI

### 🚀 Bonus Features Implemented

- 🎨 **User-selectable styles** (Realistic, Cartoon, Cyberpunk, Watercolor)
- 🧠 **Context-aware prompt generation** (maintains story continuity)
- 💻 **Dynamic UI with grid-based storyboard layout**
- ⚡ **Free image generation (Pollinations API / Local Stable Diffusion fallback)**

---

## 🧠 How It Works

### Pipeline:

1. User inputs a story
2. Text is split into multiple scenes
3. Each scene is sent to Gemini along with the full story
4. Gemini generates a detailed image prompt
5. Image is generated using a free image API
6. Results are displayed as a storyboard

---

## 🛠️ Tech Stack

- **Backend:** FastAPI
- **Frontend:** HTML + Jinja2 Templates
- **LLM:** Gemini API (Google Generative AI)
- **Image Generation:**
  - Pollinations API (default - free)
  - Stable Diffusion (optional local setup)

- **Language:** Python

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/pitch-visualizer.git
cd pitch-visualizer
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Setup Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

---

### 5️⃣ Run the Application

```bash
uvicorn main:app --reload
```

---

### 6️⃣ Open in Browser

```text
http://127.0.0.1:8000
```

---

## 🧪 Sample Input

```text
A startup struggled to gain customers. Their marketing failed. They adopted AI tools. Their business grew rapidly.
```

---

## 🎯 Output

- A 4-panel storyboard
- Each panel contains:
  - AI-generated image
  - Corresponding scene text

---

## 🧩 Project Structure

```
pitch-visualizer/
│
├── main.py
├── utils/
│   ├── prompt.py
│   ├── image.py
│
├── templates/
│   ├── index.html
│   ├── result.html
│
├── static/
├── requirements.txt
└── README.md
```

---

## 🧠 Key Design Decisions

### 1. Context-Aware Prompt Engineering

Instead of generating prompts per sentence independently, the full story is passed along with each scene to maintain narrative consistency.

### 2. Style Injection

User-selected styles are appended to prompts to maintain visual consistency across all generated images.

### 3. Free API Usage

To ensure accessibility:

- Gemini API is used (free tier)
- Pollinations API is used for image generation (no API key required)

---

## ⚠️ Limitations

- Image consistency across scenes is not perfect
- Local Stable Diffusion can be slow on CPU
- Prompt quality depends on LLM output

---

## 🚀 Future Improvements

- 🧠 Character consistency across scenes
- ⚡ Parallel image generation for speed
- 🎬 Animation / slideshow mode
- 📊 Export as PPT or PDF
- 🖌️ More artistic styles

---

## 🙌 Conclusion

Pitch Visualizer demonstrates how Generative AI can bridge the gap between text and visual storytelling, automating a traditionally manual creative process.

---

## 📌 Author

**Venkata Dheeraj Garikapati**

---

## ⭐ If you like this project, give it a star!
