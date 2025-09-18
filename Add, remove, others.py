# add a new item
this={"xxx",'yyy',65,87.6}
this.add("orange")
print(this)

this.remove("xxx")
print(this)
#multiple value add or two set add
thisset={"apple","orange",'jambura'}
new={45,45.5,"clemon"}
thisset.update(new)
print(thisset)

#remove or discard .discard is more suitable for data 
myset={"apple","orange",'jambura'}
myset.discard("apple")
print(myset)
myset.discard("Pineapple")
print(myset)
#if we use remove , but there is no data in this set.. it will be found a error in machine.. but discurd has no error
set={"apple","orange",'jambura'}
set.pop()# there is no value added
print(set)
set.clear()
print(set)
del set