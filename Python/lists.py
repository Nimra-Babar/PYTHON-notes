# list are mutable we can change them

# List methods and examples
my_list = [1, 4, 2, 3, 5]

# append()
my_list.append(6)
print(f"Append: {my_list}")

# insert()
my_list.insert(2, 7)   #particular index me add krna hota hy
print(f"Insert: {my_list}")

# remove()
my_list.remove(7)
print(f"Remove: {my_list}")   #remove 1st occurence 

# pop()
my_list.pop(2)
print(f"Pop: {my_list}")

# sort()
my_list.sort()
print(f"Sort: {my_list}")

# sort()
my_list.sort(reverse=True)
print(f"Sort: {my_list}")

# reverse()
my_list.reverse()
print(f"Reverse: {my_list}")  

# index()
print(f"Index of 4: {my_list.index(4)}")

# count()
print(f"Count of 1: {my_list.count(1)}")

# len()
print(f"Length of the list: {len(my_list)}")

# clear()
my_list.clear()
print(f"Clear: {my_list}")


# pracitce Questions

# list=[]
# list.append(input("enter your name"))
# list.append(input("enter your name"))
# print(list)

list1=[1,3,2]
list2=[1,2,1]
copyList1=list1.copy()
copyList2=list2.copy()
copyList1.reverse()
copyList2.reverse()
print(copyList1==list1)
print(copyList2==list2)

tuple1=("A","b","c","d","A","A","A")
print(tuple1.count("A"))
list=list(tuple1)
print(type(list))
print(list.sort())
print(list)
