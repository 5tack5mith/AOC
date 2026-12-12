def append(micro,a):
    if micro=="0":        
        return a
    return micro+a

def multi(micro,a):
    return str(int(micro)*int(a))

def div(micro,a):
    return str(int(micro)//int(a))

def replace(micro,a,b):
    return str(int(micro.replace(a,b)))   

def octal(micro):
    return str(oct(int(micro)))[2:]

def bksp(micro):
    if (len(micro)==1):
        return str(0)
    return micro[:-1]

def operator(micro,op):                   
    inner = op[1:-1]                      
    if inner=="oct":
        return octal(micro)
    if inner=="bksp":
        return bksp(micro)
    if "->" in inner:
        a,b = inner.split("->")
        return replace(micro,a,b)
    if inner[0]=='*':
        return multi(micro,inner[1:])
    if inner[0]=='/':
        return div(micro,inner[1:])
    return append(micro,inner)

with open("input.txt", "r") as file:
    line = file.read().split()
    ans = 0
    dist = set()
    for op1 in line:
        for op2 in line:
            for op3 in line:
                micro = "0"
                micro=operator(micro,op1)
                micro=operator(micro,op2)
                micro=operator(micro,op3)
                dist.add(int(micro))
    for d in dist:
        ans += d
    print(ans)