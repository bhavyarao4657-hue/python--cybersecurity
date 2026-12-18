try:
    num = 10/2
    print(num)
except ZeroDivisonError:
    print("Error Occurred")
finally:
    print("program completed successfully")