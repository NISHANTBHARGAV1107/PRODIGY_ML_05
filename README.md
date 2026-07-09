# 🍔 Food Recognition and Calorie Estimation System

## 📌 Overview

This project was developed as part of the **Prodigy InfoTech Machine Learning Internship (Task-05)**.

The application uses a Deep Learning model based on **MobileNetV2** to recognize food items from images and estimate their calorie values. A user-friendly **Streamlit** interface allows users to upload food images and instantly receive predictions.

---

## 🚀 Features

* 🍕 Food Image Recognition
* 🔥 Estimated Calorie Information
* 📊 Prediction Confidence Score
* 📈 Top-5 Predictions
* 🖼️ Image Upload using Streamlit
* 🤖 MobileNetV2 Transfer Learning
* 📱 Interactive Web Interface

---

## 🛠️ Technologies Used

* Python
* TensorFlow / Keras
* MobileNetV2
* Streamlit
* NumPy
* Pillow
* Matplotlib

---

## 📂 Dataset

**Food-101 Dataset**

The model was trained using a subset of the Food-101 dataset for faster training and demonstration purposes.

---

## 📁 Project Structure

```
PRODIGY_ML_05
│
├── app.py
├── train.py
├── predict.py
├── calorie.py
├── requirements.txt
├── README.md
│
├── model
│   ├── food_model.keras
│   ├── class_names.npy
│   └── training_graph.png
│
└── images
```

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/PRODIGY_ML_05.git
```

Move into the project directory:

```bash
cd PRODIGY_ML_05
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

---

## 📸 Application Features

* Upload a food image
* Predict the food category
* Display confidence score
* Show Top-5 predictions
* Estimate calories

---

## 📈 Model

* Model: MobileNetV2
* Image Size: 160 × 160
* Framework: TensorFlow
* Interface: Streamlit

---

## 📷 Screenshots

Add screenshots of the application in the **images** folder and display them here.

---

## 👨‍💻 Author

**Nishant Bhargav**

Machine Learning Intern at Prodigy InfoTech


