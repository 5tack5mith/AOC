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
                if(i1,j1) == (i2,j2):
                    continue
                dx = i2-i1
                dy = j2-j1
                p1 = (i1+dy, j1-dx)
                p2 = (i2+dy, j2-dx)
                if p1 in trees and p2 in trees:
                    ans+=1
                p1 = (i1-dy, j1+dx)
                p2 = (i2-dy, j2+dx)
                if p1 in trees and p2 in trees:
                    ans+=1
    print(ans//8)                        