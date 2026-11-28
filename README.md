# 🌱 PlantCare AI – Plant Disease Detection System

PlantCare AI is an AI-powered web application that detects plant leaf diseases using image classification. Users can upload a leaf image and receive the predicted disease, confidence scores, top predictions, and recommended remedies.

The project uses a deep learning model built with MobileNetV2 and Transfer Learning, integrated into a Flask web application.

## 🌐 Live Demo

**Live Application:** https://plant-disease-detection-3g0w.onrender.com

Users can access the deployed application through the link above.

## ✨ Features

- Upload plant leaf images through a simple web interface.
- Detect diseases across Tomato, Potato, and Pepper plants.
- Classify images into 15 disease and healthy categories.
- Display the top 3 prediction results with confidence scores.
- Provide suggested remedies for detected diseases.
- Responsive and user-friendly interface.
- Flask-based backend integrated with a trained deep learning model.

## 🛠️ Technologies Used

**Programming Language**
- Python

**Machine Learning & Deep Learning**
- TensorFlow
- Keras
- MobileNetV2
- Transfer Learning
- NumPy
- Scikit-learn

**Web Development**
- Flask
- HTML
- CSS
- JavaScript

**Image Processing**
- Pillow (PIL)

**Deployment**
- Render
- Gunicorn
- GitHub

## 📂 Dataset Description
Dataset Source & Access

The project uses the publicly available PlantVillage dataset for model training and evaluation.

Dataset Source:
https://www.kaggle.com/datasets/emmarex/plantdisease

The dataset is not included in this GitHub repository because of its large size.

To reproduce the training process:

Download the PlantVillage dataset from the source link.

Extract the dataset files.

Configure the dataset directory using the PLANTVILLAGE_DIR environment variable or the default path specified in config.py.

Run the dataset preparation and training scripts.

Note: The trained model and class-name configuration are already included in this repository, so downloading the dataset is not required just to run the deployed web application.
The model was trained using the **PlantVillage dataset**.

- Total plant categories: 3
- Total classification classes: 15
- Supported plants: Tomato, Potato, and Pepper

The dataset contains healthy and diseased leaf images belonging to different plant categories.

The images were organized into training, validation, and testing datasets for model development and evaluation.

## 🧠 Model Architecture

The project uses **MobileNetV2**, a lightweight convolutional neural network, with Transfer Learning.

The model development process includes:

1. Loading the pre-trained MobileNetV2 architecture.
2. Applying image preprocessing and data augmentation.
3. Adding custom classification layers for 15 classes.
4. Training the classification layers.
5. Fine-tuning selected layers of the pre-trained model.
6. Evaluating the trained model using validation and test datasets.

**Input Image Size:** 224 × 224 pixels  
**Model:** MobileNetV2  
**Number of Classes:** 15

## 📊 Model Performance

The trained model was evaluated using a held-out test dataset from PlantVillage.

| Evaluation Metric | Result |
|---|---:|
| PlantVillage Test Accuracy | 93.16% |
| Test Loss | 0.2085 |

The evaluation also included a classification report and confusion matrix to examine class-wise performance.

### External Dataset Evaluation

The model was additionally evaluated using 86 images from the PlantDoc dataset.

**External Test Accuracy: 32.56%**

This evaluation highlights the difference between performance on controlled dataset images and real-world plant images.

## ⚠️ Model Limitations

The model was trained primarily on the PlantVillage dataset. Therefore, it performs best on images that are visually similar to the training dataset.

Although the model achieved **93.16% accuracy on the held-out PlantVillage test dataset**, its performance on external real-world images is limited.

External evaluation using 86 PlantDoc images resulted in approximately **32.56% accuracy**.

Prediction performance may be affected by:

- Different backgrounds and lighting conditions.
- Variations in leaf orientation and appearance.
- Image quality and resolution.
- Differences between controlled dataset images and real-world plant photographs.

**Important:** The 93.16% accuracy applies only to the PlantVillage test dataset. It should not be interpreted as real-world prediction accuracy. PlantCare AI is currently an academic prototype, and its predictions should be treated as preliminary guidance rather than a confirmed plant disease diagnosis.

## 📁 Project Structure

```text
Plant_Disease_Detection/
│
├── app.py
├── remedies.py
├── requirements.txt
├── config.py
│
├── models/
│   ├── plant_disease_model_v2.keras
│   └── class_names.json
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── evaluate_model.py
├── train_model.py
├── train_model_v2.py
├── predict.py
│
└── README.md
```

## ⚙️ Installation and Run Locally

Follow these steps to run PlantCare AI on your local system.

### 1. Clone the Repository

```bash
git clone https://github.com/sirieedrada1905/PLANT_DISEASE_DETECTION.git
```

### 2. Navigate to the Project Folder

```bash
cd PLANT_DISEASE_DETECTION
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Flask Application

```bash
flask --app app run
```

### 7. Open the Application

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

The application is now ready to use.

## 🚀 Deployment

The application is deployed on **Render** using Gunicorn as the production server.

**Build Command:**

```bash
pip install -r requirements.txt
```

**Start Command:**

```bash
gunicorn app:app
```

Live URL: https://plant-disease-detection-3g0w.onrender.com

## ⚠️ Disclaimer

PlantCare AI is developed for educational and academic demonstration purposes.

The predictions generated by the application are based on the patterns learned from the training dataset. Results may vary for real-world images. Users should not rely solely on the application for agricultural or plant-health decisions.

## 👩‍💻 Developer

Developed as a B.Tech academic project.

**Project Name:** PlantCare AI – Plant Disease Detection System

**GitHub Repository:** https://github.com/sirieedrada1905/PLANT_DISEASE_DETECTION
⭐ If you find this project useful, feel free to explore the repository!
