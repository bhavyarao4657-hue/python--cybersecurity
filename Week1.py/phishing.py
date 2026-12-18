
# Get email content from the user
email = input("Enter email content: ")

# Convert email content into lowercase
email = email.lower()

# List of common phishing keywords
phishing_keywords = [
    "urgent",
    "verify account",
    "click here",
    "password",
    "suspended account",
    "winner",
    "free prize",
    "act now"
]

# Variable to count suspicious keywords
count = 0

print("\nPhishing Email Detection")
print("-------------------------")

# Check each keyword
for keyword in phishing_keywords:
    if keyword in email:
        print("Suspicious keyword found:", keyword)
        count += 1

# Display final result
if count > 0:
    print("\nWarning: This email may be a phishing attempt!")
    print("Total suspicious keywords:", count)
else:
    print("\nNo common phishing keywords detected.")
    print("Email appears less suspicious based on this basic check.")
