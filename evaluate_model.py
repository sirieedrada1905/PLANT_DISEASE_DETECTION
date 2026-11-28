
import os
import tensorflow as tf
import numpy as np

from sklearn.metrics import classification_report, confusion_matrix

# Load test dataset
test_ds = tf.keras.utils.image_dataset_from_directory(
    "dataset_split/test",
    image_size=(224, 224),
    batch_size=32,
    shuffle=False
)

class_names = test_ds.class_names

# Load saved best model
model = tf.keras.models.load_model("models/plant_disease_model_v2.keras")

# Evaluate model
test_loss, test_accuracy = model.evaluate(test_ds)

print("\nTEST RESULTS")
print("----------------------")
print("Test Loss:", test_loss)
print("Test Accuracy:", round(test_accuracy * 100, 2), "%")

# Actual labels
y_true = np.concatenate([
    labels.numpy() for images, labels in test_ds
])

# Predicted labels
predictions = model.predict(test_ds)
y_pred = np.argmax(predictions, axis=1)

# Classification report
print("\nCLASSIFICATION REPORT")
print("----------------------")

print(classification_report(
    y_true,
    y_pred,
    target_names=class_names,
    zero_division=0
))

# Confusion matrix
print("\nCONFUSION MATRIX")
print("----------------------")
print(confusion_matrix(y_true, y_pred))
