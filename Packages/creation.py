creation//
    __init__.py
    add.py
    subtract.py
main.py

def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

from mypackage.add import addition
from mypackage.subtract import subtraction

print(addition(20, 10))
print(subtraction(20, 10))