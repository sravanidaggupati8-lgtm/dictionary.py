 
data = {}


data["name"] = "Alice"
data["age"] = 20
data["city"] = "Vijayawada"

print("After adding:", data)


print("Retrieve age:", data["age"])


data["age"] = 21
print("After update:", data)


removed_value = data.pop("city")
print("Removed city value:", removed_value)
print("After removal:", data)


print("Country:", data.get("country", "Key not found"))