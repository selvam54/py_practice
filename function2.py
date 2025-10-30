# Write a function to check whether a string is a palindrome or not.

def polindrome(string):
    
    print("you entered string : " + string)
    reversedstring = string[::-1]
    print("reversed string : " + reversedstring)
    
    if string == reversedstring:
        print("this is polindrome ")
        
str=polindrome
polindrome(input("enter the string : "))