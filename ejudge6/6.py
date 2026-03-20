n=int(input())
x=list(map(int,input().split()))
s=0
for i in x:
    if i<0:
        s+=1
if s!=0:
    print("No")
else:
    print("Yes")


