import os
import pickle
import numpy as np
import pandas as pd
import tensorflow as tf
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error
import matplotlib.pyplot as plt

# Configuration
WINDOW_SIZE = 30
BATCH_SIZE = 64
EPOCHS = 50
LR = 1e-3
SEED = 42

TRAIN_FILE = 'train_FD001.txt'
TEST_FILE = 'test_FD001.txt'
RUL_FILE = os.path.join('CMaps', 'RUL_FD001.txt')

# Set seeds
np.random.seed(SEED)
tf.random.set_seed(SEED)


def load_data(path):
    """Load and preprocess data"""
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    df = pd.read_csv(path, sep="\s+", header=None)
    return df


def remove_constant_cols(df):
    """Remove columns with only one unique value"""
    constant_cols = [col for col in df.columns if df[col].nunique() == 1]
    df = df.drop(columns=constant_cols)
    return df, constant_cols


def add_rul(df):
    """Add RUL column"""
    df['RUL'] = df.groupby(0)[1].transform(max) - df[1]
    return df


def fit_scaler(df):
    """Fit StandardScaler on all features"""
    feature_cols = [col for col in df.columns if col not in [0, 1, 'RUL']]
    scaler = StandardScaler()
    scaler.fit(df[feature_cols])
    return scaler, feature_cols


def build_sliding_windows(df, feature_cols, scaler, window_size):
    """Create sliding windows"""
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


def create_tf_dataset(X, y, batch_size, shuffle=True):
    """Create TensorFlow dataset"""
    dataset = tf.data.Dataset.from_tensor_slices((X, y))
    if shuffle:
        dataset = dataset.shuffle(buffer_size=len(X), seed=SEED)
    dataset = dataset.batch(batch_size)
    dataset = dataset.prefetch(tf.data.AUTOTUNE)
    return dataset


def build_model(input_shape):
    """Build LSTM model"""
    model = tf.keras.Sequential([
        tf.keras.layers.LSTM(64, return_sequences=True, input_shape=input_shape),
        tf.keras.layers.Dropout(0.2),
        tf.keras.layers.LSTM(32, return_sequences=False),
        tf.keras.layers.Dropout(0.2),
        tf.keras.layers.Dense(16, activation='relu'),
        tf.keras.layers.Dense(1)
    ])
    return model


def rmse(y_true, y_pred):
    """Calculate RMSE"""
    return np.sqrt(mean_squared_error(y_true, y_pred))


def main():
    print("=" * 70)
    print("RUL Prediction: TensorFlow LSTM Model Training")
    print("=" * 70)
    
    # Load training data
    print("\n[1/8] Loading training data...")
    train_df = load_data(TRAIN_FILE)
    print(f"    Loaded {train_df.shape[0]} rows, {train_df.shape[1]} columns")
    
    # Remove constant columns
    print("\n[2/8] Removing constant columns...")
    train_df, const_cols = remove_constant_cols(train_df)
    print(f"    Removed {len(const_cols)} columns: {const_cols}")
    print(f"    Remaining: {train_df.shape[1]} columns")
    
    # Add RUL
    print("\n[3/8] Adding RUL labels...")
    train_df = add_rul(train_df)
    print(f"    RUL range: {train_df['RUL'].min():.1f} - {train_df['RUL'].max():.1f}")
    
    # Fit scaler
    print("\n[4/8] Fitting StandardScaler...")
    scaler, feature_cols = fit_scaler(train_df)
    print(f"    Fitted on {len(feature_cols)} features")
    
    # Build windows
    print(f"\n[5/8] Building sliding windows (window_size={WINDOW_SIZE})...")
    X_train, y_train = build_sliding_windows(train_df, feature_cols, scaler, WINDOW_SIZE)
    print(f"    Created {len(X_train)} windows")
    print(f"    X shape: {X_train.shape}, y shape: {y_train.shape}")
    
    # Create dataset
    print(f"\n[6/8] Creating TensorFlow dataset (batch_size={BATCH_SIZE})...")
    train_dataset = create_tf_dataset(X_train, y_train, BATCH_SIZE, shuffle=True)
    print(f"    Total batches: {len(train_dataset)}")
    
    # Build model
    print("\n[7/8] Building LSTM model...")
    input_shape = (WINDOW_SIZE, len(feature_cols))
    model = build_model(input_shape)
    model.summary()
    
    # Compile model
    print("\n[8/8] Compiling model...")
    optimizer = tf.keras.optimizers.Adam(learning_rate=LR)
    model.compile(optimizer=optimizer, loss='mse', metrics=['mae'])
    
    # Callbacks
    callbacks = [
        tf.keras.callbacks.EarlyStopping(
            monitor='loss', patience=5, restore_best_weights=True,
            verbose=1
        ),
        tf.keras.callbacks.ReduceLROnPlateau(
            monitor='loss', factor=0.5, patience=3, min_lr=1e-6,
            verbose=1
        )
    ]
    
    # Train
    print("\n" + "=" * 70)
    print("Training...")
    print("=" * 70)
    history = model.fit(
        train_dataset,
        epochs=EPOCHS,
        callbacks=callbacks,
        verbose=1
    )
    
    # Evaluate on training data
    print("\n" + "=" * 70)
    print("Evaluation on Training Data")
    print("=" * 70)
    y_pred_train = model.predict(X_train, verbose=0)
    train_rmse = rmse(y_train, y_pred_train)
    train_mae = mean_absolute_error(y_train, y_pred_train)
    print(f"Train RMSE: {train_rmse:.4f}")
    print(f"Train MAE:  {train_mae:.4f}")
    
    # Load and prepare test data
    print("\n" + "=" * 70)
    print("Evaluation on Test Data")
    print("=" * 70)
    try:
        print("Loading test data...")
        test_df = load_data(TEST_FILE)
        print(f"  Loaded {test_df.shape[0]} rows, {test_df.shape[1]} columns")
        
        # Remove same constant columns
        test_df = test_df.drop(columns=[col for col in const_cols if col in test_df.columns])
        
        # Add RUL based on test data (offset)
        test_df['RUL'] = test_df.groupby(0)[1].transform(max) - test_df[1]
        
        # Build windows
        print("Building test windows...")
        X_test, y_test = build_sliding_windows(test_df, feature_cols, scaler, WINDOW_SIZE)
        print(f"  Created {len(X_test)} windows")
        
        # Predict
        y_pred_test = model.predict(X_test, verbose=0)
        test_rmse = rmse(y_test, y_pred_test)
        test_mae = mean_absolute_error(y_test, y_pred_test)
        print(f"Test RMSE: {test_rmse:.4f}")
        print(f"Test MAE:  {test_mae:.4f}")
        
        # Load ground truth RUL
        if os.path.exists(RUL_FILE):
            print(f"\nLoading ground truth from {RUL_FILE}...")
            rul_true = np.loadtxt(RUL_FILE)
            print(f"  Ground truth RUL values (first 5): {rul_true[:5]}")
        
    except FileNotFoundError as e:
        print(f"  Warning: {e}")
    
    # Save model and scaler
    print("\n" + "=" * 70)
    print("Saving artifacts...")
    print("=" * 70)
    model.save('lstm_rul_model.h5')
    print("  ✓ Saved model to lstm_rul_model.h5")
    
    with open('scaler.pkl', 'wb') as f:
        pickle.dump(scaler, f)
    print("  ✓ Saved scaler to scaler.pkl")
    
    with open('feature_cols.pkl', 'wb') as f:
        pickle.dump(feature_cols, f)
    print("  ✓ Saved feature_cols to feature_cols.pkl")
    
    print("\n" + "=" * 70)
    print("Training complete!")
    print("=" * 70)


if __name__ == "__main__":
    main()
