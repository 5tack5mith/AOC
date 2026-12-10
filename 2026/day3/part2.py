with open("input.txt", "r") as file:
    grid = [list(line.strip()) for line in file]
    ans =0
    for i in range(len(grid)-1):
        for j in range(len(grid[i])-1):
            if grid [i][j] == '#':
                for k in range(-(j+1),j+1):
                    for l in range(i+1,len(grid)):
                        if(grid[i+abs(k)][j+l] == '#' and grid[i+l][j-abs(k)] == '#' and grid[i+l+abs(k)][j-abs(k)+l] == '#'):
                            ans+=1
