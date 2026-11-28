
import os
import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt

from sklearn.metrics import classification_report

# Load test dataset
test_ds = tf.keras.utils.image_dataset_from_directory(
    "dataset_split/test",
    image_size=(224, 224),
    batch_size=32,
    shuffle=False
)

class_names = test_ds.class_names

# Load trained model
model = tf.keras.models.load_model(
    "models/plant_disease_model_v2.keras"
)

# Actual labels
y_true = np.concatenate([
    labels.numpy() for images, labels in test_ds
])

# Predictions
predictions = model.predict(test_ds)
y_pred = np.argmax(predictions, axis=1)

# Calculate metrics
report = classification_report(
    y_true,
    y_pred,
    target_names=class_names,
    output_dict=True,
    zero_division=0
)

# Extract values
precision = [report[name]["precision"] for name in class_names]
recall = [report[name]["recall"] for name in class_names]
f1 = [report[name]["f1-score"] for name in class_names]

# Create graph
x = np.arange(len(class_names))
width = 0.25

plt.figure(figsize=(18, 8))

plt.bar(x - width, precision, width, label="Precision")
plt.bar(x, recall, width, label="Recall")
plt.bar(x + width, f1, width, label="F1-score")

plt.xlabel("Plant Diseases")
plt.ylabel("Score")
plt.title("Plant Disease Detection - Performance Metrics")

plt.xticks(x, class_names, rotation=75, ha="right")
plt.ylim(0, 1.1)

plt.legend()
plt.tight_layout()

plt.savefig("performance_metrics.png", dpi=300)
plt.show()

print("Performance graph saved successfully!")
