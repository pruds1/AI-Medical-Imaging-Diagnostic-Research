def patch(seed: int, size: int = 8):
    """Deterministic grayscale patch in 0..1. Not an image of a person."""
    grid = []
    state = seed % 9973
    for _ in range(size):
        row = []
        for _ in range(size):
            state = (state * 17 + 13) % 9973
            row.append(state / 9973)
        grid.append(row)
    return grid
