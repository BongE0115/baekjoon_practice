def is_decimal(num):
  if num==1:
    return False
  
  for i in range(2, num):
    if num%i==0:
      return False
  
  return True

N= int(input())
nums=list(map(int, input().split()))
decimal=0

for i in nums:
  if is_decimal(i):
    decimal+=1
    
print(decimal)
    

    