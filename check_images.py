
import os
from PIL import Image

dataset_path = r"C:\Users\SIRI\Downloads\archive\PlantVillage\PlantVillage"

valid_extensions = (".jpg", ".jpeg", ".png", ".bmp")

total_images = 0
corrupted_images = []

print("CHECKING DATASET IMAGE QUALITY")
print("-" * 40)

for folder in sorted(os.listdir(dataset_path)):

    folder_path = os.path.join(dataset_path, folder)

    if not os.path.isdir(folder_path):
        continue

    class_count = 0

    for filename in os.listdir(folder_path):

        if filename.lower().endswith(valid_extensions):

            image_path = os.path.join(folder_path, filename)

            try:
                with Image.open(image_path) as img:
                    img.verify()

                class_count += 1
                total_images += 1

            except Exception:
                corrupted_images.append(image_path)

    print(folder, ":", class_count, "valid images")

print("-" * 40)
print("Total valid images:", total_images)
print("Corrupted images:", len(corrupted_images))

if corrupted_images:
    print("\nCorrupted image files:")
    for path in corrupted_images:
        print(path)
else:
    print("\nAll images passed the integrity check!")
