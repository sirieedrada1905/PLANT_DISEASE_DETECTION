
import os
import json
import numpy as np
import tensorflow as tf

from PIL import Image, ImageOps
from collections import Counter
from sklearn.metrics import classification_report, confusion_matrix

# -----------------------------------
# CONFIGURATION
# -----------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "plant_disease_model_v2.keras"
)

CLASS_PATH = os.path.join(
    BASE_DIR, "models", "class_names.json"
)

TEST_DIR = os.path.join(
    BASE_DIR, "external_test_verified"
)

IMG_SIZE = (224, 224)

# -----------------------------------
# LOAD MODEL AND CLASS NAMES
# -----------------------------------

print("Loading V2 model...")

model = tf.keras.models.load_model(MODEL_PATH)

with open(CLASS_PATH, "r") as f:
    class_names = json.load(f)

print("Model loaded!")
print("Classes:", len(class_names))

# -----------------------------------
# EXTERNAL TESTING
# -----------------------------------

y_true = []
y_pred = []

correct = 0
total = 0

class_results = {}
diagnostic_results = []

for folder_name in sorted(os.listdir(TEST_DIR)):

    folder_path = os.path.join(TEST_DIR, folder_name)

    if not os.path.isdir(folder_path):
        continue

    if folder_name not in class_names:
        print("Skipping unknown class:", folder_name)
        continue

    true_index = class_names.index(folder_name)

    class_correct = 0
    class_total = 0

    for filename in sorted(os.listdir(folder_path)):

        image_path = os.path.join(folder_path, filename)

        try:
            with Image.open(image_path) as img:

                img = ImageOps.exif_transpose(img)
                img = img.convert("RGB")
                img = img.resize(
                    IMG_SIZE,
                    Image.Resampling.BILINEAR
                )

                image_array = np.asarray(
                    img, dtype=np.float32
                )

            # Model already contains Rescaling layer.
            # Pass raw pixel values (0-255).
            image_array = np.expand_dims(
                image_array, axis=0
            )

            predictions = model.predict(
                image_array, verbose=0
            )[0]

            # TOP 3 PREDICTIONS
            top_3 = np.argsort(predictions)[-3:][::-1]

            # FINAL PREDICTION
            predicted_index = int(np.argmax(predictions))
            predicted_class = class_names[predicted_index]

            confidence = float(
                predictions[predicted_index]
            ) * 100

            is_correct = predicted_index == true_index

            total += 1
            class_total += 1

            if is_correct:
                correct += 1
                class_correct += 1

            y_true.append(true_index)
            y_pred.append(predicted_index)

            diagnostic_results.append({
                "filename": filename,
                "actual": folder_name,
                "predicted": predicted_class,
                "confidence": confidence
            })

            print(f"\nImage: {filename}")
            print(f"Actual: {folder_name}")
            print("Top 3 Predictions:")

            for i in top_3:
                print(
                    f"{class_names[i]} : "
                    f"{float(predictions[i]) * 100:.2f}%"
                )

            print(
                f"Final: {predicted_class} | "
                f"Confidence: {confidence:.2f}% | "
                f"{'CORRECT' if is_correct else 'INCORRECT'}"
            )

        except Exception as e:
            print("Could not process:", filename, "|", e)

    class_results[folder_name] = (
        class_correct, class_total
    )

# -----------------------------------
# PREDICTION DISTRIBUTION
# -----------------------------------

print("\n========== PREDICTION DISTRIBUTION ==========")

prediction_counts = Counter(y_pred)

for index, count in sorted(prediction_counts.items()):
    print(f"{class_names[index]}: {count}")

# -----------------------------------
# FINAL RESULTS
# -----------------------------------

print("\n========== EXTERNAL TEST RESULTS ==========")

if total == 0:

    print("No valid images found!")

else:

    accuracy = (correct / total) * 100

    print("Total images tested:", total)
    print("Correct predictions:", correct)
    print("Incorrect predictions:", total - correct)

    print(f"External Test Accuracy: {accuracy:.2f}%")

    # CLASS-WISE ACCURACY

    print("\n========== CLASS-WISE ACCURACY ==========")

    for name, (right, count) in class_results.items():

        if count:
            score = (right / count) * 100

            print(
                f"{name}: {right}/{count} ({score:.2f}%)"
            )

    # CLASSIFICATION REPORT

    print("\n========== CLASSIFICATION REPORT ==========")

    present_labels = sorted(set(y_true))

    print(classification_report(
        y_true,
        y_pred,
        labels=present_labels,
        target_names=[
            class_names[i] for i in present_labels
        ],
        zero_division=0
    ))

    # CONFUSION MATRIX

    print("\n========== CONFUSION MATRIX ==========")

    print(confusion_matrix(
        y_true,
        y_pred,
        labels=present_labels
    ))

# -----------------------------------
# EXTERNAL IMAGE DIAGNOSTIC REPORT
# -----------------------------------

print("\n========== EXTERNAL IMAGE DIAGNOSTIC REPORT ==========")

for item in diagnostic_results:
    print(
        f"Actual: {item['actual']} | "
        f"Predicted: {item['predicted']} | "
        f"Confidence: {item['confidence']:.2f}% | "
        f"Image: {item['filename']}"
    )

print("\nExternal testing completed!")
