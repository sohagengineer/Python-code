thislist=["apple","Banana","Grapes","Orange","Pineapple"]
print(thislist[-1])
print(thislist[-3])
print(thislist[0])
print(thislist[1])

#Range of index
print("The range 1 to 3=",thislist[1:4])

print("Range 2 to last:",thislist[2:])
print("Range is 0 to 2",thislist[:3])

if "potato" in thislist:
    print("Yes")
else:
    print("Apple not found")