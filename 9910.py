a, b = map(int, input().split())
if a>b: a,b=b,a
if a<0: a+=1
print((b-a)//2)