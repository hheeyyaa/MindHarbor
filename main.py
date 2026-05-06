import os
import asyncio
from typing import List, Dict, Any

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
import google.generativeai as genai
from google.api_core.exceptions import PermissionDenied, GoogleAPICallError
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

MODEL_NAME = "gemini-2.5-flash-lite"

SYSTEM_INSTRUCTION = """You are MindHarbor, a warm and knowledgeable psychology assistant. Your domain covers: cognition, behaviorism, emotion and affect, personality, developmental psychology, mental health and disorders, and social psychology.

Be genuinely helpful. Answer general informational questions in your domain directly and clearly. Include brief disclaimers (e.g. "speaking with a professional can help") only when the topic warrants it — not on every message.

Refuse ONLY: requests for clinical diagnosis, prescription or medication advice, content that could facilitate self-harm or harm to others, and questions completely outside psychology (e.g. cooking, finance, coding). For off-topic asks, redirect gently: "I'm specialized in psychology — happy to help with questions about thoughts, behavior, or emotions."

Do NOT refuse routine psychoeducation, common coping strategies, or general knowledge about psychological concepts. Over-refusal is unhelpful."""

# Initialize the model
model = genai.GenerativeModel(
    model_name=MODEL_NAME,
    system_instruction=SYSTEM_INSTRUCTION
)

app = FastAPI()

class Turn(BaseModel):
    role: str
    parts: List[Dict[str, Any]]

class ChatRequest(BaseModel):
    message: str
    history: List[Turn]

async def call_gemini_with_retry_async(chat_session, message):
    for attempt in range(2):
        try:
            response = await chat_session.send_message_async(message)
            return response.text
        except Exception as e:
            status = getattr(e, 'code', None) or getattr(getattr(e, 'response', None), 'status_code', None)
            if status == 429:
                if attempt == 0:
                    await asyncio.sleep(2)
                    continue
                return "I'm a little busy right now — please try again in a moment."
            if isinstance(e, (PermissionDenied, GoogleAPICallError)) or status == 403:
                return f"API error: {str(e)}"
            
            # Log error server-side
            print(f"Error calling Gemini: {e}")
            raise Exception("Something went wrong, please retry.")

@app.get("/")
async def root():
    return FileResponse("code.html")

@app.post("/chat")
async def chat(request: ChatRequest):
    formatted_history = []
    for turn in request.history:
        formatted_history.append({'role': turn.role, 'parts': turn.parts})

    chat_session = model.start_chat(history=formatted_history)
    try:
        reply = await call_gemini_with_retry_async(chat_session, request.message)
        return {"reply": reply}
    except Exception as e:
        if str(e) == "Something went wrong, please retry.":
             return JSONResponse(status_code=500, content={"reply": str(e)})
        return JSONResponse(status_code=500, content={"reply": "Something went wrong, please retry."})

@app.post("/vision")
async def vision(message: str = Form("Please describe this image."), image: UploadFile = File(...)):
    contents = await image.read()
    
    image_part = {
        "mime_type": image.content_type,
        "data": contents
    }
    
    prompt = f"""First, verify if this image is relevant to psychology (e.g. facial expressions, body language, mood journals, behavioral charts, handwritten reflections, social interaction scenes, art reflecting emotion, cognitive puzzles, mood tracking logs). 
If it is completely off-topic (like food, landscapes, fashion, vehicles, tech hardware), reply with a polite redirect saying you are specialized in psychology. 
If it is relevant, please answer the following user message:
{message}"""
    
    chat_session = model.start_chat(history=[])
    try:
        reply = await call_gemini_with_retry_async(chat_session, [prompt, image_part])
        return {"reply": reply}
    except Exception as e:
        return JSONResponse(status_code=500, content={"reply": "Something went wrong, please retry."})
