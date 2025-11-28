L = int(input())
sentence = input()

r = 31
M=1234567891
result = 0

for i in range(L):
  num = ord(sentence[i]) - 96
  result += num * (r ** i)
  
print(result % M)