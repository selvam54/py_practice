# Write a function to find if a number is prime or not.

def primeornot(num):
    
    if num >1:
        for i in range(2,num):
            if num % i ==0:
                print("not prime")
                break
            else:
                print("this is prime")
    else:
        print("this is not prime")


num = int(input("enter the value : "))

primeornot(num)