num = int(input("Enter a number: "))

if num < 2:
    print(num, "is not prime")
else:
    for i in range(2, num):  
        if num % i == 0:
            print(num, "is not prime")
            break
    else:
        print(num, "is prime") 


# num=6
#  i= 2,3,4,5

#      6 % 2 ==0

   
# num=7
#     i= 2,3,4,5,6,7

#         7 % 2 !=0
#         7 % 3 !=0
#         7 % 4 !=0
#         7 % 5 !=0
#         7 % 6 !=0


