a = {10, 20, 30}
b = {30, 40, 50}

print("Set A:", a)
print("Set B:", b)

a.add(60)
print("After add:", a)

a.discard(20)
print("After discard:", a)

print("Union:", a.union(b))
print("Intersection:", a.intersection(b))
print("Difference:", a.difference(b))
print("Symmetric Difference:", a.symmetric_difference(b))

print("Length:", len(a))
print("Maximum:", max(a))
print("Minimum:", min(a))
print("Sum:", sum(a))