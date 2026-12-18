
import os
import platform
import getpass
import sys

# Display system information
print("SYSTEM INFORMATION")
print("--------------------------")

# Operating System
print("Operating System:", platform.system())

# OS Version
print("OS Version:", platform.version())

# Username
print("Current Username:", getpass.getuser())

# Python Version
print("Python Version:", sys.version)

# Machine Architecture
print("Architecture:", platform.architecture()[0])
