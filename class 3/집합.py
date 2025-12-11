import sys

M = int(input())
S = set()

input = sys.stdin.readline

for _ in range(M):
  command = input().split()
  if len(command) == 1:
    if command[0] == "all":
      S = set([i for i in range(1,21)])
    elif command[0] == "empty":
      S = set()
  else:
    operator = command[0]
    num = int(command[1])
    
    if operator == "add":
      S.add(num)
    elif operator == "remove":
      S.discard(num)
    elif operator == "check":
      if num in S:
        print(1)
      else:
        print(0)
    elif operator == "toggle":
      if num in S:
        S.discard(num)
      else:
        S.add(num)
    