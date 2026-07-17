
n=input("Enter the String:")
punc = "!()-[]{};:'\"\\,<>./?@#$%^&*_~"
res = ""

for ele in n:
    if ele not in punc:
        res += ele
print("The string without punctuation:",res)


