from .matrix import ScratchMatrix

def format_matrix(matrix: ScratchMatrix) -> str:
    return "\n".join(f"[ {'  '.join(map(str, row))} ]" for row in matrix.data)

def print_separator(title: str):
    print(f"\n{'=' * 10} {title.upper()} {'=' * 10}")