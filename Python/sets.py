# Set methods and examples
my_set = {1, 2, 3, 4, 5}
# add()
my_set.add(6)
print(f"Add: {my_set}")
# remove()
my_set.remove(3)
print(f"Remove: {my_set}")
#update()
my_set.update([7, 8, 9])
print(f"Update: {my_set}")
# copy()
new_set = my_set.copy()
print(f"Copy: {new_set}")
# discard()
my_set.discard(10)  # does not raise an error if element is not found
print(f"Discard: {my_set}")
# pop()    //remove random 
popped_element = my_set.pop()
print(f"Pop: {popped_element}, Set after pop: {my_set}")
# union()
another_set = {5, 6, 7}
union_set = my_set.union(another_set)   #also use | operator to join the list eg my_set | another_set
print(f"Union: {union_set}")
# intersection()
intersection_set = my_set.intersection(another_set)      #also use & operator instead of intersection eg my_set & another_set
print(f"Intersection: {intersection_set}")
# difference()
difference_set = my_set.difference(another_set)      #also use - operator instead of difference eg my_set - another_set
print(f"Difference: {difference_set}")
# symmetric_difference()
symmetric_difference_set = my_set.symmetric_difference(another_set)
print(f"Symmetric Difference: {symmetric_difference_set}")  #also use ^ operator instead of symmetric_difference eg my_set ^ another_set
# clear()
my_set.clear()
print(f"Clear: {my_set}")
#delete()
del another_set
print(f"Delete: {my_set}")
