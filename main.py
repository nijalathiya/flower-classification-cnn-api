from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image, UnidentifiedImageError
import io
import numpy as np
import tensorflow as tf

app = FastAPI(
    title="Flower Classification CNN API",
    description="Upload a flower image to predict its class using a CNN model.",
    version="1.0.0",
)

# Allow requests from browser-based frontends. Restrict this later if needed.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# These class names and their order come from flower_cnn.ipynb:
# train_ds.class_names
CLASS_NAMES = ["daisy", "dandelion", "rose", "sunflower", "tulip"]

# Keep flower.keras in the same folder as this main.py file.
model = tf.keras.models.load_model("flower.keras")


@app.get("/")
def home():
    return {"message": "Flower Classification CNN API is running!"}


@app.get("/health")
def health():
    return {"status": "healthy", "model_loaded": model is not None}


@app.post("/predict")
async def predict_flower(file: UploadFile = File(...)):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Please upload an image file.")

    try:
        image_bytes = await file.read()
        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        image = image.resize((128, 128))

        # The model already contains Rescaling(1.0/255), so do not divide by 255 here.
        image_array = np.array(image, dtype=np.float32)
        image_array = np.expand_dims(image_array, axis=0)

        predictions = model.predict(image_array, verbose=0)[0]
        predicted_index = int(np.argmax(predictions))
        predicted_flower = CLASS_NAMES[predicted_index]
        confidence = float(predictions[predicted_index]) * 100

        all_predictions = {
            CLASS_NAMES[i]: round(float(predictions[i]) * 100, 2)
            for i in range(len(CLASS_NAMES))
        }

        return {
            "predicted_flower": predicted_flower,
            "confidence": round(confidence, 2),
            "all_probabilities": all_predictions,
        }

    except (UnidentifiedImageError, OSError):
        raise HTTPException(status_code=400, detail="The uploaded file is not a valid image.")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(exc)}")
