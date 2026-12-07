# !code: 200, !difficulty: medium, !from: https://leetcode.com/problems/number-of-islands, https://neetcode.io/problems/count-number-of-islands

'''Problem:
Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.
An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically.
You may assume all four edges of the grid are all surrounded by water.

Constraints:
- m == grid.length
- n == grid[i].length
- 1 <= m, n <= 300
- grid[i][j] is '0' or '1'

Input: grid = [
    ["1","1","1","1","0"],
    ["1","1","0","1","0"],
    ["1","1","0","0","0"],
    ["0","0","0","0","0"]
]
Output: 1

Input: grid = [
    ["1","1","0","0","0"],
    ["1","1","0","0","0"],
    ["0","0","1","0","0"],
    ["0","0","0","1","1"]
]
Output: 3
'''

# solution one using dfs
# Complexity:
# O(m * n) time - where m is the number of rows and n is the number of columns
# O(m * n) space - where m is the number of rows and n is the number of columns
class Solution:
    def numIslands(self, grid):
        self.rows, self.cols = len(grid), len(grid[0])
        self.dirs = [(0, 1), (-1, 0), (0, -1), (1, 0)]

        num_islands = 0
        for row in range(self.rows):
            for col in range(self.cols):
                # every time we find a cell with a value of '1',
                # we increment the number of islands, because
                # we have found a new island
                if grid[row][col] == '1':
                    self.visitIsland(grid, row, col)
                    num_islands += 1

        return num_islands

    def visitIsland(self, grid, row, col):
        # check if the current row and column are within the bounds of the grid
        if row < 0 or row >= self.rows or col < 0 or col >= self.cols:
            return

        # check if the current cell is water or has already been visited
        if grid[row][col] == '0':
            return

        # mark the current cell as visited
        grid[row][col] = '0'

        # visit the neighbors of the current cell using dfs
        for dr, dc in self.dirs:
            self.visitIsland(grid, row + dr, col + dc)

# solution two using bfs
# Complexity:
# O(m * n) time - where m is the number of rows and n is the number of columns
# O(m * n) space - where m is the number of rows and n is the number of columns
from collections import deque

class Solution:
    def numIslands(self, grid):
        self.rows, self.cols = len(grid), len(grid[0])
        self.dirs = [(0, 1), (-1, 0), (0, -1), (1, 0)]

        num_islands = 0
        for row in range(self.rows):
            for col in range(self.cols):
                # every time we find a cell with a value of '1',
                # we increment the number of islands, because
                # we have found a new island
                if grid[row][col] == '1':
                    self.visitIsland(grid, row, col)
                    num_islands += 1

        return num_islands

    def visitIsland(self, grid, row, col):
        q = deque([(row, col)])

        # bfs starting from the current cell
        while q:
            level_size = len(q)
            for _ in range(level_size):
                current_row, current_col = q.popleft()

                # check if the current row and column are within the bounds of the grid
                if current_row < 0 or current_row >= self.rows or current_col < 0 or current_col >= self.cols:
                    continue

                # check if the current cell is water or has already been visited
                if grid[current_row][current_col] == '0':
                    continue

                # mark the current cell as visited
                grid[current_row][current_col] = '0'

                # visit the neighbors of the current cell
                for dr, dc in self.dirs:
                    neighbor_row, neighbor_col = current_row + dr, current_col + dc
                    q.append((neighbor_row, neighbor_col))
