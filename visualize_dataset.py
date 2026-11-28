import os
import matplotlib.pyplot as plt
from config import DATASET_PATH

classes = []
counts = []

for class_name in sorted(os.listdir(DATASET_PATH)):
    class_path = os.path.join(DATASET_PATH, class_name)

    if os.path.isdir(class_path):
        count = len([
            f for f in os.listdir(class_path)
            if f.lower().endswith((".jpg", ".jpeg", ".png"))
        ])

        classes.append(class_name)
        counts.append(count)

plt.figure(figsize=(14, 7))
plt.bar(classes, counts)

plt.xlabel("Plant Disease Classes")
plt.ylabel("Number of Images")
plt.title("PlantVillage Dataset Distribution")

plt.xticks(rotation=90)
plt.tight_layout()

plt.savefig("dataset_distribution.png")
plt.show()