d = { "name": "deepthi","age": 30 ,"city": "tnl"}

print(d["name"])
d["id"] = 501 # to add a value to dictionary.

d["name"] = "srinika"  # to update a value to dictionary.
print(d)
print(d.keys())
print(d.values())
print(d.items())
print(d.get("id"))
print(d.pop("id"))
print(d)
for i in d.keys():
    print(i)

for i in d.values():
    print(i)    

for i,j in d.items():
    print(i,j)