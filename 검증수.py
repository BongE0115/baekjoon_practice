num = list(map(int, input().split()))

result = sum(n**2 for n in num) % 10

print(result)