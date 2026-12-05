import numpy as np

def calculate_contrast(img) -> int:
    """
    Calculate the contrast of a grayscale image.
    Args:
        img (numpy.ndarray): 2D array representing a grayscale image with pixel values between 0 and 255.
    """
    # Your code here
    max_pixel = img.max()
    min_pixel = img.min()
    max_diff = max_pixel - min_pixel
    return max_diff