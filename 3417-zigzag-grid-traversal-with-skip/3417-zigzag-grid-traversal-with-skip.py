class Solution:
    def zigzagTraversal(self, grid: List[List[int]]) -> List[int]:
        wynik = []
        extend = wynik.extend
        even_row = len(grid[0]) % 2
        for i in range(len(grid)):
            if i % 2 == 0:
                extend(grid[i][::2])
            else:
                extend(grid[i][-1-even_row::-2])
        
        return wynik