
# Open the log file
with open("System.log", "r") as file:

    # Read the contents of the file
    data = file.read()

    # Count keyword occurrences
    error_count = data.count("ERROR")
    warning_count = data.count("WARNING")
    failed_count = data.count("FAILED LOGIN")

    # Display the results
    print("Log File Analysis")
    print("----------------------")
    print("ERROR occurrences:", error_count)
    print("WARNING occurrences:", warning_count)
    print("FAILED LOGIN occurrences:", failed_count)
