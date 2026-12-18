
import os

# Get filename from the user
filename = input("Enter the filename: ")

# Check whether the file exists
if os.path.exists(filename):

    print("\nFile exists.")

    # Check read permission
    if os.access(filename, os.R_OK):
        print("Read Permission: Available")
    else:
        print("Read Permission: Not Available")

    # Check write permission
    if os.access(filename, os.W_OK):
        print("Write Permission: Available")
    else:
        print("Write Permission: Not Available")

    # Check execute permission
    if os.access(filename, os.X_OK):
        print("Execute Permission: Available")
    else:
        print("Execute Permission: Not Available")

else:
    print("File does not exist.")
