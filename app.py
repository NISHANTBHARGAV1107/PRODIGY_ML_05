import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
import os

from calorie import get_calories

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Food Recognition & Calorie Estimation",
    page_icon="🍔",
    layout="wide"
)

# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

.main{
    background:#f7f7f7;
}

h1{
    color:#ff4b4b;
    text-align:center;
}

.stButton>button{
    background:#ff4b4b;
    color:white;
    border-radius:10px;
    height:50px;
    width:220px;
    font-size:18px;
}

.stButton>button:hover{
    background:#ff2222;
    color:white;
}

.result-box{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 0px 10px rgba(0,0,0,.2);
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# LOAD MODEL
# ==========================================================

@st.cache_resource
def load_model():

    model = tf.keras.models.load_model(
        "model/food_model.keras"
    )

    return model


model = load_model()

# ==========================================================
# LOAD CLASS NAMES
# ==========================================================

class_names = np.load(
    "model/class_names.npy",
    allow_pickle=True
)

# ==========================================================
# SAFETY CHECK
# ==========================================================

model_classes = model.output_shape[-1]

if len(class_names) != model_classes:

    st.error("❌ Model aur class_names.npy match nahi kar rahe.")

    st.write("Model Classes :", model_classes)

    st.write("class_names.npy :", len(class_names))

    st.stop()

# ==========================================================
# TITLE
# ==========================================================

st.title("🍔 Food Recognition & Calorie Estimation")

st.write("""
Upload a food image and the model will identify the food item
along with an estimated calorie value.
""")

st.markdown("---")

# ==========================================================
# SIDEBAR
# ==========================================================

st.sidebar.title("Project Information")

st.sidebar.success("Machine Learning Internship")

st.sidebar.write("Framework : TensorFlow")

st.sidebar.write("Model : MobileNetV2")

st.sidebar.write(f"Loaded Classes : {len(class_names)}")

st.sidebar.write("Image Size : 160 x 160")

st.sidebar.markdown("---")

st.sidebar.info("""
✔ Food Recognition

✔ Calorie Estimation

✔ Top-5 Predictions

✔ Streamlit UI
""")

# ==========================================================
# IMAGE UPLOADER
# ==========================================================

uploaded_file = st.file_uploader(
    "Upload Food Image",
    type=["jpg", "jpeg", "png"]
)
# ==========================================================
# IMAGE PREVIEW & PREDICTION
# ==========================================================

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(
        image,
        caption="Uploaded Image",
        use_container_width=True
    )

    st.markdown("---")

    if st.button("🍔 Predict Food"):

        with st.spinner("Analyzing Image..."):

            # ----------------------------------------
            # PREPROCESS IMAGE
            # ----------------------------------------

            img = image.resize((160, 160))

            img = np.array(img, dtype=np.float32)

            img = img / 255.0

            img = np.expand_dims(img, axis=0)

            # ----------------------------------------
            # MODEL PREDICTION
            # ----------------------------------------

            prediction = model.predict(img, verbose=0)[0]

            predicted_index = int(np.argmax(prediction))

            confidence = float(prediction[predicted_index])

            # Safety check
            if predicted_index >= len(class_names):

                st.error("Prediction index class_names se match nahi kar raha.")

                st.write("Prediction Index :", predicted_index)
                st.write("Total Classes :", len(class_names))

                st.stop()

            food_name = str(class_names[predicted_index])

            calories = get_calories(food_name)

            # ----------------------------------------
            # RESULT
            # ----------------------------------------

            st.markdown("## 🍽 Prediction Result")

            col1, col2 = st.columns(2)

            with col1:

                st.success(
                    f"Food : {food_name.replace('_',' ').title()}"
                )

                st.info(
                    f"Calories : {calories} kcal"
                )

            with col2:

                st.metric(
                    "Confidence",
                    f"{confidence*100:.2f}%"
                )

            st.markdown("---")

            # ----------------------------------------
            # TOP 5 PREDICTIONS
            # ----------------------------------------

            st.subheader("Top 5 Predictions")

            top5 = np.argsort(prediction)[-5:][::-1]

            for idx in top5:

                if idx < len(class_names):

                    st.write(
                        f"**{class_names[idx].replace('_',' ').title()}**"
                    )

                    st.progress(float(prediction[idx]))

                    st.write(
                        f"{prediction[idx]*100:.2f}%"
                    )

            st.markdown("---")

            # ----------------------------------------
            # HEALTH MESSAGE
            # ----------------------------------------

            if calories != "Unknown":

                if calories < 250:

                    st.success("✅ Low Calorie Food")

                elif calories < 450:

                    st.warning("⚠ Moderate Calorie Food")

                else:

                    st.error("❌ High Calorie Food")

else:

    st.info("👆 Please upload a food image.")
    # ==========================================================
# ABOUT PROJECT
# ==========================================================

st.markdown("---")

with st.expander("ℹ️ About This Project"):

    st.markdown("""
## 🍔 Food Recognition & Calorie Estimation

This project was developed as part of the **Prodigy InfoTech Machine Learning Internship (Task-05).**

### Features

- 🍕 Food Recognition using Deep Learning
- 🤖 MobileNetV2 Transfer Learning
- 📷 Upload Food Image
- 🔥 Calorie Estimation
- 📊 Confidence Score
- 📈 Top 5 Predictions
- 🎨 Interactive Streamlit UI

### Technologies Used

- Python
- TensorFlow
- Keras
- MobileNetV2
- Streamlit
- NumPy
- Pillow

### Dataset

Food-101 Dataset (101 Food Classes)
""")

# ==========================================================
# MODEL INFORMATION
# ==========================================================

st.markdown("---")

st.subheader("📊 Model Information")

col1, col2 = st.columns(2)

with col1:

    st.write("**Model** : MobileNetV2")

    st.write(f"**Classes Loaded** : {len(class_names)}")

with col2:

    st.write("**Image Size** : 160 × 160")

    st.write("**Framework** : TensorFlow")

# ==========================================================
# FOOTER
# ==========================================================

st.markdown("---")

st.markdown(
"""
<center>

<h3>🍔 Food Recognition & Calorie Estimation</h3>

<p>Developed using TensorFlow + MobileNetV2 + Streamlit</p>

<p>Prodigy InfoTech Machine Learning Internship - Task 05</p>

</center>
""",
unsafe_allow_html=True
)