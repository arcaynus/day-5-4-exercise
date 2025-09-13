#Write your code below this row 👇

for num in range(1, 101):
  if num % 3 == 0 and num % 5 == 0:
    print("FizzBuzz\n")
  elif num % 5 == 0:
    print("Buzz\n")
  elif num % 3 == 0:
    print("Fizz\n")
  else:
    print(str(num) +"\n")