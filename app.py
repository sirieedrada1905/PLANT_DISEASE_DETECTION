import os
import io
import json
import numpy as np
import tensorflow as tf

from flask import Flask, request, jsonify, render_template
from PIL import Image, ImageOps, UnidentifiedImageError
from remedies import get_remedy

# -----------------------------------
# APPLICATION CONFIGURATION
# -----------------------------------

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "plant_disease_model_v2.keras"
)

CLASS_PATH = os.path.join(
    BASE_DIR, "models", "class_names.json"
)

IMG_SIZE = (224, 224)
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB

app.config["MAX_CONTENT_LENGTH"] = MAX_FILE_SIZE

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png"}

# -----------------------------------
# LOAD MODEL AND CLASS NAMES
# -----------------------------------

print("Loading Plant Disease Detection Model...")

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("V2 model file not found!")

if not os.path.exists(CLASS_PATH):
    raise FileNotFoundError("Class names file not found!")

model = tf.keras.models.load_model(MODEL_PATH)

with open(CLASS_PATH, "r") as file:
    class_names = json.load(file)

if len(class_names) != model.output_shape[-1]:
    raise ValueError("Model output and class names do not match!")

print("Model loaded successfully!")
print("Number of classes:", len(class_names))


# -----------------------------------
# HELPER FUNCTIONS
# -----------------------------------

def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


def format_disease_name(class_name):
    return (
        class_name
        .replace("___", " - ")
        .replace("__", " - ")
        .replace("_", " ")
    )


def get_plant_name(class_name):
    if class_name.startswith("Pepper"):
        return "Pepper"
    elif class_name.startswith("Potato"):
        return "Potato"
    elif class_name.startswith("Tomato"):
        return "Tomato"

    return "Unknown"


# -----------------------------------
# HOME ROUTE
# -----------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# -----------------------------------
# PREDICTION ROUTE
# -----------------------------------

@app.route("/predict", methods=["POST"])
def predict():

    if "image" not in request.files:
        return jsonify({
            "error": "No image uploaded. Please select an image."
        }), 400

    file = request.files["image"]

    if file.filename == "":
        return jsonify({
            "error": "No file selected."
        }), 400

    if not allowed_file(file.filename):
        return jsonify({
            "error": "Only JPG, JPEG and PNG images are supported."
        }), 400

    try:
        image_bytes = file.read()

        if not image_bytes:
            return jsonify({
                "error": "Uploaded file is empty."
            }), 400

        if len(image_bytes) > MAX_FILE_SIZE:
            return jsonify({
                "error": "Image size must be below 5 MB."
            }), 413

        # Verify image validity
        with Image.open(io.BytesIO(image_bytes)) as img:
            img.verify()

        # Reopen and preprocess image
        with Image.open(io.BytesIO(image_bytes)) as img:
            img = ImageOps.exif_transpose(img)
            img = img.convert("RGB")
            img = img.resize(IMG_SIZE, Image.Resampling.BILINEAR)

            image_array = np.asarray(img, dtype=np.float32)

            # Apply same preprocessing used during training
            image_array = np.asarray(img, dtype=np.float32)

            # Add batch dimension
            image_array = np.expand_dims(image_array, axis=0)

            # Add batch dimension
            image_array = np.expand_dims(image_array, axis=0)

        # Model prediction
        predictions = model.predict(image_array, verbose=0)[0]

        predicted_index = int(np.argmax(predictions))

        predicted_class = class_names[predicted_index]

        confidence = float(predictions[predicted_index]) * 100

        is_healthy = predicted_class.lower().endswith("healthy")

        top_indices = np.argsort(predictions)[-3:][::-1]

        top_predictions = []

        for index in top_indices:
            top_predictions.append({
                "disease": format_disease_name(class_names[int(index)]),
                "confidence": round(float(predictions[index]) * 100, 2)
            })

        return jsonify({
            "success": True,
            "plant": get_plant_name(predicted_class),
            "predicted_class": predicted_class,
            "disease": format_disease_name(predicted_class),
            "is_healthy": is_healthy,
            "status": "Healthy" if is_healthy else "Disease Detected",
            "confidence": round(confidence, 2),
            "top_predictions": top_predictions,
            "note": "Predictions are limited to the 15 classes used during model training."
        })

    except (UnidentifiedImageError, OSError, ValueError):
        return jsonify({
            "error": "Invalid or corrupted image. Please upload a valid leaf image."
        }), 400

    except Exception as error:
        print("Prediction error:", error)

        return jsonify({
            "error": "Something went wrong while processing the image."
        }), 500


# -----------------------------------
# REMEDIES ROUTE
# -----------------------------------

@app.route("/remedies", methods=["POST"])
def get_disease_remedies():

    data = request.get_json()

    if not data:
        return jsonify({
            "success": False,
            "message": "Invalid request data"
        }), 400

    predicted_class = data.get("predicted_class")

    if not predicted_class:
        return jsonify({
            "success": False,
            "message": "Disease name is missing"
        }), 400

    remedy_info = get_remedy(predicted_class)

    return jsonify({
        "success": True,
        "disease": format_disease_name(predicted_class),
        "plant": get_plant_name(predicted_class),
        "remedies": remedy_info
    })


# -----------------------------------
# RUN APPLICATION
# -----------------------------------

if __name__ == "__main__":
    app.run(debug=True)
