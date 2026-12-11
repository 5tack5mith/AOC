with open("input.txt","r") as file:
    lines = [line.strip() for line in file]
    ans =0
    for line in lines:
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
                ans+=n
                break
    print(ans)