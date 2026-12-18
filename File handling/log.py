with open("log.txt", "r") as file:
    data = file.read()

print("ERROR:", data.count("ERROR"))
print("WARNING:", data.count("WARNING"))
print("FAILED LOGIN:", data.count("FAILED LOGIN"))