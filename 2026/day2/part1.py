with open("input.txt", "r") as file:
    s = file.read().strip()
    i =0
    waypoints = {
        'r':0,
        'o':1,
        'y':2,
        'g':3,
        'b':4,
        'v':5
    }
    pw={v:k for k,v in waypoints.items()}
    n = len(s)
    c=0
    curr ='r'
    dist = 0
    while(c<n):
        dif = (waypoints[s[c]]-waypoints[curr])%6
        if dif==0:
            dif=6
        dist+=dif
        curr = s[c]
        c+=1
    print(dist)