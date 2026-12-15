a = input()
b = input()
c = input()

def fb(n):
    if n % 3 == 0 and n % 5 == 0:
        print('FizzBuzz')
    elif n % 3 == 0:
        print('Fizz')
    elif n % 5 == 0:
        print('Buzz')
    else:
        print(n)

if a.isdigit():
    fb(int(a) + 3)
elif b.isdigit():
    fb(int(b) + 2)
elif c.isdigit():
    fb(int(c) + 1)
