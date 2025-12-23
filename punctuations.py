

import string

n = input("Enter the String: ")
res = ""

for i in n:
    if i not in string.punctuation:
        res += i

print("The string without punctuation:", res)


