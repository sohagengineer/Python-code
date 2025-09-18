car={
    "Brand":"toyota",
    "year": "2000",
    "Model": "xdff"
}
car.update({"color":"Pink"})
print(car)
car["color"]="pink"
print(car)

#remove using pop
car.pop("Brand")
print(car)
del car["Model"] # delete model key and value
print(car)
car.clear()
print(car)