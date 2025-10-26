# Mouse Movement Tuples Dataset - Summary

## ✅ Dataset Successfully Generated!

### 📊 Dataset Overview
- **Filename**: `mouse_tuples_dataset.csv`
- **Total Rows**: **30,285** (exceeds your 5,000+ requirement by 6x!)
- **Total Columns**: 22
- **File Size**: ~8.14 MB
- **Format**: CSV (Comma-Separated Values)

---

## 📁 Files Generated

### 1. **mouse_tuples_dataset.csv** (Main Dataset)
The complete tuples dataset with 30,285 rows of behavioral biometric features.

### 2. **generate_tuples_dataset.py** (Generation Script)
Python script that processes raw mouse movement data and generates the tuples dataset.

### 3. **analyze_tuples_dataset.py** (Analysis Script)
Comprehensive analysis script that provides detailed statistics and insights.

### 4. **TUPLES_DATASET_README.md** (Documentation)
Complete documentation explaining all features, usage examples, and ML applications.

### 5. **DATASET_SUMMARY.md** (This File)
Quick reference summary of the dataset.

---

## 🎯 Dataset Purpose

This dataset is designed for **Session-Level Identity Assurance** for doctors/users by analyzing:
- Mouse movement patterns
- Click behaviors
- Scrolling patterns
- Behavioral signatures

**Use Cases**:
- ✅ Behavioral biometric authentication
- ✅ Continuous user verification during sessions
- ✅ Anomaly detection for unauthorized access
- ✅ Machine learning model training

---

## 📋 Dataset Structure

### Column Categories

#### 1. **Identity Columns** (3)
- `user_id` - User identifier
- `session_id` - Session identifier
- `tuple_index` - Tuple position in session

#### 2. **Coordinate Features** (6)
- `x1, y1` - First point coordinates
- `x2, y2` - Second point coordinates
- `x3, y3` - Third point coordinates

#### 3. **Temporal Features** (2)
- `time_diff_1_2` - Time between point 1 and 2
- `time_diff_2_3` - Time between point 2 and 3

#### 4. **Distance Features** (2)
- `distance_1_2` - Distance between point 1 and 2
- `distance_2_3` - Distance between point 2 and 3

#### 5. **Velocity Features** (2)
- `velocity_1_2` - Velocity from point 1 to 2
- `velocity_2_3` - Velocity from point 2 to 3

#### 6. **Motion Dynamics** (4)
- `acceleration` - Rate of velocity change
- `jerk` - Rate of acceleration change
- `angle_degrees` - Angle formed by 3 points
- `curvature` - Path curvature

#### 7. **Interaction Features** (2)
- `button` - Mouse button (0=None, 1=Left, 2=Right)
- `state` - Mouse state (0=Move, 1=Pressed, 2=Released, 3=Drag)

#### 8. **Label** (1)
- `is_legitimate` - 1=Legitimate, 0=Illegitimate

---

## 📈 Key Statistics

### Mouse Behavior Distribution
- **NoButton**: 92.87% (28,125 tuples)
- **Left Click**: 7.09% (2,148 tuples)
- **Right Click**: 0.04% (12 tuples)

### Mouse State Distribution
- **Move**: 88.71% (26,867 tuples)
- **Drag**: 4.15% (1,258 tuples)
- **Pressed**: 3.57% (1,080 tuples)
- **Released**: 3.57% (1,080 tuples)

### Behavioral Features
| Feature | Mean | Median | Std Dev |
|---------|------|--------|---------|
| Velocity | 374.90 px/s | 83.09 px/s | 951.72 |
| Acceleration | 924.70 | 0.00 | 24,838.51 |
| Angle | 30.55° | 12.16° | 43.67° |
| Curvature | 0.049 | 0.005 | 0.148 |

---

## 🚀 Quick Start Guide

### Load the Dataset
```python
import pandas as pd

# Load dataset
df = pd.read_csv('mouse_tuples_dataset.csv')

# Display info
print(f"Shape: {df.shape}")
print(df.head())
```

### Select Features for ML
```python
# Behavioral features
features = [
    'distance_1_2', 'distance_2_3',
    'velocity_1_2', 'velocity_2_3',
    'acceleration', 'jerk',
    'angle_degrees', 'curvature',
    'button', 'state'
]

X = df[features]
y = df['is_legitimate']
```

### Train a Model
```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# Evaluate
score = model.score(X_test, y_test)
print(f"Accuracy: {score:.2%}")
```

---

## 🔍 Data Quality

### ✅ Quality Checks Passed
- ✅ No missing values
- ✅ No negative distances
- ✅ All data types correct
- ✅ Consistent structure

### ⚠️ Notes
- 9.06% of tuples have zero time differences (simultaneous events)
- 0.01% have extreme coordinates (>10,000 pixels)
- All legitimate sessions in current dataset (can add illegitimate from test_files)

---

## 🎓 Machine Learning Applications

### 1. **Binary Classification**
Classify tuples as legitimate or illegitimate users.

**Recommended Algorithms**:
- Random Forest
- XGBoost
- Neural Networks
- SVM

### 2. **Anomaly Detection**
Detect unusual mouse movement patterns.

**Recommended Algorithms**:
- Isolation Forest
- One-Class SVM
- Autoencoders
- Local Outlier Factor

### 3. **User Authentication**
Verify user identity based on behavioral patterns.

**Approach**:
- Extract session-level statistics
- Compare against user profile
- Calculate similarity score

---

## 📊 Feature Importance (Top Correlations)

1. **velocity_2_3 ↔ acceleration**: 0.586
2. **distance_1_2 ↔ distance_2_3**: 0.498
3. **velocity_1_2 ↔ jerk**: 0.437
4. **angle_degrees ↔ curvature**: 0.317

---

## 🔧 How to Regenerate Dataset

If you need to regenerate or modify the dataset:

```bash
# Run the generation script
python generate_tuples_dataset.py

# Analyze the generated dataset
python analyze_tuples_dataset.py
```

### Modify Generation Parameters
Edit `generate_tuples_dataset.py`:
```python
# Change minimum rows
generate_tuples_dataset(
    output_file='mouse_tuples_dataset.csv',
    min_rows=10000  # Change this value
)
```

---

## 📚 Additional Resources

### Documentation Files
1. **TUPLES_DATASET_README.md** - Complete feature documentation
2. **README.md** - Original dataset information

### Scripts
1. **generate_tuples_dataset.py** - Dataset generation
2. **analyze_tuples_dataset.py** - Dataset analysis

---

## ✨ Next Steps

### Recommended Actions:
1. ✅ **Load and explore** the dataset
2. ✅ **Visualize** behavioral patterns
3. ✅ **Train ML models** for authentication
4. ✅ **Evaluate** model performance
5. ✅ **Deploy** for real-time monitoring

### For Production Use:
- Add illegitimate sessions from test_files
- Balance the dataset (legitimate vs illegitimate)
- Normalize features before training
- Implement cross-validation
- Test with real doctor/user data

---

## 📞 Support

For questions or issues:
1. Review **TUPLES_DATASET_README.md** for detailed documentation
2. Run **analyze_tuples_dataset.py** for dataset insights
3. Check the original Mouse Dynamics Challenge repository

---

## 🎉 Success!

Your **Mouse Movement Tuples Dataset** is ready for:
- ✅ Behavioral biometric research
- ✅ Session-level identity assurance
- ✅ Machine learning model training
- ✅ Anomaly detection systems

**Total Rows**: 30,285 ✓ (Exceeds 5,000+ requirement!)

---

*Generated from Balabit Mouse Dynamics Challenge Dataset*
*For Session-Level Identity Assurance Component*

