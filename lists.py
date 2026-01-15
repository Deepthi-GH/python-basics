# l =[1,2,3,4,5,"alice"]
# res = l[0:2]
# res = l[:4]
# res = l[:]
# res = l[-1]
# print(res)

# l[1] = 20
# print(l)
# l =[1,2,3,4,5,"alice"]
# l.append("bob")
# l.insert(2,20)
# print(l)

# l1 =[1,2,3,4]
# l2 = [5,6,7,8]
# combined_list = l1 + l2
# print(combined_list)

# # converts string into a number
# l = input().split()
# res = [int(i) for i in l]
# print(res)

# find the sum of all elements in the given list of numbers
# l = [10,20,30,40,50]
# sum = 0
# for i in l:
#     sum = sum + i
# print(sum)

# l = [10,20,30,40,50]
# t= len(l)
# sum = 0
# for i in range(0,t):
#     sum = sum + l[i]
# print(sum)

# l = [10,20,30,40,50]
# t = len(l)
# sum = 0
# i = 0
# while i < t:
#     sum = sum + l[i]
#     i += 1
# print(sum)

# Find the max and min values in a list of numbers.
# i = list(int(input("pelase enter a list of values")))
# print(i)
# l = [10,2,15,25]
# t = sorted(l)
# print(t[0],t[-1])
l = [15,2,6,25,10]
max = l[0]
min = l[0]
for i in l :
    if i > max:
        max = i
    if i < min:
        min = i
print(max,min)        



