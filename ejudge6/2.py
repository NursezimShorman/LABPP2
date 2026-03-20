n=int(input())
x=list(map(int,input().split()))
summ=0
for i in x:
    if i%2==0:
        summ+=1
print(summ)