# Python program to check if the number is an Armstrong number or not
num = int(input("enter a number: "))    
sum  = 0
temp = num
while temp > 0:
   digit = temp % 10
   sum += digit ** 3
   temp //= 10
# If sum is equal to num, then num is an Armstrong number   
if sum == num:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")