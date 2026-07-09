import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image

# =====================================
# PATHS
# =====================================

MODEL_PATH = "model/food_model.keras"
CLASS_PATH = "model/class_names.npy"

# =====================================
# LOAD MODEL
# =====================================

print("=" * 50)
print("Loading Model...")
print("=" * 50)

model = tf.keras.models.load_model(MODEL_PATH)

print("Model Loaded Successfully!")

# =====================================
# LOAD CLASS NAMES
# =====================================

class_names = np.load(CLASS_PATH, allow_pickle=True)

print("\nTotal Classes :", len(class_names))

# =====================================
# IMAGE PATH
# =====================================

img_path = input("\nEnter Image Path : ").strip()

if not os.path.exists(img_path):
    print("\nImage not found!")
    exit()

# =====================================
# LOAD IMAGE
# =====================================

img = image.load_img(
    img_path,
    target_size=(160, 160)
)

img_array = image.img_to_array(img)

img_array = img_array / 255.0

img_array = np.expand_dims(img_array, axis=0)

# =====================================
# PREDICTION
# =====================================

prediction = model.predict(img_array, verbose=0)

predicted_index = np.argmax(prediction)

confidence = prediction[0][predicted_index]

food_name = class_names[predicted_index]

# =====================================
# TOP 5 PREDICTIONS
# =====================================

top5 = np.argsort(prediction[0])[-5:][::-1]

print("\n")
print("=" * 50)
print("TOP 5 PREDICTIONS")
print("=" * 50)

for i in top5:
    print(
        f"{class_names[i]:25s}"
        f"{prediction[0][i]*100:.2f}%"
    )

print("\n")
print("=" * 50)
print("FINAL RESULT")
print("=" * 50)

print("Food       :", food_name)
print("Confidence :", f"{confidence*100:.2f}%")