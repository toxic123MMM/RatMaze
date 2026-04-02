def maze_paths(i, j, n, m, path):
    if i == n - 1 and j == m - 1:
        print(path)
        return
    if j < m - 1:
        maze_paths(i, j + 1, n, m, path + "r")
    
    if i < n - 1:
        maze_paths(i + 1, j, n, m, path + "d")

n = int(input("Enter number of rows: "))
m = int(input("Enter number of columns: "))

maze_paths(0, 0, n, m, "")