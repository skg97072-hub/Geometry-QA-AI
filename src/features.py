import numpy as np

def segment_lengths(coords):
    return [
        np.hypot(coords[i+1][0] - coords[i][0],
                 coords[i+1][1] - coords[i][1])
        for i in range(len(coords) - 1)
    ]

def angle_between(v1, v2):
    dot = np.dot(v1, v2)
    mag = np.linalg.norm(v1) * np.linalg.norm(v2)
    return np.degrees(np.arccos(dot / mag))

def turn_angles(coords):
    angles = []
    for i in range(1, len(coords) - 1):
        v1 = np.array(coords[i]) - np.array(coords[i-1])
        v2 = np.array(coords[i+1]) - np.array(coords[i])
        angles.append(angle_between(v1, v2))
    return angles

def extract_features(geometry):
    coords = list(geometry.coords)
    lengths = segment_lengths(coords)
    angles = turn_angles(coords)

    return {
        "min_seg": min(lengths),
        "mean_seg": np.mean(lengths),
        "max_seg": max(lengths),
        "max_angle": max(angles) if angles else 0,
        "angle_var": np.var(angles) if angles else 0,
        "coords": coords
    }
