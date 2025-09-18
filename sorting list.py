fruits=["tomato","guaba","mango","vegetables","cherry"]
fruits.sort()
print(fruits)
this=["cherry","guaba","mango","vegetables","tomato"]
this.sort(reverse=True)
print("Reverse result:",this)

# for number sorting 
fruites=[20,15,65,89,91]
fruites.sort()
print(fruites)
fruites.sort(reverse=True)
print(fruites)
#joind listing
x=["abc","bcs","msc"]
y=[12,16,61,31]
z=x+y
print("z is ",z)
#or others system
x=["abc","bcs","msc"]
y=[12,16,61,31]
for i in y:
    x.append(i)
print(x) # very higly concern about the extra space this line

# more than one value adding , using extend

x=["abc","bcs","msc"]
y=[12,16,61,31]
x.extend(y)
print("extended",x)