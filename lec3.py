# while loops
# while <condition>:
#   <code>
#   <code>
#   ... 

# n=0
# where =input("You're in the Lost Forest. Go left or right? ")
# while where=="right":
#     n=n+1
#     if n>2:
#         print(":(")
#     where=input("You're in the Lost Forest. Go left or right? ")
# print("You got out of the Lost Forest.")

# n=int(input("Enter a non-negative intenger: "))
# while n > 0:
#     print('x')
#     n=n-1

# x=4
# i=1
# factorial=1
# while i<=x:
#     factorial *= i
#     i+=1
# print(f'{x} factorial is {factorial}')


# for LOOPS
# for <variable> in <sequence of value>:
#     <code>
#     ...
for i in range(1,4,1):
    print(i)
for j in range(1,4,2):
    print(j*2)
for me in range(4,0,-1):
    print("$"*me)

mysum=0
start=3
end=5
for i in range(start,end+1):
    print("i=",i)
    mysum += i
print(mysum)
