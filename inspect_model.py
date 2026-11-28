import tensorflow as tf

model = tf.keras.models.load_model(
    "models/plant_disease_model.keras"
)

print("\nMODEL LAYERS")
print("------------------")

for layer in model.layers:
    print(layer.name, type(layer).__name__)

    if isinstance(layer, tf.keras.Model):
        print("\nBASE MODEL LAYERS:")
        print("Total layers:", len(layer.layers))
        print("Last 10 layers:")

        for sub_layer in layer.layers[-10:]:
            print(sub_layer.name, sub_layer.trainable)