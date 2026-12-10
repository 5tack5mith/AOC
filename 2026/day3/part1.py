with open("input.txt", "r") as file:
    grid = [list(line.strip()) for line in file]
    ans =0
    for i in range(len(grid)-1):
        for j in range(len(grid[i])-1):
            if grid [i][j] == '#':
                for k in range(1,len(grid)-max(i,j)):
                    if(grid[i][j+k] == '#' and grid[i+k][j] == '#' and grid[i+k][j+k] == '#'):
                        ans+=1
    print(ans)