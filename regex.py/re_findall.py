import re

text = "My marks are 80, 90 and 95"

result = re.findall(r'\d+', text)

print(result)