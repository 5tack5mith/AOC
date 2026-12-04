with open("input.txt", "r") as file:
    s = file.read().strip()
    i =0
    waypoints = "roygbv"
    n = len(s)
    c=0
    dist = 0
    while(c<n):
        if(s[c]==waypoints[i]):
            dist+=6
        else:
            while(s[c]!=waypoints[i]):
                dist+=1
                i+=1 
                if(i==6):
                    i=0
        c+=1
    print(dist)