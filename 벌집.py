N = int(input())
beehive = 1
count = 1

while N > beehive:
  beehive += 6 * count
  count += 1
  
print(count)