import math

N = int(input())
factorial = math.factorial(N)
count = 0

N_list = list(str(factorial))
for i in range(len(N_list)-1,-1,-1):
  if N_list[i] == '0':
    count += 1
  else:
    break

print(count)