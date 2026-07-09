import tensorflow as tf

model = tf.keras.models.load_model("model/food_model.keras")

print("Model Output Shape:", model.output_shape)