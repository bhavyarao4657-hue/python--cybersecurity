import addition

result = addition.add(10, 20)

print("Sum:", result)

from mypackage.add import addition
from mypackage.subtract import subtraction

print(addition(20, 10))
print(subtraction(20, 10))