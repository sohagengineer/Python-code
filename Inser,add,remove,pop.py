newlist=["Mango","Lemon","Pineapple","Potato","dfjfh"]
#adding  item assigning (position,value) by insert
newlist.insert(2,"Shamsu")
print(newlist)

#adding  item in last position only by append
newlist.append("Jambura")
print(newlist)
#remove item
newlist_1=["Mango","Lemon","Pineapple","Potato","dfjfh"]
newlist_1.remove("Mango")
print("newlist_1",newlist_1)
#Pop means delete the index
Newlist_2=["Mango","Lemon","Pineapple","Potato","dfjfh"]
Newlist_2.pop()
print("pop Deleted last data",Newlist_2)
#specify the index which you wanted to deleted
Newlist_3=["Lemon","Pineapple","Potato"]
Newlist_3.pop(1)
print(Newlist_3)

