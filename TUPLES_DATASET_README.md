# Mouse Movement Tuples Dataset

## Overview
This dataset contains **30,285 tuples** extracted from mouse movement sessions for behavioral biometric analysis and session-level identity assurance. Each tuple represents three consecutive mouse events with computed behavioral features.

## Dataset File
- **Filename**: `mouse_tuples_dataset.csv`
- **Total Rows**: 30,285
- **Total Columns**: 22
- **Format**: CSV (Comma-Separated Values)

## Use Case
This dataset is designed for:
- **Behavioral Biometric Authentication**: Verify doctor/user identity based on mouse movement patterns
- **Session-Level Identity Assurance**: Detect unauthorized access during active sessions
- **Anomaly Detection**: Identify illegitimate users based on behavioral signatures
- **Machine Learning**: Train models to distinguish between legitimate and illegitimate users

## Column Descriptions

### Identity Columns
| Column | Type | Description |
|--------|------|-------------|
| `user_id` | String | User identifier (e.g., user12, user15) |
| `session_id` | String | Session identifier (e.g., session_2144641057) |
| `tuple_index` | Integer | Index of the tuple within the session (0 to N-1) |

### Coordinate Features (3 consecutive points)
| Column | Type | Description |
|--------|------|-------------|
| `x1` | Integer | X-coordinate of first point (pixels) |
| `y1` | Integer | Y-coordinate of first point (pixels) |
| `x2` | Integer | X-coordinate of second point (pixels) |
| `y2` | Integer | Y-coordinate of second point (pixels) |
| `x3` | Integer | X-coordinate of third point (pixels) |
| `y3` | Integer | Y-coordinate of third point (pixels) |

### Temporal Features
| Column | Type | Description |
|--------|------|-------------|
| `time_diff_1_2` | Float | Time difference between point 1 and 2 (seconds) |
| `time_diff_2_3` | Float | Time difference between point 2 and 3 (seconds) |

### Distance Features
| Column | Type | Description |
|--------|------|-------------|
| `distance_1_2` | Float | Euclidean distance between point 1 and 2 (pixels) |
| `distance_2_3` | Float | Euclidean distance between point 2 and 3 (pixels) |

### Velocity Features
| Column | Type | Description |
|--------|------|-------------|
| `velocity_1_2` | Float | Velocity from point 1 to 2 (pixels/second) |
| `velocity_2_3` | Float | Velocity from point 2 to 3 (pixels/second) |

### Motion Dynamics Features
| Column | Type | Description |
|--------|------|-------------|
| `acceleration` | Float | Rate of change of velocity (pixels/second²) |
| `jerk` | Float | Rate of change of acceleration (pixels/second³) |
| `angle_degrees` | Float | Angle formed by three consecutive points (0-180 degrees) |
| `curvature` | Float | Curvature at the middle point using Menger curvature formula |

### Interaction Features
| Column | Type | Description |
|--------|------|-------------|
| `button` | Integer | Mouse button state: 0=NoButton, 1=Left, 2=Right |
| `state` | Integer | Mouse state: 0=Move, 1=Pressed, 2=Released, 3=Drag |

### Label
| Column | Type | Description |
|--------|------|-------------|
| `is_legitimate` | Integer | 1=Legitimate user, 0=Illegitimate/Impostor |

## Feature Engineering Details

### Distance Calculation
```
distance = √((x2 - x1)² + (y2 - y1)²)
```

### Velocity Calculation
```
velocity = distance / time_difference
```

### Acceleration Calculation
```
acceleration = (velocity_2_3 - velocity_1_2) / time_diff_2_3
```

### Jerk Calculation
```
jerk = (current_acceleration - previous_acceleration) / time_difference
```

### Angle Calculation
Uses dot product of vectors formed by consecutive points:
```
angle = arccos(dot_product / (magnitude1 × magnitude2))
```

### Curvature Calculation
Uses Menger curvature formula:
```
curvature = 4 × area / (side_a × side_b × side_c)
```

## Dataset Statistics

### Numerical Features Summary
| Feature | Mean | Std | Min | Max |
|---------|------|-----|-----|-----|
| x-coordinates | ~750 | ~530 | 0 | 65535 |
| y-coordinates | ~501 | ~444 | 0 | 65535 |
| velocity | ~200-300 | varies | 0 | high |
| acceleration | varies | varies | negative | positive |
| angle_degrees | 30.5 | 43.7 | 0 | 180 |
| curvature | 0.049 | 0.148 | 0 | 1.414 |

### Class Distribution
- **Legitimate sessions**: 30,285 tuples (100% in current dataset)
- **Illegitimate sessions**: Can be added from test_files with labels

## Usage Examples

### Python - Load Dataset
```python
import pandas as pd

# Load the dataset
df = pd.read_csv('mouse_tuples_dataset.csv')

# Display basic info
print(f"Dataset shape: {df.shape}")
print(f"Columns: {list(df.columns)}")
print(df.head())
```

### Python - Feature Selection
```python
# Select behavioral features for ML
feature_columns = [
    'distance_1_2', 'distance_2_3',
    'velocity_1_2', 'velocity_2_3',
    'acceleration', 'jerk',
    'angle_degrees', 'curvature',
    'button', 'state'
]

X = df[feature_columns]
y = df['is_legitimate']
```

### Python - Session-Level Analysis
```python
# Analyze per session
session_stats = df.groupby(['user_id', 'session_id']).agg({
    'velocity_1_2': ['mean', 'std', 'max'],
    'acceleration': ['mean', 'std'],
    'angle_degrees': ['mean', 'std'],
    'curvature': ['mean', 'std']
})
```

## Machine Learning Applications

### 1. Binary Classification
- **Task**: Classify tuples as legitimate (1) or illegitimate (0)
- **Features**: All behavioral features
- **Algorithms**: Random Forest, SVM, Neural Networks, XGBoost

### 2. Anomaly Detection
- **Task**: Detect unusual mouse movement patterns
- **Features**: Velocity, acceleration, jerk, curvature
- **Algorithms**: Isolation Forest, One-Class SVM, Autoencoders

### 3. User Authentication
- **Task**: Verify if current session belongs to claimed user
- **Features**: Session-level aggregated statistics
- **Algorithms**: Distance-based methods, Ensemble models

## Data Quality Notes

1. **Missing Values**: None (all tuples are complete)
2. **Outliers**: Some extreme values in coordinates (65535) may indicate edge cases
3. **Zero Values**: Time differences of 0 indicate simultaneous events
4. **Normalization**: Recommended for distance and velocity features before ML

## Generation Script
The dataset was generated using `generate_tuples_dataset.py` which:
1. Reads raw mouse movement session files
2. Extracts consecutive triplets of mouse events
3. Computes behavioral features for each triplet
4. Exports to CSV format

## Citation
If you use this dataset, please cite:
```
Balabit Mouse Dynamics Challenge Dataset
Mouse Movement Tuples Dataset for Behavioral Biometric Analysis
Generated from: https://github.com/balabit/Mouse-Dynamics-Challenge
```

## License
This dataset is derived from the Balabit Mouse Dynamics Challenge dataset.
Please refer to the original dataset license for usage terms.

## Contact & Support
For questions or issues regarding this dataset, please refer to the original
Mouse Dynamics Challenge repository or contact the dataset maintainer.

