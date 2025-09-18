li=[12,23,34,45,34,255] #immutable means vitorer number change korte parbo na..
#bye range 0 to 255

a= bytes(li)
print(type(a))
print(li)

li[0]=10
print(li)
print(li[2])

#byte array 
lis=[12,23,34,45,34,255]
b=bytearray(lis)
print(type(b))
lis[1]=100
print(lis)
