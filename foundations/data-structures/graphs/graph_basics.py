data_centers = {
    "Frankfurt":["Berlin", "Paris"],
    "Berlin":["Frankfurt", "Amsterdam"],
    "Paris":["Frankfurt", "Amsterdam"],
    "Amsterdam":["Berlin", "Paris"]
}

print("Frankfurt" in data_centers["Berlin"])
print("Frankfurt" in data_centers["Paris"])
print("Berlin" in data_centers["Paris"])
print("Amsterdam" in data_centers["Frankfurt"])

data_centers["Paris"].append("Berlin")
data_centers["Berlin"].append("Paris")

print(data_centers)
print("Berlin" in data_centers["Paris"])
print("Paris" in data_centers["Berlin"])

data_centers["Berlin"].remove("Paris")
data_centers["Paris"].remove("Berlin")

print(data_centers)
print("Berlin" in data_centers["Paris"])
print("Paris" in data_centers["Berlin"])