def normalize(x):
    return x % 360

def get_angular_distance(a, b):
    # Shortest distance between two angles on circle
    diff = abs(a - b)
    if diff > 180:
        diff = 360 - diff
    return diff
