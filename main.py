import os, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.matrix import ScratchMatrix
from src.utils import format_matrix, print_separator
from tests.test_matrix import run_tests

if __name__ == "__main__":
    print_separator("Running Tests")
    run_tests()
    
    print_separator("Workflow Execution")
    m = ScratchMatrix([[1, 2, 3], [4, 5, 6]])
    print("Original:\n", format_matrix(m))
    print("Transpose:\n", format_matrix(m.T))