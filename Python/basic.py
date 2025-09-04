# print("Hello, World!") #alt ctrl N for output
# x="mama"
# x="papa"
# print(x)
# y=89849
# print(y)


# #type of variables
# x=10
# print(type(x)) #integer
# x="sdf"
# print(type(x)) #string
# x=10.5
# print(type(x)) #float
# x=True
# print(type(x)) #boolean
# x=[1,2,3]
# print(type(x)) #list
# x={1:"one",2:"two",3:"three"}
# print(type(x)) #dictionary
# x=(1,2,3)
# print(type(x)) #tuple
# x={1,2,3}
# print(type(x)) #set

# #type casting
# x="10"
# print(type(x)) #string
# y=int(x)
# print(type(y)) #integer
# x="10.5"
# print(type(x)) #string
# y=float(x)
# print(type(y)) #float


# x,y,z="heelo","hy","hyy"
# print(x+y+z)

# # Python data types with examples and details

# # Integer
# integer_example = 42
# print(f"Integer: {integer_example}, Type: {type(integer_example)}")

# # Float
# float_example = 3.14159
# print(f"Float: {float_example}, Type: {type(float_example)}")

# # String
# string_example = "Hello, Python!"
# print(f"String: {string_example}, Type: {type(string_example)}")

# # Boolean
# boolean_example = True
# print(f"Boolean: {boolean_example}, Type: {type(boolean_example)}")

# # List
# list_example = [1, 2, 3, 4, 5]
# print(f"List: {list_example}, Type: {type(list_example)}")

# # Tuple
# tuple_example = (1, 2, 3, 4, 5)
# print(f"Tuple: {tuple_example}, Type: {type(tuple_example)}")

# # Dictionary
# dictionary_example = {"name": "Alice", "age": 30}
# print(f"Dictionary: {dictionary_example}, Type: {type(dictionary_example)}")

# # Set
# set_example = {1, 2, 3, 4, 5}
# print(f"Set: {set_example},Type:{type(set_example)}")

# a=int(input("enter number 1"))
# b=input("enter a number 2")
# print("number a is ", a)
# print("number b is ", b)
# print("sum is ",a+b)


# a=int(input("enter number 1"))
# if(a%2==0):
#     print("number is even")
# else: 
#     print("number is odd")

# S = int(input("Enter start of range: "))
# E = int(input("Enter end of range: "))

#     # Check if range is valid
# if S > E:
#      print("Invalid range")

# # Go through each number in range

# for num in range(S, E):
#     if num % 2 == 0:
#             print(f"{num} is even")
#     else:
#             print(f"{num} is odd")


# a=[]

# for x in range(5):
#     num=int(input("enter a number "))
#     a.append(num)
# print(a)
str = "Python"
revstr = ""

for i in str:
    revstr =  revstr +i
    revstr = i + revstr
print(revstr)

# n =[1,2,3,4,5,6,7,8,9,10]
# rev = []
# for i in n:
#     rev= [i] + rev
# print(rev)
str5 = "Apple"
print(str5[::-1])