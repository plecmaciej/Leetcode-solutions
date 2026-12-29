class Solution:
    def zigzagTraversal(self, grid: List[List[int]]) -> List[int]:
        wynik = []
        extend = wynik.extend
        start = -1 - (len(grid[0]) % 2)
        
        for i in range(0, len(grid), 2):
            extend(grid[i][::2])
            if i + 1 < len(grid):
                extend(grid[i + 1][start::-2])
        
        return wynik