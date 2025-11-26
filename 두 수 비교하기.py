A, B = map(int, input().split())

def compare_numbers(num1, num2):
    if num1 > num2:
        return print(">")
    elif num1 < num2:
        return print("<")
    else:
        return print("==")
      
if A>=-10000 and B<=10000:
    compare_numbers(A, B)