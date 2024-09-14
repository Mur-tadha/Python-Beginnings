



'''

list1 = ["A", "B", 3, 4, 5]
b = list1.index('B')
print(list1[::2])
print(list1[-2::-1])
list2 = [1, 3.5]
#newlist = list1 + list2
#print(newlist)
#print(type(newlist))
#list1.append(list2)
#print(list1)
#list1.extend(list2)
#print(list1)
#list1 = list1 + list2
#print(list1)
list1 += list2
print(list1)
list1.remove("A")
print(list1)
pop = list1.pop(1)
print(list1)
print(pop)
remove = list1.remove(3.5)
print(remove)

third = list1[2]
print(third)
print(list1[4])
print(list1[-1])
last = len(list1)
last2 = list1[last - 1]
print(last2)
list1[0] = 10
print(list1)
last = len(list1)
list1[last - 1] = 'n'
print(list1)
four = list1.index(4)
list1[four] = 40
print(list1)
list1.append(20)
print(list1)
print(list1[2:])
'''


set1 = {1, 3, 5}
set2 = {1, 'ahmed', 4}

set1.add("7")
print(set1)

set1.remove(3)
set1.discard(5)
print(set1)

length_set1 = len(set1)
print(length_set1)

set3 = {"red", "blue", "green"}
set4 = {"red", "black", "white"}

set5 = set3.union(set4)
print(set5)

set_intract = set3.intersection(set4)
print(set_intract)

print(set4.difference(set3))
print(set3.symmetric_difference(set4))
print(set3.issubset(set4))
print(set3.issuperset(set4))
print(set3.isdisjoint(set4))
