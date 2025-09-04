# #calling a function
# def my_function():
#     print("Hello from a function")

# my_function()

# #arguments
# def my_function(fname):
#     print(fname + " Refsnes")

# my_function("Emil")
# my_function("Tobias")
# my_function("Linus")

# #keyword arguments
# def my_function(child3, child2, child1):
#     print("The youngest child is " + child1)
# my_function(child1 = "Emil", child2 = "Tobias", child3 = "Linus")

# #arbitrary arguments
# def my_function(*kids):
#     print("The youngest child is " + kids[2])
# my_function("Emil", "Tobias", "Linus")

# #arbitrary keyword arguments
# def my_function(**kid):
#     print("His last name is " + kid["lname"])
# my_function(fname = "Tobias", lname = "Refsnes")


def sum(a,b):
    return a+b

print(sum(10,20))

def avg(a,b,c):
    print((a+b+c)/3) 

avg(10,20,30)


cities=["karachi","islambad","lahore","pindi"]
favrote=["roman","rome","rome"]

def length(list):
    print(len(list))

length(cities)
length(favrote)

def value(values):
    for i in values:
        print(i,end=" ")

value(cities)
value(favrote)
print()


def factorial(n):
 fac=1
 for i in range(1,n+1):
    fac*=i
    print(fac)

factorial(6)

def even_odd(n):
   if(n%2==0):
      print("even")
   else:
      print("odd")

even_odd(7)

#recursion

def show(n):
   if n==0:
      return 
   else:
      print(n,end="   ")
      show(n-1)

show(5)

print()
def fact(n):
   if n==0:
      return 1
   else:
      return n*fact(n-1)
   
y=fact(5)
print(y)


def cal_sum(n):
   if n==0:
      return 0
   return cal_sum(n-1)+n
sum=cal_sum(5)
print(sum)

def print_list(list,idx=0):
   if idx==len(list):
      return
   print(list[idx])
   print_list(list,idx+1)