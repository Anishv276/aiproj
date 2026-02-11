import numpy as np

def extract_network_features(input_data, feature_columns):
    vector = [input_data.get(col, 0) for col in feature_columns]
    return np.array(vector).reshape(1, -1)
