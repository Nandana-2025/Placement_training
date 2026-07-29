u=int(input("Enter a number: "))
if u%3==0 and u%5==0:
    print("FizzBuzz")
elif u%5==0:
    print("Buzz")
elif  u%5==0:
    print("Fizz")
else:
    print(u)          