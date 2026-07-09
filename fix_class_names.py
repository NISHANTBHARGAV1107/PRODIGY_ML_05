from tensorflow.keras.preprocessing.image import ImageDataGenerator
import numpy as np

DATASET_PATH = "dataset/food-101/food-101/images"

gen = ImageDataGenerator()

train = gen.flow_from_directory(
    DATASET_PATH,
    target_size=(224, 224),
    batch_size=32,
    class_mode="categorical",
    shuffle=False
)

class_names = list(train.class_indices.keys())

print("=" * 50)
print("Total Classes:", len(class_names))
print("=" * 50)

np.save("model/class_names.npy", class_names)

print("✅ class_names.npy saved successfully!")