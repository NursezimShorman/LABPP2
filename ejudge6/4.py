n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

summ = 0
for i in range(n):
    summ += a[i] * b[i]

print(summ)

