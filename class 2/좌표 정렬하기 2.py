import sys

N = int(input())  
input = sys.stdin.readline
position_list = []

for _ in range(N):
  x, y = map(int, input().strip().split())
  position_list.append((x,y))

position_list.sort(key = lambda position: (position[1], position[0]))

for x, y in position_list:
  print(x, y)