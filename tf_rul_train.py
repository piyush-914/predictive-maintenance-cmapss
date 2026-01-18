import os
import numpy as np
import pandas as pd
import tensorflow as tf
from sklearn.preprocessing import StandardScaler

# Configuration
WINDOW_SIZE = 30
BATCH_SIZE = 64
SEED = 42

# Set seeds
np.random.seed(SEED)
tf.random.set_seed(SEED)

DATA_FILE = 'train_FD001.txt'


def load_and_prepare_data(path):
    """Load data, remove constant columns, and add RUL labels"""
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    
    df = pd.read_csv(path, sep="\s+", header=None)
    print(f"Loaded {df.shape[0]} rows and {df.shape[1]} columns")
    
    # Remove constant columns
    constant_cols = [col for col in df.columns if df[col].nunique() == 1]
    print(f"Removing {len(constant_cols)} constant columns: {constant_cols}")
    df = df.drop(columns=constant_cols)
    
    # Add RUL column
    df['RUL'] = df.groupby(0)[1].transform(max) - df[1]
    print(f"After adding RUL: {df.shape[1]} columns")
    
    return df


def split_by_units(df, val_ratio=0.2):
    """Split data by engine units"""
    unit_ids = df[0].unique()
    np.random.shuffle(unit_ids)
    
    split_idx = int(len(unit_ids) * (1 - val_ratio))
    train_units = unit_ids[:split_idx]
    val_units = unit_ids[split_idx:]
    
    train_df = df[df[0].isin(train_units)].copy()
    val_df = df[df[0].isin(val_units)].copy()
    
    print(f"Train: {len(train_units)} units, {len(train_df)} samples")
    print(f"Val: {len(val_units)} units, {len(val_df)} samples")
    
    return train_df, val_df


def fit_scaler(train_df):
    """Fit StandardScaler on training features"""
    # Feature columns exclude unit_id (0), time_cycle (1), and RUL
    feature_cols = [col for col in train_df.columns if col not in [0, 1, 'RUL']]
    
    scaler = StandardScaler()
    scaler.fit(train_df[feature_cols])
    
    print(f"Fitted scaler on {len(feature_cols)} features")
    return scaler, feature_cols


def build_sliding_windows(df, feature_cols, scaler, window_size):
    """Create sliding windows from time series data"""
    sequences = []
    targets = []
    
    for unit_id in df[0].unique():
        # Get data for this unit and sort by time
        unit_data = df[df[0] == unit_id].sort_values(by=1)
        
        # Scale features
        features = scaler.transform(unit_data[feature_cols])
        rul_values = unit_data['RUL'].values
        
        # Create windows
        for i in range(len(unit_data) - window_size + 1):
            window = features[i:i + window_size]
            target = rul_values[i + window_size - 1]
            
            sequences.append(window)
            targets.append(target)
    
    X = np.array(sequences, dtype=np.float32)
    y = np.array(targets, dtype=np.float32)
    
    print(f"Created {len(X)} windows of shape {X[0].shape}")
    return X, y


def create_tf_dataset(X, y, batch_size, shuffle=True):
    """Create TensorFlow data pipeline"""
    dataset = tf.data.Dataset.from_tensor_slices((X, y))
    
    if shuffle:
        dataset = dataset.shuffle(buffer_size=len(X), seed=SEED)
    
    dataset = dataset.batch(batch_size)
    dataset = dataset.prefetch(tf.data.AUTOTUNE)
    
    return dataset


def main():
    print("=" * 60)
    print("TensorFlow RUL Prediction - Data Pipeline")
    print("=" * 60)
    
    # Load and prepare data
    df = load_and_prepare_data(DATA_FILE)
    
    # Split by units
    train_df, val_df = split_by_units(df, val_ratio=0.2)
    
    # Fit scaler on training data
    scaler, feature_cols = fit_scaler(train_df)
    
    # Build sliding windows
    print(f"\nBuilding sliding windows (window_size={WINDOW_SIZE})...")
    X_train, y_train = build_sliding_windows(train_df, feature_cols, scaler, WINDOW_SIZE)
    X_val, y_val = build_sliding_windows(val_df, feature_cols, scaler, WINDOW_SIZE)
    
    # Create TensorFlow datasets
    print(f"\nCreating TensorFlow data pipelines (batch_size={BATCH_SIZE})...")
    train_dataset = create_tf_dataset(X_train, y_train, BATCH_SIZE, shuffle=True)
    val_dataset = create_tf_dataset(X_val, y_val, BATCH_SIZE, shuffle=False)
    
    print("\n" + "=" * 60)
    print("Data pipeline ready!")
    print(f"Train batches: {len(train_dataset)}")
    print(f"Val batches: {len(val_dataset)}")
    print(f"Input shape: (batch_size, {WINDOW_SIZE}, {len(feature_cols)})")
    print("=" * 60)
    
    # Verify by iterating one batch
    for X_batch, y_batch in train_dataset.take(1):
        print(f"\nSample batch:")
        print(f"  X shape: {X_batch.shape}")
        print(f"  y shape: {y_batch.shape}")
        print(f"  y sample values: {y_batch[:5].numpy()}")


if __name__ == "__main__":
    main()
