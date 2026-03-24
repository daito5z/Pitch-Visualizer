from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from utils.segment import split_text
from utils.prompt import generate_prompt
from utils.image_gen import generate_image
from fastapi.staticfiles import StaticFiles

app = FastAPI()
templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request, "index.html", {"request": request})


@app.post("/generate")
async def generate(request: Request, story: str = Form(...), style: str = Form(...)):

    segments = split_text(story)

    storyboard = []

    for segment in segments:
        prompt = generate_prompt(story, segment, style)
        image_url = generate_image(prompt)

        storyboard.append({
            "text": segment,
            "image": image_url
        })

    return templates.TemplateResponse(
        request,
        "result.html",
        {
            "storyboard": storyboard
        }
    )
