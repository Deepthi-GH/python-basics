# # Remove duplicate elements from a list to create a new list with unique elements.
# #l = [10,20,30,20,40,10,50]
# inp = input().split(',')
# l = [int(i) for i in inp]
# new_list = []
# for x in l:
#     if x in new_list:
#         continue
#     else:
#         new_list.append(x)
# print(new_list)        
        
inp = input().split(',')
l = [int( item) for item  in inp]
s = sorted(set(l))
new_list = list(s)
print(new_list)