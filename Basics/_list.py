#List methods
# append() -> adds element at the end
# clear() -> clears the whole list
# copy() -> copies the list 
# count() -> returns the count of passed elem
# extend() -> extendes a list with passed iterable
# index() -> returns first occr of passed elem
# insert() -> inserts elem at pos, (pos, elem)
# pop() -> removes and return poped elem at pos
# remove() -> removes the passed value
# reverse() -> reverses the list
# sort() -> sorts the list

mylist = [1,2,3]
mylist.append(1)
print(mylist)

mylist.clear()
print(mylist)

mylist = [2,1,1,2,3,4]
c = mylist.copy()
print(c)

print(c.count(3))

list_one = ['apple', 'banana']
list_two = ['orange', 'pineapple']
list_one.extend(list_two)
print(list_one)

print(c.index(4))

list_one.insert(0,'grape')
print(list_one)

print(list_one.pop(0))

list_one.remove('orange')
print(list_one)


mylist = [1,4,45,8,9,0,22,11,34]
mylist.reverse()
print(mylist)

mylist = [1,4,45,8,9,0,22,11,34]
mylist.sort()
print(mylist)


