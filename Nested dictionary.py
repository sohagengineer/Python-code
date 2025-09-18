myfamily={
    "Father's Name": "Md Abdul Awal Sarker",
    "Mother's Name": "Mst. Rhowsanara Begum",
    "child1": {
        "Name":"Popy Akter",
        "age": 32,
        "Address":["Boro Bari ","Gazipur"],
        "Mobile No": "01845190034",
        "Education": "HSC"
    },

  "child2": {
        "Name":"Md Sohag Hossain Sarker",
        "age": 30,
        "Address":["Monurhat","Feni"],
        "Mobile No":" 01703798915",
        "Education": "B.Sc in CSE"
    },

      "child3": {
        "Name":"Md Imran Sarker",
        "age": 28,
        "Address":["Modumura ","Cumilla"],
        "Mobile No": "01540535542",
        "Education": "BSS political Sciencee"
    },

}

print(myfamily)
print(myfamily.keys())
print("only values",myfamily.values())
print("only key and value",myfamily.items())

#Add Grandfather name 
myfamily["GrandFather's Name"]="Shamsul Hoque Sarker"
print(myfamily)
# or 
#print(myfamily.update({"GrandFather's Name": "Shamsul Hoque Sarker"}))
print(myfamily["child3"])
print(myfamily["child3"]["age"])