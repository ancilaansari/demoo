stri=input(("Enter a word:"))
rev=""
n=len(stri)
for i in range(n-1,-1,-1):
    rev+=stri[i]
if(stri==rev):
      print("This is a palindrome")
else:
      print("This is not a palindrome")




# stri =madam

# n=5

# 0 1 2 3 4 
# m a d a m
# n-1  -1 -1   rev= rev+stri[i]

# for i in range(n-1,-1,-1):
     
   
#      4,3,2,1,0

# i=4
# rev=rev+stri[4]  = m
# i=3
# rev=rev+stri[3]  = ma
# i=2
# rev=rev+stri[2]  = mad
# i=1
# rev=rev+stri[1]  = mada
# i=0   
# rev=rev+stri[0]  = madam
# 4    
 
# rev=rev+stri[4]  = m
# 3   rev=rev+stri[3]  = ma
# 2   rev=rev+stri[2]  = mad
# 1   rev=rev+stri[1]  = mada
# 0   rev=rev+stri[0]  = madam




























# s = input("Enter a string: ")

# lst = list(s)    
# lst.reverse()   
# rev = "".join(lst)

# if s == rev:
#     print("It is a palindrome")
# else:
#     print("It is not a palindrome")
