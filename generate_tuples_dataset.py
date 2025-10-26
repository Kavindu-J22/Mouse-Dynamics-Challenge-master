"""
Generate Tuples Dataset for Mouse Movement Analysis
Creates a CSV file with behavioral biometric features extracted from mouse movement data
"""

import os
import pandas as pd
import numpy as np
from pathlib import Path
import glob

def calculate_distance(x1, y1, x2, y2):
    """Calculate Euclidean distance between two points"""
    return np.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def calculate_velocity(distance, time_diff):
    """Calculate velocity (pixels per second)"""
    if time_diff == 0:
        return 0
    return distance / time_diff

def calculate_acceleration(v1, v2, time_diff):
    """Calculate acceleration"""
    if time_diff == 0:
        return 0
    return (v2 - v1) / time_diff

def calculate_angle(x1, y1, x2, y2, x3, y3):
    """Calculate angle between three consecutive points"""
    if x2 == x1 and y2 == y1:
        return 0
    if x3 == x2 and y3 == y2:
        return 0
    
    # Vector 1: from point1 to point2
    v1_x, v1_y = x2 - x1, y2 - y1
    # Vector 2: from point2 to point3
    v2_x, v2_y = x3 - x2, y3 - y2
    
    # Calculate angle using dot product
    dot_product = v1_x * v2_x + v1_y * v2_y
    mag1 = np.sqrt(v1_x**2 + v1_y**2)
    mag2 = np.sqrt(v2_x**2 + v2_y**2)
    
    if mag1 == 0 or mag2 == 0:
        return 0
    
    cos_angle = dot_product / (mag1 * mag2)
    cos_angle = np.clip(cos_angle, -1, 1)  # Handle floating point errors
    angle = np.arccos(cos_angle)
    return np.degrees(angle)

def calculate_curvature(x1, y1, x2, y2, x3, y3):
    """Calculate curvature at a point"""
    # Using Menger curvature formula
    area = abs((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)) / 2.0
    
    a = calculate_distance(x1, y1, x2, y2)
    b = calculate_distance(x2, y2, x3, y3)
    c = calculate_distance(x1, y1, x3, y3)
    
    if a * b * c == 0:
        return 0
    
    curvature = 4 * area / (a * b * c)
    return curvature

def process_session_file(file_path, user_id, session_id, is_legitimate=1):
    """Process a single session file and extract tuples"""
    try:
        df = pd.read_csv(file_path)
        
        if len(df) < 3:
            return []
        
        tuples_data = []
        
        # Process consecutive triplets of mouse events
        for i in range(len(df) - 2):
            row1 = df.iloc[i]
            row2 = df.iloc[i + 1]
            row3 = df.iloc[i + 2]
            
            # Extract coordinates
            x1, y1 = row1['x'], row1['y']
            x2, y2 = row2['x'], row2['y']
            x3, y3 = row3['x'], row3['y']
            
            # Time differences
            t1 = row1['client timestamp']
            t2 = row2['client timestamp']
            t3 = row3['client timestamp']
            
            time_diff_1_2 = t2 - t1
            time_diff_2_3 = t3 - t2
            
            # Calculate distances
            distance_1_2 = calculate_distance(x1, y1, x2, y2)
            distance_2_3 = calculate_distance(x2, y2, x3, y3)
            
            # Calculate velocities
            velocity_1_2 = calculate_velocity(distance_1_2, time_diff_1_2)
            velocity_2_3 = calculate_velocity(distance_2_3, time_diff_2_3)
            
            # Calculate acceleration
            acceleration = calculate_acceleration(velocity_1_2, velocity_2_3, time_diff_2_3)
            
            # Calculate angle
            angle = calculate_angle(x1, y1, x2, y2, x3, y3)
            
            # Calculate curvature
            curvature = calculate_curvature(x1, y1, x2, y2, x3, y3)
            
            # Calculate jerk (rate of change of acceleration)
            if i > 0:
                prev_row = df.iloc[i - 1]
                prev_x, prev_y = prev_row['x'], prev_row['y']
                prev_t = prev_row['client timestamp']
                
                prev_distance = calculate_distance(prev_x, prev_y, x1, y1)
                prev_time_diff = t1 - prev_t
                prev_velocity = calculate_velocity(prev_distance, prev_time_diff)
                prev_acceleration = calculate_acceleration(prev_velocity, velocity_1_2, time_diff_1_2)
                
                jerk = (acceleration - prev_acceleration) / time_diff_1_2 if time_diff_1_2 > 0 else 0
            else:
                jerk = 0
            
            # Button and state encoding
            button_encoded = 1 if row2['button'] == 'Left' else (2 if row2['button'] == 'Right' else 0)
            
            state_map = {'Move': 0, 'Pressed': 1, 'Released': 2, 'Drag': 3}
            state_encoded = state_map.get(row2['state'], 0)
            
            # Create tuple
            tuple_data = {
                'user_id': user_id,
                'session_id': session_id,
                'tuple_index': i,
                'x1': x1,
                'y1': y1,
                'x2': x2,
                'y2': y2,
                'x3': x3,
                'y3': y3,
                'time_diff_1_2': time_diff_1_2,
                'time_diff_2_3': time_diff_2_3,
                'distance_1_2': distance_1_2,
                'distance_2_3': distance_2_3,
                'velocity_1_2': velocity_1_2,
                'velocity_2_3': velocity_2_3,
                'acceleration': acceleration,
                'jerk': jerk,
                'angle_degrees': angle,
                'curvature': curvature,
                'button': button_encoded,
                'state': state_encoded,
                'is_legitimate': is_legitimate
            }
            
            tuples_data.append(tuple_data)
        
        return tuples_data
    
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return []

def generate_tuples_dataset(output_file='mouse_tuples_dataset.csv', min_rows=5000):
    """Generate tuples dataset from all session files"""
    
    print("Starting tuples dataset generation...")
    
    all_tuples = []
    
    # Process training files (legitimate sessions)
    training_path = Path('training_files')
    if training_path.exists():
        print("\nProcessing training files (legitimate sessions)...")
        
        for user_folder in training_path.iterdir():
            if user_folder.is_dir():
                user_id = user_folder.name
                print(f"  Processing {user_id}...")
                
                for session_file in user_folder.iterdir():
                    if session_file.is_file():
                        session_id = session_file.name
                        tuples = process_session_file(session_file, user_id, session_id, is_legitimate=1)
                        all_tuples.extend(tuples)
                        
                        if len(all_tuples) >= min_rows:
                            print(f"    Reached {len(all_tuples)} rows, stopping early...")
                            break
                
                if len(all_tuples) >= min_rows:
                    break
    
    # Process test files if we need more rows
    if len(all_tuples) < min_rows:
        test_path = Path('test_files')
        if test_path.exists():
            print("\nProcessing test files...")
            
            # Load labels
            labels_df = pd.read_csv('public_labels.csv')
            labels_dict = dict(zip(labels_df['filename'], labels_df['is_illegal']))
            
            for user_folder in test_path.iterdir():
                if user_folder.is_dir():
                    user_id = user_folder.name
                    print(f"  Processing {user_id}...")
                    
                    for session_file in user_folder.iterdir():
                        if session_file.is_file():
                            session_id = session_file.name
                            
                            # Determine if session is legitimate (0) or illegitimate (1)
                            is_illegal = labels_dict.get(session_id, 0)
                            is_legitimate = 0 if is_illegal == 1 else 1
                            
                            tuples = process_session_file(session_file, user_id, session_id, is_legitimate)
                            all_tuples.extend(tuples)
                            
                            if len(all_tuples) >= min_rows:
                                print(f"    Reached {len(all_tuples)} rows, stopping...")
                                break
                    
                    if len(all_tuples) >= min_rows:
                        break
    
    # Convert to DataFrame
    print(f"\nTotal tuples generated: {len(all_tuples)}")
    
    if len(all_tuples) == 0:
        print("ERROR: No tuples generated!")
        return
    
    df = pd.DataFrame(all_tuples)
    
    # Save to CSV
    df.to_csv(output_file, index=False)
    print(f"\nDataset saved to: {output_file}")
    print(f"Total rows: {len(df)}")
    print(f"\nDataset shape: {df.shape}")
    print(f"\nColumn names:\n{list(df.columns)}")
    print(f"\nFirst few rows:")
    print(df.head())
    print(f"\nDataset statistics:")
    print(df.describe())
    print(f"\nLegitimate vs Illegitimate sessions:")
    print(df['is_legitimate'].value_counts())

if __name__ == "__main__":
    generate_tuples_dataset(output_file='mouse_tuples_dataset.csv', min_rows=5000)
    print("\n✓ Tuples dataset generation complete!")

