import sys

N = int(input())

position_list = []
for _ in range(N):
  x, y = map(int, sys.stdin.readline().strip().split())
  position_list.append((x, y))
  
position_list.sort()

for x, y in position_list:
  print(x, y)