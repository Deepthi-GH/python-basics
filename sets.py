# creating an empty set
empty_set = set()

# creating a set with elements
fruits = {'apple','banana','grapes','apple'}
print(fruits)

s = {1,2}
s.add(3)
s.add('alice')
s.remove(2)
print(s)

s1 = {1,2,3}
s2 = {3,4,5}
union_set = s1.union(s2)
intersection_set = s1.intersection(s2)
difference_set = s1.difference(s2)
symmetric_difference_set = s1.symmetric_difference(s2)
print(union_set)
print(intersection_set)
print(difference_set)
print(symmetric_difference_set)
print(2 in s1)
print(len(s2))
print(s1.clear()) # removes all elements.
new_set = fruits.copy()
print(new_set)