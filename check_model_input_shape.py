import tensorflow as tf
model = tf.keras.models.load_model("pneumonia_model.h5")
print(model.input_shape)
