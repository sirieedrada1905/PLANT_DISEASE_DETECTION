
import os
import json
import tensorflow as tf

DATASET_PATH = "dataset_split/train"

# Load dataset folders
train_ds = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    image_size=(224, 224),
    batch_size=32,
    shuffle=False
)

# Get class names in correct alphabetical order
class_names = train_ds.class_names

# Create models folder if missing
os.makedirs("models", exist_ok=True)

# Save class names
with open("models/class_names.json", "w") as file:
    json.dump(class_names, file, indent=4)

print("\nClass names saved successfully!")
print("Total classes:", len(class_names))

for i, name in enumerate(class_names):
    print(i, ":", name)
