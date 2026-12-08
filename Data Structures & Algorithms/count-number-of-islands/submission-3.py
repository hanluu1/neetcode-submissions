class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid) 
        cols = len(grid[0])

        def neighbors(x, y):
            nbs = []
            for nb in ((x + 1, y), (x-1,y), (x, y + 1), (x, y - 1)):
                #if neighbor is not in grid (neighbor out of range)
                if nb[0] < 0 or nb[0] >= rows or nb[1] < 0 or nb[1] >= cols:
                    continue
                #skip nb if it is water
                if grid[nb[0]][nb[1]] == "0":
                    continue
                nbs.append(nb)
            return nbs

        visited = set()
        ans = 0

        for pos_x in range(rows):
            for pos_y in range(cols):
                if grid[pos_x][pos_y] == "0" or (pos_x, pos_y) in visited:
                    continue
                
                ans += 1
                q = deque([(pos_x, pos_y)])
                
                while q:
                    x, y = q.popleft()
                    if (x,y) in visited:
                        continue
                    visited.add((x, y))
                    nbs = neighbors(x, y)
                
                    for nb in nbs:
                       
                        q.append(nb)
          
        return ans

            

