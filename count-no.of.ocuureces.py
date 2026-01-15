# count the no.of occurences of a specific element in a list.
# l= [1,2,3,4,5,2,2] # count of 2 is 3
inp = input().split(',')
n = int(input())
l = [int(item) for item in inp]
# count = 0
# for i in l:
#     if i == n:
#         count = count+1

c = l.count(n)

print(c)