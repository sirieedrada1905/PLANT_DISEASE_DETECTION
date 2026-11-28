import os
from config import DATASET_PATH

dataset_path = r"C:\Users\SIRI\Downloads\archive\PlantVillage\PlantVillage"

image_extensions = (".jpg", ".jpeg", ".png", ".bmp")

total_images = 0
class_counts = {}

print("\nPLANTVILLAGE DATASET ANALYSIS")
print("-" * 45)

for folder in sorted(os.listdir(dataset_path)):
    folder_path = os.path.join(dataset_path, folder)

    if os.path.isdir(folder_path):
        count = 0

        for file in os.listdir(folder_path):
            if file.lower().endswith(image_extensions):
                count += 1

        class_counts[folder] = count
        total_images += count

        print(f"{folder}: {count} images")

print("-" * 45)
print("Total classes:", len(class_counts))
print("Total images:", total_images)
print("-" * 45)
