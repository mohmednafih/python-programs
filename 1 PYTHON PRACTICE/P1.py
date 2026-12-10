#1.print all prime numbers between 1 and N
#sample input 20
#output 2 3 5 7 11 13 17 19

# n=int(input("enter a number:"))
# for i in range(1,n+1):
#     prime=0
#     if i<2:
#         continue
#     for j in range(2,i):
#         if i%j==0:
#             prime=1
#             break
#     if prime==0:
#         print(i,end=' ')

#2.find the factorial of a number using a for loop
#input 5 output 120

# n=int(input("enter a number:"))
# fact=1
# for i in range(1,n+1):
#     fact*=i
# print(fact)

#3.print the multiplication table of a number
#input 7

# n=int(input("enter a number:"))
# for i in range(1,11):
#     result=i*n
#     print(i,'*',n,'=',result)

#4.find the sum of all even numbers between two given numbers
#input 10 20 output 90

# n1=int(input("enter a number:"))
# n2=int(input("enter a number:"))
# sum=0
# for i in range(n1,n2+1):
#     if i%2==0:
#         sum+=i
# print(sum)

#5.count how many prime numbers are present between 1 and n

# n=int(input("enter a number:"))
# count=0
# for i in range(1,n+1):
#     prime=0
#     if i<2:
#         continue
#     for j in range(2,i):
#         if i%j==0:
#             prime=1
#             break
#     if prime==0:
#         count+=1
# print(count)

#6.find the reverse of a number using while
#input 12345 output 54321

# n=int(input("enter a number:"))
# rev=0
# while n!=0:
#     digit=n%10
#     rev=(rev*10)+digit
#     n//=10
# print(rev)

#7.check whether a number is a palindrome
#input 121 output palindrome

# n=int(input("enter a number:"))
# rev=0
# temp=n
# while n!=0:
#     digit=n%10
#     rev=(rev*10)+digit
#     n//=10
# if temp==rev:
#     print("palindrome")
# else:
#     print("not palindrome")

#8.find the sum of odd digit in a number
#input 58391 output 17

# n=int(input("enter a number:"))
# sum=0
# while n>0:
#     digit=n%10
#     if digit%2==1:
#         sum+=digit
#     n//=10
# print(sum)

#9.find the largest digits in a number
#input 294816 output 9

# n=int(input("enter a number:"))
# lst=[]
# while n>0:
#     digit=n%10
#     if digit not in lst:
#         lst.append(digit)
#     n//=10
# print(max(lst))

#10. count how many digits are divisible  by3
#input 123456789 output 3

# n=int(input("enter a number:"))
# count=0
# while n>0:
#     digit=n%10
#     if digit%3==0:
#         count+=1
#     n//=10
# print(count)


#11.count vowels and consonents in a string

# string='luminar technolab'
# vowels='aeiouAEIOU'
# lst=[i for i in string if i in vowels]
# lst1=[i for i in string if i not in vowels]
# print(len(lst))
# print(len(lst1))


#12.remove duplicates characters while maintaining order
#input programming output program

# string='programming'
# data=''
# for i in string:
#     if i not in data:
#         data+=i
# print(data)

#13.print characters at odd index positions
num=int(input("enter a number:"))