
import os
import json
import numpy as np
import tensorflow as tf

print("\nLoading Plant Disease Detection Model...")

# Get project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# File paths
MODEL_PATH = os.path.join(
    BASE_DIR, "models", "plant_disease_model_v2.keras"
)

CLASS_PATH = os.path.join(
    BASE_DIR, "models", "class_names.json"
)
IMAGE_PATH = os.path.join(BASE_DIR, "test_leaf (2).JPG")

# Check model file
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"Model file not found: {MODEL_PATH}"
    )

# Check class names file
if not os.path.exists(CLASS_PATH):
    raise FileNotFoundError(
        f"Class names file not found: {CLASS_PATH}"
    )

# Check test image
if not os.path.exists(IMAGE_PATH):
    raise FileNotFoundError(
        f"Test image not found: {IMAGE_PATH}"
    )

# Load trained model
model = tf.keras.models.load_model(MODEL_PATH)

print("Model loaded successfully!")

# Load class names
with open(CLASS_PATH, "r") as file:
    class_names = json.load(file)

print("Classes loaded:", len(class_names))

# Load test image
image = tf.keras.utils.load_img(
    IMAGE_PATH,
    target_size=(224, 224)
)

# Convert image into array
image_array = tf.keras.utils.img_to_array(image)

# Add batch dimension
image_array = np.expand_dims(image_array, axis=0)

# Predict
print("\nPredicting plant disease...")

predictions = model.predict(image_array, verbose=0)

# Get highest probability class
predicted_index = int(np.argmax(predictions[0]))

predicted_disease = class_names[predicted_index]

confidence = float(predictions[0][predicted_index]) * 100

# Display results
print("\n====================================")
print("       PLANT DISEASE DETECTION")
print("====================================")

print("Predicted Disease :", predicted_disease)
print("Confidence        :", round(confidence, 2), "%")

print("====================================")

# Display top 3 predictions
top_indices = np.argsort(predictions[0])[-3:][::-1]

print("\nTop 3 Predictions:")

for index in top_indices:
    print(
        class_names[int(index)],
        ":",
        round(float(predictions[0][index]) * 100, 2),
        "%"
    )

print("\nPrediction completed successfully!")
