
# Get input from the user
user_input = input("Enter your input: ")

# Convert input into uppercase
data = user_input.upper()

# Check for suspicious patterns
if ("SELECT" in data or
    "DROP" in data or
    "DELETE" in data or
    "INSERT" in data or
    "UPDATE" in data or
    "--" in data):

    print("Warning: Suspicious input detected!")
    print("Input may contain potentially malicious patterns.")

else:
    print("Input is safe.")
    print("No suspicious patterns detected.")
