import numpy as np

def calculate_brightness(img):

    # test_img = [[100], [50 ,150]]
    # img_array = np.array(test_img)
    # test_bool = np.any((img_array >= 100))
    # print(test_bool)
    
    try:
        img_array = np.array(img)
        if img_array.size == 0:
            return -1
        elif np.any(img_array > 255) or np.any(img_array < 0):
            return -1
        else:
            return img_array.mean()
    except ValueError as e: # inconsistent lengths
        return -1
