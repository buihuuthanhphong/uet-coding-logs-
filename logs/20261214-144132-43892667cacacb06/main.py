n = int(input())
a= eval(input())
x = int(input())
c ={k:v for k,v in a.items() if v>x}
print(c)