Studentinfo={
    "Id No" : "150039",
    "Name" : "Ummay Tanjica",
    "location": "cumillaa",
    "Mobile No" : "01703798915"

}
print(Studentinfo)
#for specific information, we can call keys
print(Studentinfo.get("location"))
#for specific information , we can call keys 
print(Studentinfo["Mobile No"])
# all values shows by value method
x=Studentinfo.values()
print(x)
# all key shows by key method
y=Studentinfo.keys()
print(y)

Studentinfo={
    "Id No" : "150039",
    "Name" : "Ummay Tanjica",
    "location": "cumillaa",
    "Mobile No" : "01703798915"

}
#for keys and values output using itmes()
print("keys and value",Studentinfo.items())
#The values in dictionary items can be of any data type:
thisdict = {
  "brand": "Ford",
  "electric": False,
  "year": 1964,
  "year":2007, #duplicate  keys not allowed 
  "colors": ["red", "white", "blue"]# we can use listing 
}
print(thisdict)
print(len(thisdict))