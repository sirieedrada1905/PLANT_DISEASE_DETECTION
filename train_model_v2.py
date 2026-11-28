
import os
import numpy as np
import tensorflow as tf

from sklearn.utils.class_weight import compute_class_weight

# Configuration
DATASET_PATH = "dataset_split"
IMG_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS_PHASE1 = 8
EPOCHS_PHASE2 = 8

# Load datasets
train_ds = tf.keras.utils.image_dataset_from_directory(
    os.path.join(DATASET_PATH, "train"),
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=True,
    seed=42
)

validation_ds = tf.keras.utils.image_dataset_from_directory(
    os.path.join(DATASET_PATH, "validation"),
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False
)

class_names = train_ds.class_names
num_classes = len(class_names)

print("Disease Classes:", class_names)
print("Total Classes:", num_classes)

print("Number of classes:", num_classes)

# Calculate class weights using actual dataset labels
all_labels = np.concatenate([
    labels.numpy() for images, labels in train_ds
])

class_weights_array = compute_class_weight(
    class_weight="balanced",
    classes=np.arange(num_classes),
    y=all_labels
)

class_weights = dict(enumerate(class_weights_array))

print("Class weights calculated.")

# Optimize dataset loading
AUTOTUNE = tf.data.AUTOTUNE

train_ds = train_ds.prefetch(AUTOTUNE)
validation_ds = validation_ds.prefetch(AUTOTUNE)

# Data augmentation
data_augmentation = tf.keras.Sequential([
    tf.keras.layers.RandomFlip("horizontal"),
    tf.keras.layers.RandomRotation(0.1),
    tf.keras.layers.RandomZoom(0.1)
])

# Load MobileNetV2
base_model = tf.keras.applications.MobileNetV2(
    input_shape=(224, 224, 3),
    include_top=False,
    weights="imagenet"
)

base_model.trainable = False

# Build model
inputs = tf.keras.Input(shape=(224, 224, 3))

x = data_augmentation(inputs)
x = tf.keras.layers.Rescaling(1./127.5, offset=-1)(x)

base_model._name = "mobilenetv2_base"
x = base_model(x, training=False)

x = tf.keras.layers.GlobalAveragePooling2D()(x)
x = tf.keras.layers.Dropout(0.3)(x)

outputs = tf.keras.layers.Dense(
    num_classes,
    activation="softmax"
)(x)

model = tf.keras.Model(inputs, outputs)

os.makedirs("models", exist_ok=True)

# Temporary Phase 1 checkpoint
phase1_path = "models/plant_disease_v2_phase1.keras"
final_path = "models/plant_disease_model_v2.keras"

# PHASE 1: Feature extraction
print("\n========== PHASE 1 ==========")

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

callbacks = [
    tf.keras.callbacks.ModelCheckpoint(
        phase1_path,
        monitor="val_accuracy",
        save_best_only=True,
        mode="max"
    ),
    tf.keras.callbacks.EarlyStopping(
        monitor="val_loss",
        patience=3,
        restore_best_weights=True
    )
]

model.fit(
    train_ds,
    validation_data=validation_ds,
    epochs=EPOCHS_PHASE1,
    class_weight=class_weights,
    callbacks=callbacks
)

# Load best Phase 1 model
model = tf.keras.models.load_model(phase1_path)

baseline_loss, baseline_accuracy = model.evaluate(
    validation_ds, verbose=0
)

print("Phase 1 validation accuracy:", baseline_accuracy * 100)

# PHASE 2: Fine-tuning
print("\n========== PHASE 2 ==========")

base_model = model.get_layer("mobilenetv2_1.00_224")

base_model.trainable = True

# Freeze all layers first
for layer in base_model.layers:
    layer.trainable = False

# Unfreeze selected top layers, except BatchNormalization
for layer in base_model.layers[-30:]:
    if not isinstance(layer, tf.keras.layers.BatchNormalization):
        layer.trainable = True

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.00001),
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

fine_tune_callbacks = [
    tf.keras.callbacks.EarlyStopping(
        monitor="val_loss",
        patience=3,
        restore_best_weights=True
    )
]

model.fit(
    train_ds,
    validation_data=validation_ds,
    epochs=EPOCHS_PHASE2,
    class_weight=class_weights,
    callbacks=fine_tune_callbacks
)

# Compare both phases
fine_loss, fine_accuracy = model.evaluate(
    validation_ds, verbose=0
)

print("\n========== MODEL COMPARISON ==========")
print("Phase 1 accuracy:", round(baseline_accuracy * 100, 2), "%")
print("Phase 2 accuracy:", round(fine_accuracy * 100, 2), "%")

if fine_accuracy >= baseline_accuracy:
    print("Fine-tuned model selected.")
else:
    print("Phase 1 model selected.")
    model = tf.keras.models.load_model(phase1_path)

# Save final V2 model
model.save(final_path)

# Remove temporary checkpoint
if os.path.exists(phase1_path):
    os.remove(phase1_path)

print("\nTraining completed!")
print("Final model saved:", final_path)
