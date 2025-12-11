s1 = input()
s2 = input()
s3 = input()

next_num = 0

if s1.isdigit():
  next_num += int(s1) + 3
elif s2.isdigit():
  next_num += int(s2) + 2
elif s3.isdigit():
  next_num += int(s3) + 1
  
if next_num % 15 == 0:
  print("FizzBuzz")
elif next_num % 3 == 0:
  print("Fizz")
elif next_num % 5 == 0:
  print("Buzz")
else:
  print(next_num)