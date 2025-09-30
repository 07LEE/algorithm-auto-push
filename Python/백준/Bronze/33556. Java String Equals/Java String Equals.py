a = input()
b = input()
print('NullPointerException') if a == 'null' else print('true') if a == b else print('false')
print('NullPointerException') if a == 'null' else print('true') if a.upper() == b.upper() and b != 'null' else print('false')