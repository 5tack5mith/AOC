from collections import Counter
with open("input.txt", "r") as file:
    s=file.read().strip()
    freq = Counter(s)
    keys = list(freq.keys())
    values = {
        'r':0,
        'o':1,
        'y':2,
        'g':3,
        'b':4,
        'v':5
    }
    curr ='r'
    ans = 0
    while(len(keys)>0):
        if(curr in keys):
            ans+=6*(freq[curr])
            keys.remove(curr)
        else:
            dif = 0
            sel = None
            for k in keys:
                if(values[k]-values[curr])%6>dif:
                    dif = (values[k]-values[curr])%6
                    sel = k
            ans += dif
            curr = sel
            freq[curr]-=1
    print(ans)