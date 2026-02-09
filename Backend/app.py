from fastapi import FastAPI, File, UploadFile, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import google.generativeai as genai
from PIL import Image
import io
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-flash-latest")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/analyze")
async def analyze_food(image: UploadFile = File(...)):
    try:
        image_bytes = await image.read()
        img = Image.open(io.BytesIO(image_bytes))

        # Optimization: Resize if too large
        max_size = (800, 800)
        img.thumbnail(max_size)

        prompt = """
        You are a nutrition expert. Analyze the food in this image.

        Respond ONLY in valid JSON format with this structure:
        {
          "food_name": "Name of the dish",
          "healthy_ingredients": ["ingredient 1", "ingredient 2"],
          "unhealthy_ingredients": ["ingredient 3", "ingredient 4"],
          "health_status": "Healthy" or "Unhealthy" or "Moderate",
          "health_reasoning": "Detailed explanation of why it is healthy or not. Mention the pros and cons.",
          "recommendation": "Advice on portion size and frequency of consumption (e.g., 'Good for daily lunch', 'Eat sparingly as a treat').",
          "nutritional_breakdown": {
            "calories": "Approximate calories",
            "protein": "Approximate protein",
            "carbs": "Approximate carbs",
            "fat": "Approximate fat"
          }
        }
        """

        # Use async generation for better concurrency
        response = await model.generate_content_async([img, prompt])
        
        # Extract JSON text from the response (handling potential markdown code blocks)
        response_text = response.text.replace("```json", "").replace("```", "").strip()
        
        import json
        try:
            food_data = json.loads(response_text)
        except json.JSONDecodeError:
            # Fallback if model fails to return pure JSON
            return JSONResponse(status_code=500, content={"error": "Failed to parse AI response"})

        return JSONResponse(food_data)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return JSONResponse(status_code=500, content={"error": str(e)})
