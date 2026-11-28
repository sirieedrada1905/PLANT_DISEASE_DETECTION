import os

DATASET_PATH = os.environ.get(
    "PLANTVILLAGE_DIR",
    r"C:\Users\SIRI\Downloads\archive\PlantVillage\PlantVillage"
)

if not os.path.exists(DATASET_PATH):
    raise FileNotFoundError(
        f"Dataset folder not found: {DATASET_PATH}"
    )

print("Dataset path configured successfully!")