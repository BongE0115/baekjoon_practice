import sys

N = int(input())

num_set = set()
for _ in range(N):
  num_set.add(int(sys.stdin.readline().strip()))
  
num_list = list(num_set)
num_list.sort()

for num in num_list:
  print(num)