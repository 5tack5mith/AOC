with open("input.txt","r") as file:
    line = "".join(file.read().splitlines())
    ans =0
    N = len(line)
    for n in range(1,N+1):
        bucket = [[] for _ in range(n)]
        for i in range(N):
            if line[i] != '?':
                bucket[i%n].append(line[i])
        flag = True
        for b in bucket:
            if(len(set(b))>1):
                flag = False
                break
        if flag:
            print(n)
            break