N = int(input())
result = 0
for i in range(1,N):
  decompose_sum = i + sum(map(int, str(i)))
  
  if decompose_sum == N:
    result = i
    break
print(result)