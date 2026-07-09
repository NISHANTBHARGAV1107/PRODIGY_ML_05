import os
import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt

from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import (
    Dense,
    Dropout,
    GlobalAveragePooling2D
)
from tensorflow.keras.models import Model
from tensorflow.keras.callbacks import (
    EarlyStopping,
    ModelCheckpoint,
    ReduceLROnPlateau
)

# =====================================================
# CONFIGURATION
# =====================================================

DATASET_PATH = "dataset/food-101/food-101/images"

MODEL_DIR = "model"

MODEL_PATH = os.path.join(
    MODEL_DIR,
    "food_model.keras"
)

IMAGE_SIZE = (224,224)

BATCH_SIZE = 32

EPOCHS = 15

LEARNING_RATE = 1e-5

os.makedirs(MODEL_DIR, exist_ok=True)

print("="*60)
print("FOOD RECOGNITION TRAINING")
print("="*60)

print("TensorFlow :", tf.__version__)
print("Dataset :", DATASET_PATH)

# =====================================================
# DATA GENERATOR
# =====================================================

train_datagen = ImageDataGenerator(

    rescale=1./255,

    validation_split=0.20,

    rotation_range=20,

    zoom_range=0.20,

    shear_range=0.15,

    horizontal_flip=True,

    brightness_range=[0.8,1.2],

    fill_mode="nearest"

)

train_generator = train_datagen.flow_from_directory(

    DATASET_PATH,

    target_size=IMAGE_SIZE,

    batch_size=BATCH_SIZE,

    class_mode="categorical",

    subset="training",

    shuffle=True

)

validation_generator = train_datagen.flow_from_directory(

    DATASET_PATH,

    target_size=IMAGE_SIZE,

    batch_size=BATCH_SIZE,

    class_mode="categorical",

    subset="validation",

    shuffle=False

)

NUM_CLASSES = train_generator.num_classes

print("\nTotal Classes :", NUM_CLASSES)

print("\nFirst 15 Classes\n")

for name, idx in list(train_generator.class_indices.items())[:15]:

    print(idx, "->", name)

# =====================================================
# MODEL
# =====================================================

base_model = MobileNetV2(

    weights="imagenet",

    include_top=False,

    input_shape=(224,224,3)

)

# =====================================================
# FINE TUNING
# =====================================================

base_model.trainable = True

for layer in base_model.layers[:-20]:

    layer.trainable = False

x = base_model.output

x = GlobalAveragePooling2D()(x)

x = Dropout(0.4)(x)

x = Dense(

    512,

    activation="relu"

)(x)

x = Dropout(0.3)(x)

output = Dense(

    NUM_CLASSES,

    activation="softmax"

)(x)

model = Model(

    inputs=base_model.input,

    outputs=output

)

model.compile(

    optimizer=tf.keras.optimizers.Adam(

        learning_rate=LEARNING_RATE

    ),

    loss="categorical_crossentropy",

    metrics=[

        "accuracy",

        tf.keras.metrics.TopKCategoricalAccuracy(

            k=5,

            name="top5_accuracy"

        )

    ]

)

model.summary()
# =====================================================
# CALLBACKS
# =====================================================

early_stop = EarlyStopping(
    monitor="val_accuracy",
    patience=5,
    restore_best_weights=True,
    verbose=1
)

checkpoint = ModelCheckpoint(
    MODEL_PATH,
    monitor="val_accuracy",
    save_best_only=True,
    verbose=1
)

reduce_lr = ReduceLROnPlateau(
    monitor="val_loss",
    factor=0.3,
    patience=2,
    verbose=1,
    min_lr=1e-7
)

callbacks = [
    early_stop,
    checkpoint,
    reduce_lr
]

# =====================================================
# TRAIN MODEL
# =====================================================

print("\n" + "=" * 60)
print("TRAINING STARTED...")
print("=" * 60)

history = model.fit(
    train_generator,
    validation_data=validation_generator,
    epochs=EPOCHS,
    callbacks=callbacks,
    verbose=1
)

# =====================================================
# SAVE CLASS NAMES
# =====================================================

class_names = list(train_generator.class_indices.keys())

np.save(
    os.path.join(MODEL_DIR, "class_names.npy"),
    class_names
)

print("\n✅ class_names.npy saved successfully.")

# =====================================================
# SAVE MODEL
# =====================================================

model.save(MODEL_PATH)

print("\n✅ Model saved successfully.")
print("Model Path :", MODEL_PATH)
# =====================================================
# TRAINING GRAPH
# =====================================================

plt.figure(figsize=(12,5))

# Accuracy
plt.subplot(1,2,1)
plt.plot(history.history["accuracy"], label="Train Accuracy")
plt.plot(history.history["val_accuracy"], label="Validation Accuracy")
plt.title("Training Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.legend()

# Loss
plt.subplot(1,2,2)
plt.plot(history.history["loss"], label="Train Loss")
plt.plot(history.history["val_loss"], label="Validation Loss")
plt.title("Training Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.legend()

plt.tight_layout()

graph_path = os.path.join(
    MODEL_DIR,
    "training_graph.png"
)

plt.savefig(graph_path)

plt.show()

print("\n✅ Training graph saved successfully.")
print(graph_path)

# =====================================================
# FINAL RESULTS
# =====================================================

print("\n" + "=" * 60)
print("TRAINING COMPLETED SUCCESSFULLY")
print("=" * 60)

print(f"Total Classes      : {NUM_CLASSES}")
print(f"Epochs             : {EPOCHS}")
print(f"Image Size         : {IMAGE_SIZE}")
print(f"Batch Size         : {BATCH_SIZE}")
print(f"Learning Rate      : {LEARNING_RATE}")

print("\nFiles Generated")

print("✔ model/food_model.keras")
print("✔ model/class_names.npy")
print("✔ model/training_graph.png")

# =====================================================
# FINAL EVALUATION
# =====================================================

loss, accuracy, top5 = model.evaluate(
    validation_generator,
    verbose=1
)

print("\n" + "=" * 60)
print("FINAL MODEL PERFORMANCE")
print("=" * 60)

print(f"Validation Loss       : {loss:.4f}")
print(f"Validation Accuracy   : {accuracy*100:.2f}%")
print(f"Top-5 Accuracy        : {top5*100:.2f}%")

print("\n🎉 Food Recognition Model Ready!")

print("Now run:")
print("streamlit run app.py")