import heapq
class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        dirs = [(1,0), (0,1), (-1,0), (0,-1)]
        
        def valid(x,y):
            return 0 <= x < len(maze) and 0 <= y < len(maze[0]) and maze[x][y] == "."

        search = []
        heapq.heappush(search,[0,entrance[0], entrance[1]])
        maze[entrance[0]][entrance[1]] = "+"

        while search:
            c,x,y = heapq.heappop(search)

            for dx, dy in dirs:
                newx, newy = x + dx, y + dy
                if valid(newx,newy):
                    if newx == 0 or newx == len(maze) - 1 or newy == 0 or newy == len(maze[0]) - 1:
                        return c + 1
                    search.append([c+1, newx, newy])
                    maze[newx][newy] = "+"
        return -1