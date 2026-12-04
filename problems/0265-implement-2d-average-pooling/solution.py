import numpy as np

def avg_pool_2d(input_matrix: list[list[float]], pool_size: int) -> list[list[float]]:
    """
    Perform 2D average pooling on the input matrix.
    
    Args:
        input_matrix: 2D input array of shape (H, W)
        pool_size: Size of the square pooling window
        
    Returns:
        2D array after average pooling of shape (H//pool_size, W//pool_size)
    """
    # Your code here

    input_array = np.array(input_matrix)
    rows, cols = input_array.shape

    num_strides_x, remainder_x = divmod(cols, pool_size)
    num_strides_y, remainder_y = divmod(rows, pool_size)

    pooled_array = np.zeros(shape=(num_strides_y, num_strides_x))
    for j in range(num_strides_x):
        for i in range(num_strides_y):
            pooled_array[i,j] = input_array[
                i*pool_size:(i+1)*pool_size,
                j*pool_size:(j+1)*pool_size].mean()

    return pooled_array