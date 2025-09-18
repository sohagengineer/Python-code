car={
    "Brand": "motor",
    "Model":"mustarng",
    "year": "2008"
}
print(car["Model"])
print(car.get("Model"))
print(car.keys())
print(car.values())
print(car.items())
Honda={
    "Brand": "motor",
    "Model":"mustarng",
    "year": "2008"
}
Honda["repair"]=2012 # add new key and value
print(Honda)
Honda["Model"]= "xcorola"#change the previous model
print(Honda)


