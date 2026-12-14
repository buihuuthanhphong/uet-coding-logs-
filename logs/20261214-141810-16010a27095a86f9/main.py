a= input().split()
x = int(input())
b={a[i]:int(a[i+1])for i in range(0,len(a),2)}
c ={k:v for k,v in b.items() if v>x}
print(c)