"""
Analyze and visualize the Mouse Tuples Dataset
"""

import pandas as pd
import numpy as np

def analyze_dataset(csv_file='mouse_tuples_dataset.csv'):
    """Comprehensive analysis of the tuples dataset"""
    
    print("="*80)
    print("MOUSE MOVEMENT TUPLES DATASET ANALYSIS")
    print("="*80)
    
    # Load dataset
    df = pd.read_csv(csv_file)
    
    # Basic Information
    print("\n1. BASIC INFORMATION")
    print("-" * 80)
    print(f"Total Rows: {len(df):,}")
    print(f"Total Columns: {len(df.columns)}")
    print(f"Memory Usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    
    # Column Information
    print("\n2. COLUMN INFORMATION")
    print("-" * 80)
    print(f"Columns: {list(df.columns)}")
    
    # Data Types
    print("\n3. DATA TYPES")
    print("-" * 80)
    print(df.dtypes)
    
    # Missing Values
    print("\n4. MISSING VALUES")
    print("-" * 80)
    missing = df.isnull().sum()
    if missing.sum() == 0:
        print("✓ No missing values found!")
    else:
        print(missing[missing > 0])
    
    # User and Session Information
    print("\n5. USER & SESSION INFORMATION")
    print("-" * 80)
    print(f"Unique Users: {df['user_id'].nunique()}")
    print(f"Unique Sessions: {df['session_id'].nunique()}")
    print(f"Average tuples per session: {len(df) / df['session_id'].nunique():.2f}")
    
    # Class Distribution
    print("\n6. CLASS DISTRIBUTION")
    print("-" * 80)
    print(df['is_legitimate'].value_counts())
    print(f"\nLegitimate: {(df['is_legitimate'] == 1).sum():,} ({(df['is_legitimate'] == 1).sum()/len(df)*100:.2f}%)")
    print(f"Illegitimate: {(df['is_legitimate'] == 0).sum():,} ({(df['is_legitimate'] == 0).sum()/len(df)*100:.2f}%)")
    
    # Button Distribution
    print("\n7. MOUSE BUTTON DISTRIBUTION")
    print("-" * 80)
    button_map = {0: 'NoButton', 1: 'Left', 2: 'Right'}
    button_counts = df['button'].value_counts()
    for btn_code, count in button_counts.items():
        btn_name = button_map.get(btn_code, 'Unknown')
        print(f"{btn_name}: {count:,} ({count/len(df)*100:.2f}%)")
    
    # State Distribution
    print("\n8. MOUSE STATE DISTRIBUTION")
    print("-" * 80)
    state_map = {0: 'Move', 1: 'Pressed', 2: 'Released', 3: 'Drag'}
    state_counts = df['state'].value_counts()
    for state_code, count in state_counts.items():
        state_name = state_map.get(state_code, 'Unknown')
        print(f"{state_name}: {count:,} ({count/len(df)*100:.2f}%)")
    
    # Statistical Summary
    print("\n9. STATISTICAL SUMMARY - BEHAVIORAL FEATURES")
    print("-" * 80)
    
    behavioral_features = [
        'distance_1_2', 'distance_2_3',
        'velocity_1_2', 'velocity_2_3',
        'acceleration', 'jerk',
        'angle_degrees', 'curvature'
    ]
    
    stats_df = df[behavioral_features].describe()
    print(stats_df.to_string())
    
    # Coordinate Range
    print("\n10. COORDINATE RANGES")
    print("-" * 80)
    print(f"X-coordinates: [{df[['x1', 'x2', 'x3']].min().min()}, {df[['x1', 'x2', 'x3']].max().max()}]")
    print(f"Y-coordinates: [{df[['y1', 'y2', 'y3']].min().min()}, {df[['y1', 'y2', 'y3']].max().max()}]")
    
    # Time Analysis
    print("\n11. TEMPORAL ANALYSIS")
    print("-" * 80)
    print(f"Time diff 1-2 (seconds):")
    print(f"  Mean: {df['time_diff_1_2'].mean():.4f}")
    print(f"  Median: {df['time_diff_1_2'].median():.4f}")
    print(f"  Min: {df['time_diff_1_2'].min():.4f}")
    print(f"  Max: {df['time_diff_1_2'].max():.4f}")
    
    print(f"\nTime diff 2-3 (seconds):")
    print(f"  Mean: {df['time_diff_2_3'].mean():.4f}")
    print(f"  Median: {df['time_diff_2_3'].median():.4f}")
    print(f"  Min: {df['time_diff_2_3'].min():.4f}")
    print(f"  Max: {df['time_diff_2_3'].max():.4f}")
    
    # Velocity Analysis
    print("\n12. VELOCITY ANALYSIS")
    print("-" * 80)
    print(f"Velocity 1-2 (pixels/sec):")
    print(f"  Mean: {df['velocity_1_2'].mean():.2f}")
    print(f"  Median: {df['velocity_1_2'].median():.2f}")
    print(f"  Max: {df['velocity_1_2'].max():.2f}")
    
    print(f"\nVelocity 2-3 (pixels/sec):")
    print(f"  Mean: {df['velocity_2_3'].mean():.2f}")
    print(f"  Median: {df['velocity_2_3'].median():.2f}")
    print(f"  Max: {df['velocity_2_3'].max():.2f}")
    
    # Acceleration Analysis
    print("\n13. ACCELERATION ANALYSIS")
    print("-" * 80)
    print(f"Mean: {df['acceleration'].mean():.2f}")
    print(f"Median: {df['acceleration'].median():.2f}")
    print(f"Std Dev: {df['acceleration'].std():.2f}")
    print(f"Min: {df['acceleration'].min():.2f}")
    print(f"Max: {df['acceleration'].max():.2f}")
    
    # Angle Analysis
    print("\n14. ANGLE ANALYSIS")
    print("-" * 80)
    print(f"Mean angle: {df['angle_degrees'].mean():.2f}°")
    print(f"Median angle: {df['angle_degrees'].median():.2f}°")
    print(f"Std Dev: {df['angle_degrees'].std():.2f}°")
    
    # Curvature Analysis
    print("\n15. CURVATURE ANALYSIS")
    print("-" * 80)
    print(f"Mean: {df['curvature'].mean():.6f}")
    print(f"Median: {df['curvature'].median():.6f}")
    print(f"Std Dev: {df['curvature'].std():.6f}")
    print(f"Max: {df['curvature'].max():.6f}")
    
    # Sample Data
    print("\n16. SAMPLE DATA (First 5 rows)")
    print("-" * 80)
    print(df.head().to_string())
    
    # Feature Correlations
    print("\n17. FEATURE CORRELATIONS (Top 10)")
    print("-" * 80)
    corr_matrix = df[behavioral_features].corr()
    
    # Get upper triangle of correlation matrix
    upper_tri = corr_matrix.where(
        np.triu(np.ones(corr_matrix.shape), k=1).astype(bool)
    )
    
    # Find features with high correlation
    correlations = []
    for column in upper_tri.columns:
        for index in upper_tri.index:
            if not pd.isna(upper_tri.loc[index, column]):
                correlations.append({
                    'Feature 1': index,
                    'Feature 2': column,
                    'Correlation': abs(upper_tri.loc[index, column])
                })
    
    corr_df = pd.DataFrame(correlations).sort_values('Correlation', ascending=False)
    print(corr_df.head(10).to_string(index=False))
    
    # Data Quality Checks
    print("\n18. DATA QUALITY CHECKS")
    print("-" * 80)
    
    # Check for zero time differences
    zero_time_1_2 = (df['time_diff_1_2'] == 0).sum()
    zero_time_2_3 = (df['time_diff_2_3'] == 0).sum()
    print(f"Zero time differences (1-2): {zero_time_1_2:,} ({zero_time_1_2/len(df)*100:.2f}%)")
    print(f"Zero time differences (2-3): {zero_time_2_3:,} ({zero_time_2_3/len(df)*100:.2f}%)")
    
    # Check for extreme coordinates
    extreme_coords = ((df[['x1', 'x2', 'x3']] > 10000) | (df[['y1', 'y2', 'y3']] > 10000)).any(axis=1).sum()
    print(f"Rows with extreme coordinates (>10000): {extreme_coords:,} ({extreme_coords/len(df)*100:.2f}%)")
    
    # Check for negative values in distances
    negative_dist = ((df['distance_1_2'] < 0) | (df['distance_2_3'] < 0)).sum()
    print(f"Negative distances: {negative_dist}")
    
    print("\n" + "="*80)
    print("ANALYSIS COMPLETE!")
    print("="*80)
    
    return df

if __name__ == "__main__":
    df = analyze_dataset('mouse_tuples_dataset.csv')

