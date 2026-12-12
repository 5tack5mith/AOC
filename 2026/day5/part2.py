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
    visited = {0}
    stack = [0]
    while(stack):
        micro = stack.pop()
        for op in line:
            x = int(operator(str(micro),op))
            if x<=9999 and x not in visited:
                stack.append(x)
                visited.add(x)
    print(sum(visited))