#min and max
num = [ 4, 6, 2 ,8, 11,]
print(min(num))
print(max(num))
#each element multiplied by 2
new_num=[] 
n=1
for i in range(len(num)):
     n=(num[i])*2         # num2 = [i**2 for i in num]  # print(num2)                       
     new_num.append(n)
print(new_num)

#no of times a appears
letters = ["a", "b", "a", "c", "a", "d"]
print( "no. of occurences of 'a':",letters.count("a"))

#marks greater than 50
marks = [45, 67, 89, 32, 76]
new_marks=[]
for i in range(len(marks)):
     if(marks[i]>50):
          new_marks.append(marks[i])
print(new_marks)        

#whether all no.s are +ve or not
nums = [3, 7, 1, -9]
for i in range(len(nums)):
     if(nums[i]>0):
          print("true")
     else:
          print("false")     

#string to list
str=input("enter string:")
list= str.split()
print(list)

#print only names starting with h
names=["sally","holly","harry","percy","hermes","anabeth"]
new=[]
for name in names:
     if(name[0]=="h"):
         new.append(name)
print(new)   

#remove duplicates
digits = [1, 2, 2, 3, 4, 4, 5]
new_digits = []
for i in digits:
     if i not in new_digits:
          new_digits.append(i)
print(new_digits)

#reverse a list
rev = [10, 20, 30, 40]
rev=rev[::-1]
print(rev)

#second largest
nice= [5, 1, 9, 3, 7]
nice.sort()
for i in nice:
      print("the second largets no. is:", nice[1])
      break
    


