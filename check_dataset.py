
import os

dataset_path = r"C:\Users\SIRI\Downloads\archive\PlantVillage\PlantVillage"

for folder in sorted(os.listdir(dataset_path)):
    path = os.path.join(dataset_path, folder)

    if os.path.isdir(path):
        print(folder, ":", len(os.listdir(path)))
