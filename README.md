# AI Nutritionist

A full-stack application for food nutritional analysis using FastAPI, React, and Google Gemini AI.

## Project Structure
- `Backend/`: FastAPI server with Gemini AI integration.
- `Frontend/templates/`: React application for the user interface.

## Quick Start

### 1. Backend
```bash
cd Backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
uvicorn app:app --reload --port 8000
```

### 2. Frontend
```bash
cd Frontend/templates
npm install
npm start
```

## Environment Variables
Create a `.env` file in the `Backend/` directory with:
```env
GEMINI_API_KEY=your_api_key_here
```

## Features
- AI-powered food image analysis.
- Detailed nutritional breakdown (calories, protein, carbs, fat).
- Health status and reasoning.
- Recommended portion sizes and frequency.
