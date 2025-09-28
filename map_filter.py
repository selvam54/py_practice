numbers =[1,3,4,6,2,3]

addall=map(lambda num : num * num,numbers)
print(list(addall))

#fillter

odd_num=filter(lambda num : num % 2 !=0,numbers)
print(list(odd_num))