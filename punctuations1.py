
n=input("Enter the String:")
punc = "!()-[]{};:'\"\\,<>./?@#$%^&*_~"
res = ""

for ele in n:
    if ele not in punc:
        res += ele
print("The string without punctuation:",res)


# n=anci@$%^

# ele=a
# re=res+ele  =" "+a=a
# ele=n
# res=res+ele  =a+n=anci

