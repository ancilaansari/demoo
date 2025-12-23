s = input("Enter a string: ")

vowels = "aeiouAEIOU"
vowel_list = []

for i in s:
    if i in vowels:
        vowel_list.append(i)

print("Vowels:", vowel_list)
print("Length of vowels:", len(vowel_list))






















# n=input("Enter a string: ")
# count=0
# vowels="a","e","i","o","u","A","E","I","O","U" 
# for i in n:
#     if i in vowels:
#         count+=1
# print("Length of vowels:", count)