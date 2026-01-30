from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import torch
from transformers import BertTokenizer, BertForSequenceClassification
import os

app = FastAPI(
    title="IMDB Movie Review Sentiment Analysis",
    description="A professional tool for analyzing movie review sentiments using BERT model",
    version="1.0.0"
)

if not os.path.exists("static"):
    os.makedirs("static")

if not os.path.exists("templates"):
    os.makedirs("templates")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

model_path = "./model/BERTModel"
tokenizer = BertTokenizer.from_pretrained(model_path)
model = BertForSequenceClassification.from_pretrained(model_path)
model.eval()

@app.get("/")
async def root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/predict")
async def predict(request: Request, review: str = Form(...)):
    inputs = tokenizer(review, return_tensors="pt", truncation=True, padding=True, max_length=512)
    
    with torch.no_grad():
        outputs = model(**inputs)
        predictions = torch.argmax(outputs.logits, dim=1)
        confidence = torch.softmax(outputs.logits, dim=1).max().item()
    
    sentiment = "Positive" if predictions.item() == 1 else "Negative"
    confidence_percent = round(confidence * 100, 2)
    
    return templates.TemplateResponse("index.html", {
        "request": request,
        "review": review,
        "sentiment": sentiment,
        "confidence": confidence_percent,
        "label": predictions.item()
    })

@app.post("/api/predict")
async def api_predict(review: str):
    inputs = tokenizer(review, return_tensors="pt", truncation=True, padding=True, max_length=512)
    
    with torch.no_grad():
        outputs = model(**inputs)
        predictions = torch.argmax(outputs.logits, dim=1)
        confidence = torch.softmax(outputs.logits, dim=1).max().item()
    
    sentiment = "Positive" if predictions.item() == 1 else "Negative"
    confidence_percent = round(confidence * 100, 2)
    
    return {
        "review": review,
        "sentiment": sentiment,
        "label": predictions.item(),
        "confidence": confidence_percent
    }
