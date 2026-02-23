import os
import io
import numpy as np
from PIL import Image
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import tensorflow as tf
from tensorflow.keras.applications import EfficientNetB0
from tensorflow.keras.applications.efficientnet import preprocess_input, decode_predictions

app = FastAPI(title="EcoTrack AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = EfficientNetB0(weights="imagenet")
print("✅ Using EfficientNetB0 (ImageNet pretrained)")

UPLOAD_DIR = "user_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def carbon_severity(value):
    if value <= 2:
        return "Low"
    elif value <= 5:
        return "Medium"
    else:
        return "High"

def map_to_waste_category(label):

    label = label.lower()

    if "bottle" in label or "plastic" in label:
        carbon = 6.0
        return {
            "category": "plastic",
            "bin_color": "blue",
            "carbon_kg": carbon,
            "severity": carbon_severity(carbon),
            "suggestion": "Rinse and recycle. Avoid single-use plastics."
        }

    elif "newspaper" in label or "paper" in label:
        carbon = 1.5
        return {
            "category": "paper",
            "bin_color": "green",
            "carbon_kg": carbon,
            "severity": carbon_severity(carbon),
            "suggestion": "Reuse or recycle in dry waste bin."
        }

    elif "can" in label or "metal" in label:
        carbon = 8.0
        return {
            "category": "metal",
            "bin_color": "yellow",
            "carbon_kg": carbon,
            "severity": carbon_severity(carbon),
            "suggestion": "Crush and recycle to save energy."
        }

    elif "glass" in label:
        carbon = 4.0
        return {
            "category": "glass",
            "bin_color": "blue",
            "carbon_kg": carbon,
            "severity": carbon_severity(carbon),
            "suggestion": "Separate and recycle properly."
        }

    else:
        carbon = 3.0
        return {
            "category": "trash",
            "bin_color": "black",
            "carbon_kg": carbon,
            "severity": carbon_severity(carbon),
            "suggestion": "Dispose responsibly."
        }

def preprocess_image(image_bytes):
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    img = img.resize((224, 224))
    img_array = tf.keras.utils.img_to_array(img)
    img_array = preprocess_input(img_array)
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

@app.get("/")
def home():
    return {"message": "EcoTrack Backend Running 🚀"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        img = Image.open(io.BytesIO(contents)).convert("RGB")

        width, height = img.size
        grid_size = 3

        detections = []
        total_carbon = 0

        for row in range(grid_size):
            for col in range(grid_size):

                left = col * width // grid_size
                top = row * height // grid_size
                right = (col + 1) * width // grid_size
                bottom = (row + 1) * height // grid_size

                patch = img.crop((left, top, right, bottom))
                patch = patch.resize((224, 224))

                img_array = tf.keras.utils.img_to_array(patch)
                img_array = preprocess_input(img_array)
                img_array = np.expand_dims(img_array, axis=0)

                preds = model.predict(img_array)
                decoded = decode_predictions(preds, top=1)[0][0]

                label = decoded[1]
                confidence = float(decoded[2])

                if confidence > 0.60:

                    mapped = map_to_waste_category(label)

                    total_carbon += mapped["carbon_kg"]

                    detections.append({
                        "region": f"Row {row+1}, Col {col+1}",
                        "detected_object": label,
                        "confidence": round(confidence, 2),
                        "waste_category": mapped["category"],
                        "bin_color": mapped["bin_color"],
                        "carbon": mapped["carbon_kg"],
                        "severity": mapped["severity"],
                        "suggestion": mapped["suggestion"]
                    })

        return {
            "detections": detections,
            "total_regions_detected": len(detections),
            "total_estimated_carbon": total_carbon
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))