# Variables
n = 0
print('n = ', n)
n = "abc"
print('n = ', n)

name = 'Tarnished'
print('Hello, ' + name + '!')

# Datatypes
text = 'Apple'
number = 10
decimal = 9.9
has_money = False
has_brain = True
tuples_coords = (2.5,1.5)
list_names = ['Dude', 'Bro', 'Effort']
print(list_names)
set_unique = {1,2,3,4,4,5,2}
print(set_unique)
dict_users = {'Bob' : 1, 'Tom' : 2}
print(dict_users)

# Type annotations
age: int = 10
first_name: str = 'FName'
is_voter: bool = False
print(age, first_name, is_voter)

# FStrings
print(f'Name: {name}, Age: {age}, IsVoter: {is_voter}')

# Functions
def adder(a, b):
    return a + b

print(adder(10.2, 2))

# Loops
for x in range(3):
    print(x)

names: list[str] = ['Tillu', 'Arya', 'Lucky', 'Racer']
print(*names)

i: int = 0
while i < 3:
    print(i)
    i+= 1

# If statements
n = 1
m = 2
if n > 0 and m == 2:
    print("YES")
else:
    print("NO")
    
