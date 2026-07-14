import numpy as np
from src.matrix import ScratchMatrix

def run_tests():
    a, b = [[1, 2], [3, 4]], [[5, 6], [7, 8]]
    # Custom operations vs NumPy Verification
    assert np.array_equal((ScratchMatrix(a) + ScratchMatrix(b)).data, np.array(a) + np.array(b))
    assert np.array_equal((ScratchMatrix(a) @ ScratchMatrix(b)).data, np.array(a) @ np.array(b))
    print("✅ All Tests Passed Successfully!")