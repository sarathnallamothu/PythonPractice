"""
name = "Sarath"
age = 35
height = 5.9
is_learning = True
job_offer = None
verb = 'doesn\'t'
print(name, type(name))
print(age, type(age))
print(height, type(height))
print(is_learning, type(is_learning))
print(job_offer, type(job_offer))
print(f"{name} is {age} years old {verb}")
"""
#sclicing
"""
word = 'python'
print(word[:3])    # 'pyt'   from the start up to (not including) index 3
print(word[-3:])   # 'hon'   last 3 characters
print(word[:-3])   # 'pyt'   everything except the last 3
print(word[-2:])   # 'on'    last 2 characters
print(word[1:40])  # gracefully handles for slicing
#print(word[42])     # error
"""

"""
# Format string
name = 'world'
print(f'Repeated:{f' hello {name}' * 3}')  # break string always first and analyze.
"""

"""
#conditional statement
age = 20
if age >= 20:
    print('adult')

elif age > 15 and age < 20:
    print('teen age')
else:
    print('child')
"""
"""
#while
n = 1
while n < 10:
    print(f'n is {n}')
    n += 1
"""

#for loop
"""
for i in range(5):
    print(i)

for i in range(5, 10):
    print(i)

for i in range(0,10,2):
    print(i)
"""

#Lists
"""
fruits =['apple', 'banana', 'mango']
for fruit in fruits:
    print(fruit)

# To print index or if any operation by using index use enumerate
for i, fruit in enumerate(fruits):
    print(i, fruit)

for i, fruit in enumerate(fruits, start=1):
    print(i, fruit)

for f in fruits[::2]: # index 0,2,4....
    print(f)

for f in fruits[1::2]: # index 1,3,5...
    print(f)

names = ['Asha', 'Ravi']
marks = [90, 75]
for name, mark in zip(names, marks):
    print(name, mark)
"""

"""
#dictionary
data = {'sarath':1, 'aswini':2, 'harsha':3}
for name in data:
    print(name)

for name in data.keys():
    print(name)

for number in data.values():
    print(number)

for name, number in data.items():
    print(name, number)

for i, (name, number) in enumerate(data.items(), start=1):
    print(i,name,number)

#count number of characters in word
text = 'banana'
count = {}
for ch in text:
    count[ch] = count.get(ch, 0) + 1

print(count)
"""

"""
#Exercise 1

marks = 72
if marks >= 90:
    print('A')

elif marks >=75:
    print('B')
elif marks >=60:
    print('C')
else:
    print('Fail')

#even odd program
n = 15
if n%2 == 0:
    print('even')
else:
    print('odd')

text = ""
if not text:
    print('empty')

for i in range(1, 11):
    print(i)
for i in range(2, 21, 2):
    print(f'even number is {i}')

for i in range(10, 0, -1): #third parameter is step value of loop
    print(i)

data = ['apple', 'banana', 'mango']
for index, value in enumerate(data, start=1):
    print(index, value)

for i in range(1,4):
    for j in range(1,4):
        print(i * j, end= ' ')
    print()

#exercise 4 == checks for value: is check whether tow names point to same object in memory

for i in range(1,31):
    div3 = ( i % 3 == 0)
    div5 = (i % 5 == 0)
    if div3 and div5:
        print('FizzBuzz')

    elif div3:
        print('Fizz') 
    elif div5:
        print('Buzz')
    else:
        print(i)
"""
"""
#exercise
marks = {'Asha': 90, 'Ravi': 75, 'Meena': 82, 'Kiran': 60}
for name, mark in marks.items():
    print(name, mark)

filter = {}
for name, mark in marks.items():
    if mark > 75:
        filter[name] = mark
print(filter)

total = 0
for mark in marks.values():
    total +=mark
average = total/marks.__len__()
print('total: ', total, 'average: ', average)

word = 'mississippi'
count = {}
for ch in word:
    count[ch] = count.get(ch, 0) + 1

print(count)
"""
#The rule: the else block runs when the loop finishes normally, without hitting break.
#If break ends the loop, else is skipped.


# ==========================================================
# SYNTAX CHEAT SHEET (for quick revision)
# Rules: end the header line with a colon, indent the body (4 spaces), no { } and no ( ) needed
# ==========================================================

# ---------- if / elif / else ----------
# if condition:
#     statements
# elif other_condition:
#     statements
# else:
#     statements
#
# Operators : and, or, not   (not && || !)
# Compare   : ==  !=  <  >  <=  >=   and chained 15 < age < 20
# Falsy     : False, None, 0, 0.0, "", [], {}, ()  (everything else is True)
# One line  : value = 'adult' if age >= 18 else 'minor'

# ---------- for loop ----------
# for item in sequence:          # list, string, range, dict, ...
#     statements
#
# for i in range(stop):                 # 0 .. stop-1
# for i in range(start, stop):          # start .. stop-1   (stop NOT included)
# for i in range(start, stop, step):    # step can be negative: range(10, 0, -1)
# for i in range(1, 16):                # 1 to 15, both included (stop = 15 + 1)
#
# for i, item in enumerate(items, start=1):     # index and item
# for a, b in zip(list1, list2):                # two lists together
# for key in d:                                 # keys
# for value in d.values():                      # values
# for key, value in d.items():                  # keys and values
# for f in items[::2]:                          # every 2nd item (slice with step)
# for _ in range(3):                            # value not needed

# ---------- while loop ----------
# while condition:
#     statements
#     change_something            # e.g. i += 1, or the loop never ends (Ctrl+C to stop)
#
# No i++ in Python. Use i += 1

# ---------- break, continue, else on loops ----------
# break      -> leave the loop now
# continue   -> skip to the next iteration
# for/while ... else:
#     runs only if the loop ended normally (no break). Skipped on break, return, exception.
#
# for x in items:
#     if x == target:
#         print('found')
#         break
# else:
#     print('not found')

# ---------- other reminders ----------
# Comment : # one line     (// is NOT a comment in Python)
# == compares values, is compares identity (same object)
# Count pattern : count[ch] = count.get(ch, 0) + 1

