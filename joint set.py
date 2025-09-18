set1={"cherry","orange",45}
set2={45,"jambura","potato"}
#The union() and update() methods joins all items from both sets.
set3=set1.union(set2) #must have to 3rd variable
print(set3)
#another way to union like adding multiple set 
set4=set1 | set2
print(set4)
#join a set and a tuple
set1={"cherry","orange",45}
set=("sss",'yyy',88)
set2=set1.union(set)
print(set2)
#intersection onlyshows duplicate both set
x={"sss","xxx","yyyy",45,67}
y={"ppp","xxx",54}
z=x.intersection(y)
print(z)
p=x & y
print(p)
#difference means - , 
a=x.difference(y)
print(a)
b=x-y
print(b)

