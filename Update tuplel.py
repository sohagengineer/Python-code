this=("apple",43,'apple')
print(type(this)) #tuple
x=list(this)# convert tuple into list
print(x)
print(type(x))

# adding a new data 43 against into tuple
this=("apple",43,'apple')
x=list(this)
x[1]='pineaplle'
print(x)
print(type(x))
y=tuple(x)#list convert into tuple
print(y)

#append last a data add hoy
this = ("apple",45,"jambura")
x=list(this)
y=89
x.append(y)
z=tuple(x)
print(z)

#or other way 
this = ("apple",45,"jambura")
x=list(this)
x.append("Tempo")
y=tuple(x)
print(y)

##same
thistuple = ("apple", "banana", "cherry")
y=("orange",) # only another tuple can add 
thistuple=thistuple + y
print(thistuple)

##important ...multiple tuple adding
thistuple = ("apple", "banana", "cherry")
y=("orange",45,45.5) # only another tuple can add 
thistuple=thistuple + y
print(thistuple)

##remove a data from 
Mytuple=("xxx","yyyy","zzz",'jambura')
x=list(Mytuple)
x.remove('jambura')
y=tuple(x)
print(y)

## del a data 
dele=("xxx","yyyy","zzz",'jambura')
del dele

