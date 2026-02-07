MAX_TURN_ANGLE = 120
MIN_SEGMENT_LEN = 1.0
MAX_ANGLE_VARIANCE = 1000

def rule_check(features):
    reasons = []

    if features["max_angle"] > MAX_TURN_ANGLE:
        reasons.append(f"Sharp turn angle: {features['max_angle']:.1f}°")

    if features["min_seg"] < MIN_SEGMENT_LEN:
        reasons.append(f"Very short segment: {features['min_seg']:.2f}")

    if features["angle_var"] > MAX_ANGLE_VARIANCE:
        reasons.append(f"High curvature variance: {features['angle_var']:.1f}")

    return reasons
