A = int(input())
B = int(input())
C = int(input())
result = A*B*C
count = [0]*10
for i in str(result):
  count[int(i)] += 1
for j in count:
  print(j)