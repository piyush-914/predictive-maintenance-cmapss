import os
import pickle
import numpy as np
import pandas as pd
import tensorflow as tf
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error

# ============================================================================
# Configuration
# ============================================================================
WINDOW_SIZE = 30
BATCH_SIZE = 64
EPOCHS = 50
LR = 1e-3
SEED = 42

TRAIN_FILE = 'train_FD001.txt'
TEST_FILE = 'test_FD001.txt'
RUL_FILE = 'RUL_FD001.txt'

# Set seeds for reproducibility
np.random.seed(SEED)
tf.random.set_seed(SEED)


# ============================================================================
# Data Loading and Preprocessing
# ============================================================================
def load_data(path):
    """Load data from file"""
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    df = pd.read_csv(path, sep="\s+", header=None)
    return df


def remove_constant_columns(df):
    """Remove columns with only one unique value"""
    constant_cols = [col for col in df.columns if df[col].nunique() == 1]
    df = df.drop(columns=constant_cols)
    return df, constant_cols


def add_rul_labels(df):
    """Add RUL (Remaining Useful Life) labels"""
    df['RUL'] = df.groupby(0)[1].transform(max) - df[1]
    return df


# ============================================================================
# Feature Scaling
# ============================================================================
def fit_scaler(df):
    """Fit StandardScaler on features"""
    feature_cols = [col for col in df.columns if col not in [0, 1, 'RUL']]
    scaler = StandardScaler()
    scaler.fit(df[feature_cols])
    return scaler, feature_cols


# ============================================================================
# Sliding Windows
# ============================================================================
def build_sliding_windows(df, feature_cols, scaler, window_size):
    """Create sliding windows from time series data"""
    sequences = []
    targets = []

    for unit_id in df[0].unique():
        unit_data = df[df[0] == unit_id].sort_values(by=1)
        features = scaler.transform(unit_data[feature_cols])
        rul_values = unit_data['RUL'].values

        for i in range(len(unit_data) - window_size + 1):
            window = features[i:i + window_size]
            target = rul_values[i + window_size - 1]
            sequences.append(window)
            targets.append(target)

    X = np.array(sequences, dtype=np.float32)
    y = np.array(targets, dtype=np.float32)

    return X, y


# ============================================================================
# TensorFlow Data Pipeline
# ============================================================================
def create_tf_dataset(X, y, batch_size, shuffle=True):
    """Create TensorFlow dataset pipeline"""
    dataset = tf.data.Dataset.from_tensor_slices((X, y))

    if shuffle:
        dataset = dataset.shuffle(buffer_size=len(X), seed=SEED)

    dataset = dataset.batch(batch_size)
    dataset = dataset.prefetch(tf.data.AUTOTUNE)

    return dataset


# ============================================================================
# Model Architecture
# ============================================================================
def build_lstm_model(input_shape):
    """Build stacked LSTM model"""
    model = tf.keras.Sequential([
        # First LSTM layer
        tf.keras.layers.LSTM(64, return_sequences=True, input_shape=input_shape),
        tf.keras.layers.Dropout(0.2),

        # Second LSTM layer
        tf.keras.layers.LSTM(32, return_sequences=False),
        tf.keras.layers.Dropout(0.2),

        # Dense layers
        tf.keras.layers.Dense(16, activation='relu'),
        tf.keras.layers.Dense(1)  # Output: scalar RUL prediction
    ])

    return model


# ============================================================================
# Metrics
# ============================================================================
def calculate_rmse(y_true, y_pred):
    """Calculate Root Mean Squared Error"""
    return np.sqrt(mean_squared_error(y_true, y_pred))


def calculate_mae(y_true, y_pred):
    """Calculate Mean Absolute Error"""
    return mean_absolute_error(y_true, y_pred)


# ============================================================================
# Main Training Pipeline
# ============================================================================
def main():
    print("=" * 80)
    print("RUL PREDICTION: Complete TensorFlow LSTM Pipeline")
    print("=" * 80)

    # Step 1: Load training data
    print("\n[Step 1/10] Loading training data...")
    train_df = load_data(TRAIN_FILE)
    print(f"  ✓ Loaded {train_df.shape[0]} rows × {train_df.shape[1]} columns")

    # Step 2: Remove constant columns
    print("\n[Step 2/10] Removing constant columns...")
    train_df, const_cols = remove_constant_columns(train_df)
    print(f"  ✓ Removed {len(const_cols)} constant columns")
    print(f"  ✓ Remaining features: {train_df.shape[1]} columns")

    # Step 3: Add RUL labels
    print("\n[Step 3/10] Adding RUL labels...")
    train_df = add_rul_labels(train_df)
    print(f"  ✓ RUL range: {train_df['RUL'].min():.1f} to {train_df['RUL'].max():.1f} cycles")

    # Step 4: Fit StandardScaler
    print("\n[Step 4/10] Fitting StandardScaler on features...")
    scaler, feature_cols = fit_scaler(train_df)
    print(f"  ✓ Fitted on {len(feature_cols)} features")

    # Step 5: Build sliding windows
    print(f"\n[Step 5/10] Building sliding windows (window_size={WINDOW_SIZE})...")
    X_train, y_train = build_sliding_windows(train_df, feature_cols, scaler, WINDOW_SIZE)
    print(f"  ✓ Created {len(X_train)} windows")
    print(f"  ✓ Input shape: {X_train.shape} | Target shape: {y_train.shape}")

    # Step 6: Create TensorFlow data pipeline
    print(f"\n[Step 6/10] Creating TensorFlow data pipeline (batch_size={BATCH_SIZE})...")
    train_dataset = create_tf_dataset(X_train, y_train, BATCH_SIZE, shuffle=True)
    print(f"  ✓ Total batches: {len(train_dataset)}")

    # Step 7: Build LSTM model
    print("\n[Step 7/10] Building stacked LSTM model...")
    input_shape = (WINDOW_SIZE, len(feature_cols))
    model = build_lstm_model(input_shape)
    print("  ✓ Model architecture:")
    model.summary()

    # Step 8: Compile and configure training
    print("\n[Step 8/10] Compiling model with Adam optimizer...")
    optimizer = tf.keras.optimizers.Adam(learning_rate=LR)
    model.compile(optimizer=optimizer, loss='mse', metrics=['mae'])
    print(f"  ✓ Learning rate: {LR}")

    # Callbacks: EarlyStopping and ReduceLROnPlateau
    callbacks = [
        tf.keras.callbacks.EarlyStopping(
            monitor='loss', patience=5, restore_best_weights=True, verbose=1
        ),
        tf.keras.callbacks.ReduceLROnPlateau(
            monitor='loss', factor=0.5, patience=3, min_lr=1e-6, verbose=1
        )
    ]
    print("  ✓ Configured EarlyStopping (patience=5) and ReduceLROnPlateau (patience=3)")

    # Step 9: Train model
    print("\n[Step 9/10] Training model...")
    print("=" * 80)
    history = model.fit(
        train_dataset,
        epochs=EPOCHS,
        callbacks=callbacks,
        verbose=1
    )
    print("=" * 80)

    # Evaluate on training data
    print("\n[Step 10/10] Evaluation and Artifact Saving")
    print("-" * 80)
    y_pred_train = model.predict(X_train, verbose=0)
    train_rmse = calculate_rmse(y_train, y_pred_train)
    train_mae = calculate_mae(y_train, y_pred_train)

    print("Training Data Metrics:")
    print(f"  • RMSE: {train_rmse:.4f} cycles")
    print(f"  • MAE:  {train_mae:.4f} cycles")

    # Evaluate on test data (if available)
    try:
        print("\nTest Data Evaluation:")
        test_df = load_data(TEST_FILE)
        print(f"  ✓ Loaded {test_df.shape[0]} rows × {test_df.shape[1]} columns")

        # Remove same constant columns
        test_df = test_df.drop(columns=[col for col in const_cols if col in test_df.columns])

        # Add RUL labels
        test_df = add_rul_labels(test_df)

        # Build windows
        X_test, y_test = build_sliding_windows(test_df, feature_cols, scaler, WINDOW_SIZE)
        print(f"  ✓ Created {len(X_test)} test windows")

        # Predict
        y_pred_test = model.predict(X_test, verbose=0)
        test_rmse = calculate_rmse(y_test, y_pred_test)
        test_mae = calculate_mae(y_test, y_pred_test)

        print(f"  • RMSE: {test_rmse:.4f} cycles")
        print(f"  • MAE:  {test_mae:.4f} cycles")

        # Load ground truth RUL if available
        if os.path.exists(RUL_FILE):
            rul_true = np.loadtxt(RUL_FILE)
            print(f"\n  Ground Truth RUL (first 5 engines): {rul_true[:5]}")

    except FileNotFoundError as e:
        print(f"  ⚠ Test data not available: {e}")

    # Save artifacts
    print("\nSaving artifacts...")
    model.save('lstm_rul_model.h5')
    print("  ✓ Model saved to: lstm_rul_model.h5")

    with open('scaler.pkl', 'wb') as f:
        pickle.dump(scaler, f)
    print("  ✓ Scaler saved to: scaler.pkl")

    with open('feature_cols.pkl', 'wb') as f:
        pickle.dump(feature_cols, f)
    print("  ✓ Feature columns saved to: feature_cols.pkl")

    print("\n" + "=" * 80)
    print("✅ Training Pipeline Complete!")
    print("=" * 80)
    print("\nArtifacts created:")
    print("  • lstm_rul_model.h5       : Trained model for inference")
    print("  • scaler.pkl              : StandardScaler for feature scaling")
    print("  • feature_cols.pkl        : Feature column indices")
    print("\nTo use for inference, load these artifacts and apply the same preprocessing.")
    print("=" * 80)


if __name__ == "__main__":
    main()
