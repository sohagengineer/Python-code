list=[12,15,21,62,14] #int value
li=[12.5,41,61,24]#float and int value
print("li:",li)
print("list:",list)
print(li[0])
li[0]=101 #list mutable but tuple immutable
print(li)

#string
last=['apple','banana','mangoe']
list_1=["Fruites","vegetables","Drinks","Fruites"]# duplicate value fruites can access
print(last)
print(list_1)
list_1[2]="Hard Drinks"
print(list_1)
print("The length of list:",len(list))

# a list can access all data type 
list_2=[20,21.4,"Apple",'Banana',True,]
print(list_2)
print(type(list_2))