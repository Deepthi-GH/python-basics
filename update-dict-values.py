# create dictionaries,acceess values,update values and iterate through key-value pairs
my_dict = {}
a = input("enter name")
b = input("enter age")
c = input("enter city")
my_dict["name"] = a
my_dict["age"] = b
my_dict["city"] = c
for i,j in my_dict.items():
    print(i,j)
