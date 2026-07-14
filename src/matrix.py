class ScratchMatrix:
    def __init__(self, data: list):
        self.data = data
        self.rows, self.cols = len(data), len(data[0]) if data else 0

    def __add__(self, other):
        if (self.rows, self.cols) != (other.rows, other.cols):
            raise ValueError("Dimensions mismatch!")
        return ScratchMatrix([[self.data[r][c] + other.data[r][c] for c in range(self.cols)] for r in range(self.rows)])

    def __matmul__(self, other):
        if self.cols != other.rows:
            raise ValueError("Multiplication impossible!")
        return ScratchMatrix([[sum(self.data[r][k] * other.data[k][c] for k in range(self.cols)) for c in range(other.cols)] for r in range(self.rows)])

    @property
    def T(self):
        return ScratchMatrix([[self.data[r][c] for r in range(self.rows)] for c in range(self.cols)])