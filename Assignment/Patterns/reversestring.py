original_str = "Python"
reversed_str = ""

for i in range(len(original_str) - 1, -1, -1):
    reversed_str += original_str[i]

print(reversed_str)