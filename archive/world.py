from config import terrain_data


class World:
    def __init__(self, terrain_grid):
        if not terrain_grid:
            raise ValueError("terrain_grid must not be empty")

        width = len(terrain_grid[0])
        if width == 0 or any(len(row) != width for row in terrain_grid):
            raise ValueError("terrain_grid must be a non-empty rectangle")

        for row in terrain_grid:
            for terrain in row:
                if terrain not in terrain_data:
                    raise ValueError(f"Unknown terrain: {terrain}")

        self.terrain_grid = [list(row) for row in terrain_grid]
        self.rows = len(terrain_grid)
        self.cols = len(terrain_grid[0])

    def get_terrain(self, row, col):
        return self.terrain_grid[row][col]

    def get_neighbors(self, row, col):
        neighbors = []
        if col > 0:
            neighbors.append((row, col - 1))  # left
        if col < self.cols - 1:
            neighbors.append((row, col + 1))  # right
        if row > 0:
            neighbors.append((row - 1, col))  # up
        if row < self.rows - 1:
            neighbors.append((row + 1, col))  # down
        return neighbors

    def get_owner(self, row, col, factions):
        for faction in factions:
            if (row, col) in faction.territory:
                return faction
        return None
