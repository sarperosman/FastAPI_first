from fastapi import FastAPI
from pydantic import BaseModel

# Create FastAPI application
app = FastAPI()

# Data model to be received from the user
class TextInput(BaseModel):
    text: str

# Endpoint working with POST request
@app.post("/analyze/")
def analyze_text(data: TextInput):
    text = data.text
    word_count = len(text.split())
    char_count = len(text)
    sentence_count = text.count(".") + text.count("!") + text.count("?")

    return {
        "text": text,
        "word_count": word_count,
        "char_count": char_count,
        "sentence_count": sentence_count
    }
