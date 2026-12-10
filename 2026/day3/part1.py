with open("input.txt", "r") as file:
    grid = [list(line.strip()) for line in file]
    trees = set()
    ans =0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid [i][j] == '#':
                trees.add((i, j))
    for (i1, j1) in trees:
        for (i2, j2) in trees:
            if(i1==i2 and j1<j2):
                k = j2-j1
                if ((i1+k,j1) in trees and(i2+k,j2) in trees):
                    ans+=1
    print(ans)