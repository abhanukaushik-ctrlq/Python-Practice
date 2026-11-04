# Matrix Diagonal Traversal (Snake / Diagonal Order)
# This script demonstrates how to traverse a 2D matrix diagonally in a zig-zag (snake) pattern
# without any terminal animations, complete with detailed explanatory comments.

def diagonal_traversal(matrix):
    """
    Traverses a 2D matrix in a diagonal zig-zag pattern.
    
    Logic Explanation:
    1. A matrix with 'r' rows and 'c' columns has total (r + c - 1) diagonals.
    2. For each diagonal index 'd' from 0 to (r + c - 2):
       - We determine the starting row and column for that diagonal.
       - We walk along the diagonal by incrementing the row and decrementing the column (moving down-left).
       - Since diagonal traversal alternates direction (up-right then down-left, snake-like),
         we reverse the collected elements for even-indexed diagonals.
    """
    # Handle edge case for empty matrix
    if not matrix or not matrix[0]:
        return []
    
    rows = len(matrix)
    cols = len(matrix[0])
    result = []
    
    # Total number of diagonals in an r x c matrix is rows + cols - 1
    for d in range(rows + cols - 1):
        diagonal_elements = []
        
        # Determine the starting row and column index for the current diagonal 'd'
        # If d < cols, we start at row 0, col d. Otherwise, we start at row (d - cols + 1), col (cols - 1).
        row = 0 if d < cols else d - cols + 1
        col = d if d < cols else cols - 1
        
        # Traverse along the diagonal (moving down and left: row++, col--)
        while row < rows and col >= 0:
            diagonal_elements.append(matrix[row][col])
            row += 1
            col -= 1
            
        # Zig-Zag / Snake Direction Control:
        # Even diagonals (0, 2, 4...) move upwards-right, so we reverse the elements.
        # Odd diagonals (1, 3, 5...) move downwards-left, so we keep them as is.
        if d % 2 == 0:
            result.extend(diagonal_elements[::-1])
        else:
            result.extend(diagonal_elements)
            
    return result

# --- Example Usage ---
if __name__ == "__main__":
    # Define a sample 3x4 matrix
    matrix = [
        [1,  2,  3,  4],
        [5,  6,  7,  8],
        [9, 10, 11, 12]
    ]
    
    print("Original Matrix:")
    for r in matrix:
        print(r)
        
    # Perform diagonal traversal
    traversed_output = diagonal_traversal(matrix)
    
    print("\nDiagonal Traversal Result:")
    print(traversed_output)
