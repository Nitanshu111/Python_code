# ----------1---------
n = int(input("enter no. : "))

try:
   a = 100/n

except:
   if n==0:
    print("Not divided by zero")

   elif n=='abc':
    print("Only no. are accepted")


# ------2----------
# age = int(input("enter age: "))

# try:
#   if age<=18:
#     print("Not valid to vote")

# except:
#     if age>=18:
#       print("Valid to vote")

# print("Thank you")