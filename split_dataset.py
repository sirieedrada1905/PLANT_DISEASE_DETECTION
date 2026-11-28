import os
import shutil
from sklearn.model_selection import train_test_split
from config import DATASET_PATH

OUTPUT_PATH = "dataset_split"

# Create train, validation and test folders
for folder in ["train", "validation", "test"]:
    os.makedirs(os.path.join(OUTPUT_PATH, folder), exist_ok=True)

total_train = 0
total_validation = 0
total_test = 0

for class_name in sorted(os.listdir(DATASET_PATH)):

    class_path = os.path.join(DATASET_PATH, class_name)

    if not os.path.isdir(class_path):
        continue

    images = [
        file for file in os.listdir(class_path)
        if file.lower().endswith((".jpg", ".jpeg", ".png"))
    ]

    # 70% training, 30% temporary
    train_images, temp_images = train_test_split(
        images,
        test_size=0.30,
        random_state=42
    )

    # Split remaining 30% into 15% validation and 15% testing
    validation_images, test_images = train_test_split(
        temp_images,
        test_size=0.50,
        random_state=42
    )

    for folder, image_list in [
        ("train", train_images),
        ("validation", validation_images),
        ("test", test_images)
    ]:

        destination = os.path.join(OUTPUT_PATH, folder, class_name)
        os.makedirs(destination, exist_ok=True)

        for image in image_list:
            shutil.copy2(
                os.path.join(class_path, image),
                os.path.join(destination, image)
            )

    total_train += len(train_images)
    total_validation += len(validation_images)
    total_test += len(test_images)

    print(f"{class_name}:")
    print(f"  Training: {len(train_images)}")
    print(f"  Validation: {len(validation_images)}")
    print(f"  Testing: {len(test_images)}")

print("\nDATASET SPLITTING COMPLETED!")
print("----------------------------")
print("Training images:", total_train)
print("Validation images:", total_validation)
print("Testing images:", total_test)
print("Total images:", total_train + total_validation + total_test)
