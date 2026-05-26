cars={
    "car1": {"brand":"Tyota","Model":"Corolla","Year": 2020},
    "car2": {"brand": "Tesla", "Model":"Model 3","Year":2023}
    }
print(cars)
print("------")
print(cars["car1"])
print("----------")
print(cars["car2"]["Model"])
print("---------")
print(cars["car1"]["Year"])
print("-------------")
print(cars.get("car1",{}).get("color"))
print("-------------")
cars["car1"]["color"]="blue"
print(cars)
print("-----------")
cars["car2"]["Year"]=2024
print(cars)
print("----------")
cars["car3"]={"brand":"Ford", "Model": "Focus", "Year":2018}
print(cars)
print("--------")
del cars["car3"]["Year"]
del cars["car1"]
print(cars)
print("--------------")


for key, info in cars.items():
    print(f"Brand:{info['brand']} Model.{info['Model']}")
    for detail_key, detail_value in info.items():
        print(f"------------")
        print(f"{detail_key.lower()}:{detail_value}")
if "Model" in cars["car2"]:
    print("Tesla model available")
else:
    print("Not available")
