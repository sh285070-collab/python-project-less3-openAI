
# הגדרת אימות תעודות האבטחה באמצעות מאגר התעודות של Windows
# נטפרי מתקינה תעודת אבטחה במאגר התעודות של Windows, ולכן אנו משתמשים במאגר זה כדי לאמת את החיבור ל-OpenAI.
import truststore
truststore.inject_into_ssl()

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from openai import OpenAI, OpenAIError
from pydantic import BaseModel

# טעינת משתני הסביבה
load_dotenv()

# יצירת לקוח OpenAI
client = OpenAI()

# יצירת אפליקציית FastAPI
app = FastAPI()

# רשימת המודלים הנתמכים
MODELS = ["gpt-5.4", "gpt-5.4-mini"]


# מבנה הבקשה המתקבלת
class ChatRequest(BaseModel):
    model: str
    message: str


# החזרת רשימת המודלים
@app.get("/models")
def get_models():
    return MODELS


# שליחת הודעה וקבלת תשובה מ-OpenAI
@app.post("/chat")
def chat(request: ChatRequest):

    if request.model not in MODELS:
        raise HTTPException(
            status_code=400,
            detail="מודל לא קיים"
        )

    try:
        response = client.responses.create(
            model=request.model,
            input=request.message,
        )

        return {"response": response.output_text}

    except OpenAIError as e:
        raise HTTPException(
            status_code=502,
            detail=f"{type(e).__name__}: {e}"
        )
