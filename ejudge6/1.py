n=int(input())
x=list(map(int,input().split()))
summ=0
for i in x:
    summ+=i**2
print(summ)